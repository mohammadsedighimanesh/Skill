"""Independent lock, cast and dependency checks for schema 2."""
from pathlib import Path
import csv, hashlib, json

def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def inside(root, name):
    root = Path(root).resolve()
    p = (root / name).resolve()
    if not p.is_relative_to(root):
        raise ValueError("outside episode: "+str(name))
    return p

def records(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def active(root, seq, alias, take):
    ptr = inside(root, "state/active_locks.json")
    spec = json.loads(ptr.read_text(encoding="utf-8-sig"))[seq]
    file = inside(root, spec["file"])
    if digest(file) != spec["sha256"]:
        raise ValueError("changed lock manifest")
    rows = [r for r in records(file) if r["alias"] == alias]
    if len(rows)!=2 or {r["role"] for r in rows}!={"start","end"}:
        raise ValueError("need one start and one end")
    for r in rows:
        if (r["take"]!=take or r["source"]!=spec["version"] or not r["status"].startswith("LOCKED")
            or digest(inside(root,r["file"]))!=r["sha256"]):
            raise ValueError("stale or mismatched "+r["role"])
    return spec, {r["role"]:r for r in rows}

def lock_check(pk, root, motion):
    spec, rows = active(root, pk["sequence"], pk["alias"], pk["shot"])
    if spec!=pk["active_lock"] or not pk["alias"].startswith(pk["sequence"]+"-"):
        raise ValueError("wrong sequence/version")
    for role, r in rows.items():
        photos=[f for f in pk["files"] if f.get("anchor")==role or f["role"]==role+"_image"]
        if (len(photos)!=1 or photos[0]["sha256"]!=r["sha256"] or photos[0]["frame"]!=int(r["frame"])
            or motion[role]!=int(r["frame"]) or photos[0]["role"] not in ("image",role+"_image")):
            raise ValueError("wrong "+role+" anchor, frame or role")
    if motion["fps"]!=pk["fps"] or pk["frames"]!=motion["end"]-motion["start"]+1:
        raise ValueError("wrong duration")

def cast_check(pk, root, d, prompt):
    import motion_map
    rows=[r for r in records(inside(root,"05_previs/shot_states.csv")) if r["shot"]==pk["shot"] and r["scene"]==pk["sequence"]]
    states={(r["entity"],r["moment"]):r for r in rows}
    if len(states)!=len(rows): raise ValueError("duplicate state")
    assets=records(inside(root,"03_assets/assets.csv"))
    ids=[r["asset_id"] for r in assets if r.get("asset_id")]
    visible=set().union(*motion_map.people_per_shot(d).values())
    wanted=visible | {r["entity"] for r in rows if r.get("kind","person")=="person" and r["in_picture"].lower() in ("yes","true","1")}
    cards={f["sha256"]:f for f in pk["files"] if f["role"]=="image"}
    cast={c["id"]:c for c in pk["cast"]}
    if not wanted or set(cast)!=wanted or len(cast)!=len(pk["cast"]):
        raise ValueError("cast missing, extra or duplicate: "+str(wanted^set(cast)))
    pending=[]
    for k,c in cast.items():
        if ids.count(k)!=1: raise ValueError(k+" asset missing or duplicated")
        seen=[i+d["start"] for i,s in enumerate(d["tracks"][k]["s"]) if motion_map.inside(s) and (not d["tracks"][k].get("v") or d["tracks"][k]["v"][i])]
        if not seen or c["span"]!=[min(seen),max(seen)]: raise ValueError(k+" visibility")
        prior=None
        for moment in ("start","end"):
            r=states[k,moment]
            pair=(r["state"],r["holding"])
            if not all(pair) or list(pair)!=c[moment]: raise ValueError(k+" state / holding mismatch")
            if prior and prior!=pair and not r.get("event"): raise ValueError(k+" unexplained transition")
            prior=pair
            ref=c.get(moment+"_ref",c.get("ref"))
            if not ref or ref not in cards:
                raise ValueError(k+" needs an independent character sheet")
            card=cards[ref]
            if (card.get("anchor") or card.get("guide_frame") is not None or
                card.get("frame") is not None or
                {s.get("id") for s in card.get("subjects", [])} != {k}):
                raise ValueError(k+" needs a single-subject sheet, separate from storyboards")
            if card.get("approved") is not True: pending.append(k)
            region=c.get("region",[])
            if region and (len(region)!=4 or not (0<=region[0]<region[2]<=1 and 0<=region[1]<region[3]<=1)):
                raise ValueError(k+" invalid region")
            target=next(t for t in card["subjects"] if t["id"]==k and t.get("region",[])==region)
            if target.get("neutral") and target.get("state"): raise ValueError("neutral sheet must not prescribe a load")
            if not target.get("neutral") and target.get("state")!=list(pair):
                raise ValueError(k+" wrong load or state")

    if pending: raise ValueError("unapproved: "+", ".join(sorted(set(pending))))

def separate_inputs(pk, motion):
    """Compare selected storyboard frames with independently attached images."""
    import motion_map
    shots = pk.get("shots", [])
    if not shots or not motion:
        raise ValueError("missing shot or motion data")
    starts = [s["from_f"] for s in shots]
    if starts != [motion["start"], *sorted(motion_map.find_cuts(motion))]:
        raise ValueError("shot order does not match the guide")
    required = set()
    for shot, stop in zip(shots, starts[1:] + [motion["end"] + 1]):
        start = shot["from_f"]
        frames = shot.get("board_frames")
        if "board_frames" not in shot and len(shots) == 1:
            frames = sorted({start, stop - 1})
        if (not isinstance(frames, list) or not frames or
            any(type(n) is not int or not start <= n < stop for n in frames)
            or frames != sorted(set(frames))):
            raise ValueError(f"missing or invalid board_frames at {start}")
        required.update(frames)

    hashes, media, attached = set(), set(), set()
    slot = 0
    for f in pk["files"]:
        if f["role"] not in ("image", "start_image", "end_image"):
            continue
        if f["role"] == "image":
            slot += 1
            if str(f.get("tag", "")).lower() != f"@image{slot}":
                raise ValueError(f"expected @Image{slot} in image order")
        sha = f["sha256"]
        if not sha or sha in hashes:
            raise ValueError("missing or repeated image hash")
        hashes.add(sha)
        if "media_id" in f:
            mid = f["media_id"]
            if not isinstance(mid, str) or not mid.strip() or mid.strip() in media:
                raise ValueError("missing or repeated image media_id")
            media.add(mid.strip())
        if f.get("frame") is None and f.get("guide_frame") is None and not f.get("anchor") and "also_frames" not in f:
            if len({s.get("id") for s in f.get("subjects", [])}) > 1:
                raise ValueError("multi-person review sheets are not model inputs")
            continue
        if type(f.get("guide_frame")) is not int or not isinstance(f.get("also_frames", []), list):
            raise ValueError("storyboard needs a guide frame and valid frame list")
        for n in [f.get("frame"), *f.get("also_frames", [])]:
            if type(n) is not int or n in attached:
                raise ValueError(f"missing or duplicate storyboard frame {n}")
            attached.add(n)
    if required != attached:
        raise ValueError(f"storyboard missing {sorted(required-attached)}, extra {sorted(attached-required)}")


def strict(pk,folder,d,prompt,row):
    root=(folder/pk["episode"]).resolve()
    for name, check in (("active lock",lambda:lock_check(pk,root,d)),("cast",lambda:cast_check(pk,root,d,prompt)),
                        ("separate images",lambda:separate_inputs(pk,d))):
        try: check()
        except (OSError,KeyError,TypeError,IndexError,StopIteration,ValueError) as e:
            row(name,"FAIL",str(e) or "missing evidence")
        else: row(name,"PASS","matched")
    deps=[folder/pk["motion"],folder/pk.get("beats","beats.csv"),root/"03_assets/assets.csv",
          root/"05_previs/shot_states.csv",root/"state/active_locks.json"]
    row("bound inputs","PASS" if all(f.is_file() and pk.get("inputs",{}).get(f.name)==digest(f) for f in deps) else "FAIL","motion, beats, assets, states, pointer")
    if d and any(v in ("pending","unknown","") for c in pk["cast"] for t in ("start","end") for v in c[t]):
        row("unresolved states","UNVERIFIED","fill confirmed state/holding")
    if not pk.get("maker"): row("maker","FAIL","missing")
    if not d or not d.get("contacts_reviewed") or not d.get("contacts") or not any(c["kind"]=="hand" for c in d["contacts"]):
        row("contact evidence","UNVERIFIED","review stances and hand clearance before ordering")
