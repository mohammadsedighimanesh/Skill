# -*- coding: utf-8 -*-
"""state_check: the small state tool of CinaTech. Standard library only.

It reads, validates, derives summaries and replaces files atomically. It never decides anything,
never calls a network service and never deletes media.

  python state_check.py init      PROJECT_DIR --id BAHAR [--title "..."]
  python state_check.py lock      PROJECT_DIR acquire|release|status --agent claude [--owner-approved]
  python state_check.py validate  PROJECT_DIR [--no-hash]
  python state_check.py derive    PROJECT_DIR
  python state_check.py write     PROJECT_DIR REL_PATH --from NEW.json --agent claude [--event "text"]
  python state_check.py request   PROJECT_DIR reserve --clip SC01-SH003-C01 --service higgsfield
                                   --estimate 16 --unit credits --key HASH --agent claude [--owner-approved-resend]
  python state_check.py request   PROJECT_DIR set ATTEMPT_ID STATUS --agent claude [--job ID] [--actual N]
  python state_check.py row       PROJECT_DIR rights|cost --agent claude name=value [name=value ...]
  python state_check.py event     PROJECT_DIR --agent claude --text "what happened"
  python state_check.py edit-diff A.json B.json
  python state_check.py hash      FILE
  python state_check.py template  project_state|shot|edit|finish_profile

Exit code 0 = fine, 1 = problems found (listed on stdout), 2 = wrong use.
"""
from pathlib import Path
import argparse, csv, datetime, hashlib, io, json, os, re, shutil, sys

STATUSES = {"PASS", "FAIL", "UNVERIFIED", "N/A", "BLOCKED", "STALE", "RETIRED"}
REQ_FLOW = {
    "RESERVED": {"SUBMITTING", "CANCELLED"},
    "SUBMITTING": {"SUBMITTED", "UNKNOWN"},
    "UNKNOWN": {"SUBMITTED", "NOT_RECEIVED"},     # NOT_RECEIVED only on the owner's word
    "SUBMITTED": {"DONE", "FAILED_SERVICE"},
    "DONE": {"SETTLED"}, "FAILED_SERVICE": {"SETTLED"},
    "SETTLED": set(), "CANCELLED": set(), "NOT_RECEIVED": set(),
}
REQ_COLS = ["attempt_id", "intent_id", "clip_id", "service", "request_key", "status", "job_id",
            "estimate", "actual", "unit", "agent", "created", "updated"]
EDIT_KEYS = ["take_id", "take_sha256", "track", "src_in_f", "src_out_f", "rec_in_f", "rec_out_f",
             "src_fps_num", "src_fps_den", "time_map"]
ID = {
    "shot": re.compile(r"^SC\d{2}-SH\d{3}$"), "clip": re.compile(r"^SC\d{2}-SH\d{3}-C\d{2}$"),
    "take": re.compile(r"^SC\d{2}-SH\d{3}-C\d{2}-T\d{2}$"), "attempt": re.compile(r"^SC\d{2}-SH\d{3}-C\d{2}-A\d{2}$"),
    "edit": re.compile(r"^ED\d{3,}$"),
}
FOLDERS = ["state/backup", "01_development", "02_route", "03_assets", "04_voice", "05_previs", "shots",
           "08_post", "09_sound", "10_qc", "11_export", "handoff", "گزارش‌ها"]

TEMPLATES = {
    "project_state": {
        "schema": 1, "rev": 1, "project_id": "", "title": "", "format": None, "season": None, "episode": None,
        "coordinator": None, "locks": {"script": None, "picture": None, "mix": None},
        "default_route": None, "budget": {"unit": None, "cap": None, "reserved": 0, "settled": 0,
                                          "pilot_cap": None},
        "master_spec": {"rev": 0, "locked": False, "frame": {}, "time": {}, "colour": {}, "file": {},
                        "audio": {}, "extras": {}},
        "finish_profile": None, "decisions": [], "next_hub": "cinatech-01-development"},
    "finish_profile": {
        "id": "FP-01", "rev": 1, "master_spec_rev": 0,
        "finishing_path": {"value": None, "status": "candidate"},
        "upscale": {"status": "candidate", "tool": None, "model": None, "factor": None, "none_is_valid": True,
                    "scope": "used_ranges_plus_handles", "handles_f": None},
        "inputs_measured": [], "exchange_format": {"value": None, "supports": []},
        "resolve": {"is_studio": "UNKNOWN", "version": None, "project": None, "timeline": None, "edit_rev": None},
        "limits": {"max_process_minutes": None, "min_free_disk_gb": None}, "approved_by": None},
    "shot": {
        "schema": 2, "rev": 1, "project_id": "", "season": None, "episode": None, "shot_id": "SC01-SH001",
        "stage": "PLANNED", "review_state": "OK", "stale_reasons": [],
        "timebase": {"fps_num": 24, "fps_den": 1}, "target_frames": None, "boundary_in": "cut",
        "boundary_out": "cut", "script_version": None, "lines": [],
        "clips": [{"clip_id": "SC01-SH001-C01", "target_frames": None, "boundary_in": "cut", "route": None,
                   "inputs": [], "attempts": [], "takes": [], "selected_take": None, "selection": None,
                   "last_used_frame": None}],
        "permissions": [], "archived": []},
    "edit": {
        "schema": 3, "edit_rev": 1, "base_rev": 0, "cut_authority": "edit_json", "locked": False,
        "timebase": {"fps_num": 24, "fps_den": 1, "drop_frame": False}, "timeline_start_f": 0,
        "range_convention": "half_open",
        "items": [{"edit_id": "ED001", "track": "V1", "take_id": "SC01-SH001-C01-T01", "take_sha256": "",
                   "src_fps_num": 24, "src_fps_den": 1, "time_map": "1:1",
                   "src_in_f": 0, "src_out_f": 0, "rec_in_f": 0, "rec_out_f": 0}]},
}


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def rj(path):
    return json.load(open(path, encoding="utf-8"))


def atomic(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def wj(path, obj):
    atomic(path, json.dumps(obj, ensure_ascii=False, indent=1) + "\n")


def lock_path(p):
    return os.path.join(p, "state", "COORDINATOR.lock")


def lock_owner(p):
    try:
        return rj(lock_path(p))
    except (OSError, ValueError):
        return None


def need_lock(p, agent):
    o = lock_owner(p)
    if not o or o.get("agent") != agent:
        sys.exit(f"REFUSED: {agent} does not hold state/COORDINATOR.lock (holder: {o.get('agent') if o else 'nobody'}). "
                 "Run `lock acquire` first; if another agent holds it, write nothing and ask the owner.")


def event(p, agent, text, **extra):
    rec = dict(time=now(), agent=agent, text=text, **extra)
    with open(os.path.join(p, "state", "events.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def read_requests(p):
    f = os.path.join(p, "state", "requests.csv")
    if not os.path.exists(f):
        return []
    return list(csv.DictReader(open(f, encoding="utf-8-sig", newline="")))


def write_csv(path, cols, rows):
    s = io.StringIO()
    w = csv.DictWriter(s, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    atomic(path, "﻿" + s.getvalue())


def shots(p):
    d = os.path.join(p, "shots")
    out = []
    if os.path.isdir(d):
        for n in sorted(os.listdir(d)):
            f = os.path.join(d, n, "shot.json")
            if os.path.isfile(f):
                out.append((n, f))
    return out


# ---------------------------------------------------------------- commands
def cmd_init(a):
    p = a.project
    ps = os.path.join(p, "state", "project_state.json")
    if os.path.exists(ps):
        sys.exit("REFUSED: state/project_state.json already exists; init never overwrites.")
    for d in FOLDERS:
        os.makedirs(os.path.join(p, d), exist_ok=True)
    st = json.loads(json.dumps(TEMPLATES["project_state"]))
    st["project_id"], st["title"] = a.id, a.title or a.id
    wj(ps, st)
    write_csv(os.path.join(p, "state", "requests.csv"), REQ_COLS, [])
    write_csv(os.path.join(p, "state", "cost.csv"), ["date", "attempt_id", "service", "amount", "unit", "evidence"], [])
    write_csv(os.path.join(p, "state", "rights.csv"),
              ["asset", "kind", "holder", "licence_or_consent", "evidence_path", "expires", "recorded_by", "date"], [])
    open(os.path.join(p, "state", "events.jsonl"), "a", encoding="utf-8").close()
    event(p, a.agent, "project initialised", project_id=a.id)
    print("created", ps)


def cmd_lock(a):
    p, lp = a.project, lock_path(a.project)
    o = lock_owner(p)
    if a.action == "status":
        print(json.dumps(o or {"agent": None}, ensure_ascii=False))
        return 0
    if a.action == "acquire":
        os.makedirs(os.path.dirname(lp), exist_ok=True)
        try:
            fd = os.open(lp, os.O_CREAT | os.O_EXCL | os.O_WRONLY)      # exclusive: fails if it exists
        except FileExistsError:
            print(f"LOCKED by {o.get('agent') if o else 'unknown'} since {o.get('time') if o else '?'}. "
                  "Write nothing. Ask the owner; a lock never expires by itself.")
            return 1
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump({"agent": a.agent, "time": now(), "pid": os.getpid()}, f)
        event(p, a.agent, "lock acquired")
        print("lock acquired by", a.agent)
        return 0
    if not o:
        print("no lock")
        return 0
    if o.get("agent") != a.agent and not a.owner_approved:
        print(f"REFUSED: lock belongs to {o.get('agent')}. Only the owner may free it (then pass --owner-approved).")
        return 1
    os.remove(lp)
    event(p, a.agent, "lock released" + (" (owner approved, held by %s)" % o.get("agent") if o.get("agent") != a.agent else ""))
    print("lock released")
    return 0


def check_hash(base, rel, want, probs, where, do_hash):
    f = os.path.join(base, rel)
    if not os.path.isfile(f):
        probs.append(f"{where}: file missing: {rel}")
        return
    if do_hash and want:
        got = sha(f)
        if not got.startswith(want.lower()):
            probs.append(f"{where}: sha256 mismatch for {rel}")
        elif len(want) < 64:
            probs.append(f"WARN {where}: shortened hash for {rel}; record the full sha256")


def load_takes(p, probs, do_hash=True):
    """Return {take_id: info}; also validates every shot.json."""
    takes, seen = {}, {}
    for name, f in shots(p):
        try:
            s = rj(f)
        except ValueError as e:
            probs.append(f"{name}: shot.json is not valid JSON ({e})")
            continue
        base = os.path.dirname(f)
        sid = s.get("shot_id")
        if sid != name or not ID["shot"].match(str(sid)):
            probs.append(f"{name}: shot_id '{sid}' must equal the folder name and look like SC01-SH003")
        if not isinstance(s.get("rev"), int):
            probs.append(f"{name}: rev missing")
        if s.get("review_state") not in ("OK", "STALE"):
            probs.append(f"{name}: review_state must be OK or STALE")
        for c in s.get("clips", []):
            cid = c.get("clip_id", "?")
            if not ID["clip"].match(cid) or not cid.startswith(str(sid)):
                probs.append(f"{name}: bad clip id {cid}")
            for i in c.get("inputs", []):
                if i.get("path"):
                    check_hash(base, i["path"], i.get("sha256"), probs, cid, do_hash)
            sel, ids = c.get("selected_take"), []
            for t in c.get("takes", []):
                tid = t.get("take_id", "?")
                ids.append(tid)
                if tid in seen:
                    probs.append(f"{cid}: take id {tid} is not unique (also in {seen[tid]})")
                seen[tid] = cid
                if not ID["take"].match(tid) or not tid.startswith(cid):
                    probs.append(f"{cid}: bad take id {tid}")
                res = (t.get("technical") or {}).get("result")
                if res not in STATUSES:
                    probs.append(f"{tid}: technical.result '{res}' is not one of the seven statuses")
                rev = t.get("technical") or {}
                if res == "PASS" and not rev.get("evidence"):
                    probs.append(f"{tid}: PASS without evidence path")
                if t.get("path"):
                    check_hash(base, t["path"], t.get("sha256"), probs, tid, do_hash)
                takes[tid] = dict(t, clip_id=cid, selected=(tid == sel), result=res, stale=s.get("review_state") == "STALE")
            if sel and sel not in ids:
                probs.append(f"{cid}: selected_take {sel} does not exist")
            if sel and takes.get(sel, {}).get("result") != "PASS":
                probs.append(f"{cid}: selected_take {sel} is not technical PASS")
            if sel and not (c.get("selection") or {}).get("by"):
                probs.append(f"{cid}: selected_take without a recorded selection (artistic choice is the owner's)")
            for at in c.get("attempts", []):
                if at.get("status") not in REQ_FLOW:
                    probs.append(f"{at.get('attempt_id')}: unknown request status {at.get('status')}")
                if at.get("status") == "UNKNOWN":
                    probs.append(f"BLOCKED {at.get('attempt_id')}: request UNKNOWN; reconcile with the account history before any resend")
                if at.get("actual") == 0 and at.get("status") not in ("SETTLED",):
                    probs.append(f"WARN {at.get('attempt_id')}: actual cost 0 before settlement; unknown cost must be null")
    return takes


def check_edit(p, takes, probs):
    f = os.path.join(p, "08_post", "edit.json")
    if not os.path.isfile(f):
        return
    try:
        e = rj(f)
    except ValueError as x:
        probs.append(f"edit.json is not valid JSON ({x})")
        return
    if e.get("range_convention") != "half_open":
        probs.append("edit.json: range_convention must be half_open")
    if e.get("cut_authority") not in ("edit_json", "resolve"):
        probs.append("edit.json: cut_authority must be edit_json or resolve")
    tb = e.get("timebase") or {}
    if not tb.get("fps_num") or not tb.get("fps_den"):
        probs.append("edit.json: timebase fps_num/fps_den missing")
    if not isinstance(e.get("edit_rev"), int) or not isinstance(e.get("base_rev"), int) or e["base_rev"] >= e["edit_rev"]:
        probs.append("edit.json: edit_rev/base_rev missing or base_rev not older than edit_rev")
    ids, spans = set(), {}
    for it in e.get("items", []):
        k = it.get("edit_id", "?")
        if k in ids or not ID["edit"].match(k):
            probs.append(f"edit.json: edit_id {k} duplicated or malformed")
        ids.add(k)
        miss = [x for x in EDIT_KEYS if it.get(x) in (None, "")]
        if miss:
            probs.append(f"{k}: missing {', '.join(miss)}")
            continue
        sl, rl = it["src_out_f"] - it["src_in_f"], it["rec_out_f"] - it["rec_in_f"]
        if sl <= 0 or rl <= 0:
            probs.append(f"{k}: empty or reversed range (ranges are half-open, out is exclusive)")
        same_rate = (it["src_fps_num"] * tb.get("fps_den", 1) == it["src_fps_den"] * tb.get("fps_num", 0))
        if it["time_map"] == "1:1" and (sl != rl or not same_rate):
            probs.append(f"{k}: time_map 1:1 needs equal lengths and a source rate equal to the timeline rate; use conform or retime")
        spans.setdefault(it["track"], []).append((it["rec_in_f"], it["rec_out_f"], k))
        t = takes.get(it["take_id"])
        if e.get("locked"):
            if not t:
                probs.append(f"{k}: locked edit uses take {it['take_id']} which does not exist")
                continue
            if not t["selected"]:
                probs.append(f"{k}: locked edit uses take {it['take_id']} which is not the selected take")
            if t["result"] != "PASS":
                probs.append(f"{k}: locked edit uses take {it['take_id']} with technical result {t['result']}")
        if t:
            if t.get("sha256") and not str(t["sha256"]).startswith(str(it["take_sha256"])) and not str(it["take_sha256"]).startswith(str(t["sha256"])):
                probs.append(f"{k}: take_sha256 differs from the recorded hash of {it['take_id']}")
            if t.get("frames") and it["src_out_f"] > t["frames"]:
                probs.append(f"{k}: src_out_f {it['src_out_f']} is beyond the take length {t['frames']}")
    for tr, sp in spans.items():
        sp.sort()
        for (a0, a1, ka), (b0, b1, kb) in zip(sp, sp[1:]):
            if b0 < a1:
                probs.append(f"track {tr}: {ka} and {kb} overlap on the timeline")


def check_project(p, probs):
    f = os.path.join(p, "state", "project_state.json")
    if not os.path.isfile(f):
        probs.append("state/project_state.json missing (run init, or this is not a CinaTech project)")
        return
    try:
        s = rj(f)
    except ValueError as x:
        probs.append(f"project_state.json is not valid JSON ({x})")
        return
    if not isinstance(s.get("rev"), int):
        probs.append("project_state.json: rev missing")
    fp = s.get("finish_profile")
    if fp:
        ms = s.get("master_spec") or {}
        if fp.get("master_spec_rev") != ms.get("rev"):
            probs.append("STALE finish_profile: it refers to another master_spec revision")
        for key in ("finishing_path", "upscale"):
            v = fp.get(key) or {}
            if v.get("status") not in ("candidate", "approved"):
                probs.append(f"finish_profile.{key}.status must be candidate or approved")
            if v.get("status") == "approved":
                unknown = v.get("value") is None if key == "finishing_path" else (
                    v.get("tool") is None and v.get("none_is_valid") is not True) or (
                    v.get("tool") is not None and (v.get("factor") is None or v.get("model") is None and v.get("tool") != "resize"))
                if unknown:
                    probs.append(f"finish_profile.{key}: approved but a value is still unknown (never record an unknown as decided)")
                if not fp.get("approved_by"):
                    probs.append(f"finish_profile.{key}: approved without approved_by")
    for r in read_requests(p):
        if r.get("status") == "UNKNOWN" or r.get("status") == "SUBMITTING":
            probs.append(f"BLOCKED {r.get('attempt_id')}: request {r['status']}"
                         + (" (read as UNKNOWN at session start)" if r["status"] == "SUBMITTING" else "")
                         + "; resend is blocked until reconciled or the owner decides")
    rf = os.path.join(p, "state", "rights.csv")
    if os.path.isfile(rf):
        today = datetime.date.today().isoformat()
        for r in csv.DictReader(open(rf, encoding="utf-8-sig", newline="")):
            if r.get("expires") and r["expires"] < today:
                probs.append(f"BLOCKED rights expired: {r.get('asset')} ({r['expires']})")
    ev = os.path.join(p, "state", "events.jsonl")
    if os.path.isfile(ev):
        lines = open(ev, encoding="utf-8").read().splitlines()
        for i, ln in enumerate(lines):
            try:
                json.loads(ln)
            except ValueError:
                if i != len(lines) - 1:
                    probs.append(f"events.jsonl: line {i + 1} is damaged")


def cmd_validate(a):
    probs = []
    check_project(a.project, probs)
    takes = load_takes(a.project, probs, not a.no_hash)
    check_edit(a.project, takes, probs)
    o = lock_owner(a.project)
    hard = [x for x in probs if not x.startswith("WARN")]
    for x in probs:
        print(x)
    print(f"-- {len(hard)} problem(s), {len(probs) - len(hard)} warning(s); lock: {o.get('agent') if o else 'free'}")
    return 1 if hard else 0


def cmd_derive(a):
    p, probs, rows = a.project, [], []
    need_lock(p, a.agent)
    takes = load_takes(p, probs, False)
    for name, f in shots(p):
        try:
            s = rj(f)
        except ValueError:
            continue
        for c in s.get("clips", []):
            res = [takes[t["take_id"]]["result"] for t in c.get("takes", []) if t.get("take_id") in takes]
            rows.append({"shot_id": name, "clip_id": c.get("clip_id"), "stage": s.get("stage"),
                         "review_state": s.get("review_state"), "takes": len(res), "pass": res.count("PASS"),
                         "selected_take": c.get("selected_take") or "",
                         "open_requests": sum(1 for x in c.get("attempts", []) if x.get("status") not in ("SETTLED", "CANCELLED", "NOT_RECEIVED")),
                         "rev": s.get("rev")})
    write_csv(os.path.join(p, "state", "shots.csv"),
              ["shot_id", "clip_id", "stage", "review_state", "takes", "pass", "selected_take", "open_requests", "rev"], rows)
    st = rj(os.path.join(p, "state", "project_state.json"))
    hard = [x for x in probs if not x.startswith("WARN")]
    check_project(p, hard)
    L = [f"# HANDOFF — {st.get('project_id')} (generated {now()}; do not edit, the sources are in state/ and shots/)", "",
         f"- next hub: {st.get('next_hub')}", f"- locks: {json.dumps(st.get('locks'), ensure_ascii=False)}",
         f"- clips: {len(rows)}; with a selected take: {sum(1 for r in rows if r['selected_take'])}; STALE shots: "
         f"{len({r['shot_id'] for r in rows if r['review_state'] == 'STALE'})}",
         "", "## Open problems", ""] + ([f"- {x}" for x in hard] or ["- none found by state_check"])
    atomic(os.path.join(p, "HANDOFF.md"), "\n".join(L) + "\n")
    print(f"wrote state/shots.csv ({len(rows)} rows) and HANDOFF.md")
    return 0


def cmd_write(a):
    p = a.project
    need_lock(p, a.agent)
    rel = a.rel.replace("\\", "/")
    if not (rel.startswith("state/") or rel.startswith("shots/") or rel == "08_post/edit.json") or ".." in rel or not rel.endswith(".json"):
        sys.exit("REFUSED: write only handles JSON sources under state/, shots/ and 08_post/edit.json")
    dst = os.path.join(p, rel)
    new = rj(a.src)
    key = "edit_rev" if rel.endswith("edit.json") else "rev"
    if os.path.exists(dst):
        old = rj(dst)
        if new.get(key) != old.get(key) + 1:
            sys.exit(f"REFUSED: {key} on disk is {old.get(key)}; the new file must carry {old.get(key) + 1} "
                     f"(it carries {new.get(key)}). Re-read the file and redo the change.")
        if key == "edit_rev":
            if new.get("base_rev") != old.get("edit_rev"):
                sys.exit(f"REFUSED: base_rev must be the current edit_rev ({old.get('edit_rev')}).")
            if old.get("locked") and old.get("cut_authority") == "resolve" and not a.owner_approved:
                sys.exit("REFUSED: cut_authority is resolve; a new edit needs the owner's agreement (--owner-approved).")
        bak = os.path.join(p, "state", "backup", rel.replace("/", "__") + f".{key}{old.get(key)}")
        os.makedirs(os.path.dirname(bak), exist_ok=True)
        shutil.copy2(dst, bak)
    wj(dst, new)
    event(p, a.agent, a.event or f"wrote {rel}", file=rel, rev=new.get(key))
    print(f"wrote {rel} {key}={new.get(key)}")
    return 0


def cmd_request(a):
    p = a.project
    need_lock(p, a.agent)
    rows, f = read_requests(p), os.path.join(p, "state", "requests.csv")
    if a.action == "reserve":
        if not ID["clip"].match(a.clip):
            sys.exit("bad clip id")
        blocking = [r for r in rows if r["clip_id"] == a.clip and r["status"] in ("UNKNOWN", "SUBMITTING", "RESERVED", "SUBMITTED")]
        if blocking:
            print(f"REFUSED: {blocking[0]['attempt_id']} is {blocking[0]['status']}. No new request for this clip until it is "
                  "finished or reconciled; an UNKNOWN request is released only by the owner (set NOT_RECEIVED).")
            return 1
        same = [r for r in rows if r["request_key"] == a.key and r["status"] not in ("CANCELLED", "NOT_RECEIVED", "FAILED_SERVICE")]
        if same and not a.owner_approved_resend:
            print(f"REFUSED: the same request_key was already used by {same[0]['attempt_id']} ({same[0]['status']}). "
                  "A repeat is a new intent and needs a new spending decision (--owner-approved-resend).")
            return 1
        n = 1 + sum(1 for r in rows if r["clip_id"] == a.clip)
        i = 1 + len(rows)
        row = dict(attempt_id=f"{a.clip}-A{n:02d}", intent_id=f"INT-{i:04d}", clip_id=a.clip, service=a.service,
                   request_key=a.key, status="RESERVED", job_id="", estimate=a.estimate, actual="", unit=a.unit,
                   agent=a.agent, created=now(), updated=now())
        rows.append(row)
        write_csv(f, REQ_COLS, rows)
        event(p, a.agent, "request reserved", attempt_id=row["attempt_id"], estimate=a.estimate, unit=a.unit)
        print(row["attempt_id"], row["intent_id"])
        return 0
    for r in rows:
        if r["attempt_id"] == a.attempt:
            if a.status not in REQ_FLOW.get(r["status"], set()):
                print(f"REFUSED: {r['status']} -> {a.status} is not allowed (allowed: {sorted(REQ_FLOW[r['status']])})")
                return 1
            if a.status == "NOT_RECEIVED" and not a.owner_approved:
                print("REFUSED: only the owner may declare an UNKNOWN request as not received (--owner-approved).")
                return 1
            if a.status == "SETTLED" and a.actual is None:
                print("REFUSED: settlement needs --actual taken from the account history.")
                return 1
            r.update(status=a.status, updated=now())
            if a.job:
                r["job_id"] = a.job
            if a.actual is not None:
                r["actual"] = a.actual
            write_csv(f, REQ_COLS, rows)
            event(p, a.agent, "request " + a.status, attempt_id=a.attempt, job_id=a.job, actual=a.actual)
            print(a.attempt, a.status)
            return 0
    print("unknown attempt id")
    return 1


CSV_COLS = {"rights": ["asset", "kind", "holder", "licence_or_consent", "evidence_path", "expires", "recorded_by", "date"],
            "cost": ["date", "attempt_id", "service", "amount", "unit", "evidence"]}


def cmd_row(a):
    """Append one row to state/rights.csv or state/cost.csv (append only; a correction is a new row)."""
    p = a.project
    need_lock(p, a.agent)
    cols = CSV_COLS[a.table]
    row = {}
    for kv in a.fields:
        k, _, v = kv.partition("=")
        if k not in cols:
            sys.exit(f"unknown column {k}; columns: {', '.join(cols)}")
        row[k] = v
    row.setdefault("date", datetime.date.today().isoformat())
    if a.table == "rights":
        row.setdefault("recorded_by", a.agent)
        if not row.get("asset") or not row.get("evidence_path"):
            sys.exit("REFUSED: a rights row needs asset= and evidence_path= (the evidence file kept in the hub's own folder)")
        if not os.path.isfile(os.path.join(p, row["evidence_path"])):
            sys.exit(f"REFUSED: evidence file not found: {row['evidence_path']}")
    if a.table == "cost" and (not row.get("attempt_id") or row.get("amount") in (None, "")):
        sys.exit("REFUSED: a cost row needs attempt_id= and amount= (the settled amount, never an estimate)")
    f = os.path.join(p, "state", a.table + ".csv")
    rows = list(csv.DictReader(open(f, encoding="utf-8-sig", newline=""))) if os.path.exists(f) else []
    rows.append(row)
    write_csv(f, cols, rows)
    event(p, a.agent, f"{a.table} row added", **{k: v for k, v in row.items() if k in ("asset", "attempt_id", "amount")})
    print(f"added to state/{a.table}.csv")
    return 0


def cmd_edit_diff(a):
    A, B = rj(a.a), rj(a.b)
    ia, ib = {i["edit_id"]: i for i in A.get("items", [])}, {i["edit_id"]: i for i in B.get("items", [])}
    out = []
    for k in ("timebase", "timeline_start_f", "range_convention"):
        if A.get(k) != B.get(k):
            out.append(f"{k}: {A.get(k)} != {B.get(k)}")
    for k in sorted(set(ia) | set(ib)):
        if k not in ia or k not in ib:
            out.append(f"{k}: only in {'A' if k in ia else 'B'}")
            continue
        d = [f"{x} {ia[k].get(x)} -> {ib[k].get(x)}" for x in EDIT_KEYS if ia[k].get(x) != ib[k].get(x)]
        if d:
            out.append(f"{k}: " + "; ".join(d))
    for x in out:
        print(x)
    print("SAME cut (per edit_id: take, hash, track, source range, record range, source rate, time map)" if not out
          else f"DIFFERENT: {len(out)} difference(s). A Resolve export is only a candidate until the owner agrees.")
    return 1 if out else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("init"); s.add_argument("project"); s.add_argument("--id", required=True); s.add_argument("--title"); s.add_argument("--agent", default="unknown")
    s = sp.add_parser("lock"); s.add_argument("project"); s.add_argument("action", choices=["acquire", "release", "status"]); s.add_argument("--agent", default="unknown"); s.add_argument("--owner-approved", action="store_true")
    s = sp.add_parser("validate"); s.add_argument("project"); s.add_argument("--no-hash", action="store_true")
    s = sp.add_parser("derive"); s.add_argument("project"); s.add_argument("--agent", required=True)
    s = sp.add_parser("write"); s.add_argument("project"); s.add_argument("rel"); s.add_argument("--from", dest="src", required=True); s.add_argument("--agent", required=True); s.add_argument("--event"); s.add_argument("--owner-approved", action="store_true")
    s = sp.add_parser("request"); s.add_argument("project"); s.add_argument("action", choices=["reserve", "set"]); s.add_argument("attempt", nargs="?"); s.add_argument("status", nargs="?")
    s.add_argument("--clip"); s.add_argument("--service"); s.add_argument("--estimate"); s.add_argument("--unit"); s.add_argument("--key"); s.add_argument("--job"); s.add_argument("--actual")
    s.add_argument("--agent", required=True); s.add_argument("--owner-approved", action="store_true"); s.add_argument("--owner-approved-resend", action="store_true")
    s = sp.add_parser("row"); s.add_argument("project"); s.add_argument("table", choices=["rights", "cost"]); s.add_argument("--agent", required=True); s.add_argument("fields", nargs="+")
    s = sp.add_parser("event"); s.add_argument("project"); s.add_argument("--agent", required=True); s.add_argument("--text", required=True)
    s = sp.add_parser("edit-diff"); s.add_argument("a"); s.add_argument("b")
    s = sp.add_parser("active-lock")
    for key in ("episode","sequence","alias","take"): s.add_argument(key)
    s = sp.add_parser("hash"); s.add_argument("file")
    s = sp.add_parser("template"); s.add_argument("name", choices=sorted(TEMPLATES))
    a = ap.parse_args()
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:
            pass
    if a.cmd == "init":
        return cmd_init(a) or 0
    if a.cmd == "lock":
        return cmd_lock(a)
    if a.cmd == "validate":
        return cmd_validate(a)
    if a.cmd == "derive":
        return cmd_derive(a)
    if a.cmd == "write":
        return cmd_write(a)
    if a.cmd == "request":
        if a.action == "reserve" and not all([a.clip, a.service, a.estimate, a.unit, a.key]):
            sys.exit("reserve needs --clip --service --estimate --unit --key")
        if a.action == "set" and not (a.attempt and a.status):
            sys.exit("set needs ATTEMPT_ID STATUS")
        return cmd_request(a)
    if a.cmd == "row":
        return cmd_row(a)
    if a.cmd == "event":
        need_lock(a.project, a.agent)
        event(a.project, a.agent, a.text)
        return 0
    if a.cmd == "edit-diff":
        return cmd_edit_diff(a)
    if a.cmd=="active-lock":
        sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"shot-reconstruction/scripts"))
        from lock_cast import active
        print(json.dumps(active(a.episode,a.sequence,a.alias,a.take),ensure_ascii=False))
        return 0
    if a.cmd == "hash":
        print(sha(a.file))
        return 0
    if a.cmd == "template":
        print(json.dumps(TEMPLATES[a.name], ensure_ascii=False, indent=1))
        return 0


if __name__ == "__main__":
    sys.exit(main())
