# -*- coding: utf-8 -*-
"""Install the whole skill system on this computer.

  python install.py                       auto: Claude, plus Codex if ~/.codex exists
  python install.py --target claude       Claude Code only
  python install.py --target codex        Codex only
  python install.py --target both
  python install.py --snapshot dist/skills-snapshot-YYYY-MM-DD.zip   offline, exact copies
  python install.py --dry-run             show what would happen
  python install.py --update-own          also refresh your own skills (my-skills/) that changed in the
                                          package; the old copy is moved to ~/.claude/skills_backup first

What it does:
 1. saves the choice in local.json
 2. copies your own skills from my-skills/
 3. installs third-party skills: from the snapshot zip if given, otherwise downloads only the
    needed folders from GitHub at the versions in lock.json (needs git). Nothing downloaded is run.
 4. builds the hubs and the routing table (tools/build.py)
 5. writes INSTALL_REPORT.md with what was installed and the plugins/connectors still to connect
Existing skill folders are never overwritten. With --update-own, a changed copy of one of your
own skills is moved to the backup folder (never deleted) and the new one takes its place.
"""
import argparse, glob, json, os, shutil, subprocess, sys, tempfile, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "tools"))
import config as C


def log(*a):
    print(*a, flush=True)


def copy_dir(src, dst, dry):
    if os.path.exists(dst):
        return "exists"
    if not dry:
        shutil.copytree(src, dst, ignore=shutil.ignore_patterns(".git", ".github", "node_modules", "__pycache__"))
    return "installed"


LOCAL_FILES = ("local-tools.json",)


def same_tree(a, b):
    """True when every file of the package copy a is present and identical in b."""
    import filecmp
    for root, dirs, files in os.walk(a):
        dirs[:] = [d for d in dirs if d not in (".git", ".github", "node_modules", "__pycache__")]
        for f in files:
            x = os.path.join(root, f)
            y = os.path.join(b, os.path.relpath(x, a))
            if not os.path.isfile(y):
                return False
            if f == "SKILL.md" and root == a:   # localise() rewrites only the top SKILL.md; nested ones must match
                continue
            if not filecmp.cmp(x, y, shallow=False):
                return False
    return True


def fix_name(skill_md, name):
    """A skill registered under another name (e.g. animate -> animate-canvas): make its front-matter name match."""
    import re
    s = open(skill_md, encoding="utf-8").read()
    t = re.sub(r"(?m)\A(---\s*\n(?:.*\n)*?)name:[ \t]*[^\n]*", lambda m: m.group(1) + "name: " + name, s, count=1)
    if t != s:
        open(skill_md, "w", encoding="utf-8").write(t)


def update_own(src, dst, dry):
    """Refresh one of the user's own skills. The old folder is moved aside, never deleted."""
    if not os.path.exists(dst):
        return copy_dir(src, dst, dry)
    if same_tree(src, dst):
        s = open(os.path.join(src, "SKILL.md"), encoding="utf-8").read()
        d = open(os.path.join(dst, "SKILL.md"), encoding="utf-8").read()
        if localised_text(s).replace("\r\n", "\n") == d.replace("\r\n", "\n"):
            return "exists"
    if not dry:
        import datetime
        bak = os.path.join(os.path.dirname(dst) + "_backup",
                           os.path.basename(dst) + "_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
        os.makedirs(os.path.dirname(bak), exist_ok=True)
        shutil.move(dst, bak)
        shutil.copytree(src, dst, ignore=shutil.ignore_patterns(".git", ".github", "node_modules", "__pycache__"))
        for f in LOCAL_FILES:         # this computer's own tool paths survive an update
            if os.path.isfile(os.path.join(bak, f)) and not os.path.exists(os.path.join(dst, f)):
                shutil.copy2(os.path.join(bak, f), os.path.join(dst, f))
    return "installed (updated, old copy kept in skills_backup)"


def localised_text(s):
    """The master copies mention the original computer's folders; point them at this computer."""
    home = os.path.expanduser("~")
    pairs = [("E:\\SkillClaude\\0_System", HERE),
             ("E:/SkillClaude/0_System", HERE.replace("\\", "/")),
             ("E:\\SkillClaude\\5_Archive", os.path.join(os.path.dirname(HERE), "5_Archive")),
             ("~\\.claude", os.path.join(home, ".claude")),
             ("~\\.codex", os.path.join(home, ".codex")),
             ("~\\.agents", os.path.join(home, ".agents"))]
    new = s
    for i, (old, _) in enumerate(pairs):      # placeholders first, so replacements never overlap
        new = new.replace(old, f"\x00{i}\x00")
    for i, (_, val) in enumerate(pairs):
        new = new.replace(f"\x00{i}\x00", val)
    return new


def localise(path):
    s = open(path, encoding="utf-8").read()
    new = localised_text(s)
    if new != s:
        open(path, "w", encoding="utf-8").write(new)


def from_extras(sd, dry):
    """Unpack dist/extras-*.zip (skills outside the registry, and reference data). Never overwrites."""
    zips = sorted(glob.glob(os.path.join(HERE, "dist", "extras-*.zip")))
    if not zips:
        return
    if not zipfile.is_zipfile(zips[-1]):
        log(f"  {zips[-1]} is not a real zip (run: git lfs pull). Extras skipped.")
        return
    with zipfile.ZipFile(zips[-1]) as z:
        groups = {}
        for m in z.namelist():
            kind, name = m.split("/")[:2]
            groups.setdefault((kind, name), []).append(m)
        added = 0
        for (kind, name), members in groups.items():
            base = sd if kind == "skills" else os.path.join(C.CLAUDE_DIR, "reference")
            if os.path.exists(os.path.join(base, name)):
                continue
            added += 1
            if dry:
                continue
            for m in members:
                dst = os.path.join(base, *m.split("/")[1:])
                if ".." in m.split("/"):
                    continue
                if os.name == "nt":
                    dst = "\\\\?\\" + os.path.abspath(dst)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                with open(dst, "wb") as f:
                    f.write(z.read(m))
    log(f"  {'would add' if dry else 'added'} {added} folders, kept {len(groups) - added} existing")


def from_snapshot(zpath, names, sd, dry):
    res = {}
    with zipfile.ZipFile(zpath) as z:
        members = z.namelist()
        for n in names:
            if os.path.exists(os.path.join(sd, n)):
                res[n] = "exists"
                continue
            mine = [m for m in members if m.startswith(n + "/")]
            if not mine:
                res[n] = "not in snapshot"
                continue
            if not dry:
                for m in mine:
                    if not m.endswith("/"):
                        z.extract(m, sd)
            res[n] = "installed"
    return res


def fill_links(d, path, env):
    """A symlink in a repository is checked out as a one-line text file on Windows.
    Write the file or folder it points to instead (only targets inside the same repository)."""
    import posixpath
    git = lambda *a: subprocess.run(["git", "-C", d, "-c", "core.quotepath=off"] + list(a), env=env, capture_output=True).stdout

    def entries(p):
        for row in git("ls-tree", "-r", "-z", "HEAD", "--", p or ".").split(b"\0"):
            if row:
                meta, name = row.decode("utf-8").split("\t", 1)
                yield meta.split()[0], meta.split()[2], name

    def put(dst, name, seen):
        rows = list(entries(name))
        for mode, sha, n in rows:
            out = dst + n[len(name):]
            if mode == "120000":
                link(sha, n, out, seen)
            else:
                if os.path.isfile(out) or os.path.islink(out):
                    os.remove(out)
                os.makedirs(os.path.dirname(out), exist_ok=True)
                open(out, "wb").write(git("cat-file", "blob", sha))

    def link(sha, n, out, seen):
        target = posixpath.normpath(posixpath.join(posixpath.dirname(n), git("cat-file", "blob", sha).decode("utf-8").strip()))
        if target.startswith(("..", "/")) or ":" in target or target in seen or len(seen) > 5:
            return
        if not any(True for _ in entries(target)):
            return
        if os.path.isfile(out) or os.path.islink(out):
            os.remove(out)
        put(out, target, seen | {target})

    for mode, sha, n in list(entries(path)):
        if mode == "120000":
            link(sha, n, os.path.join(d, *n.split("/")), frozenset())


def from_github(lock, names, sd, dry):
    if shutil.which("git") is None:
        return {n: "git not found" for n in names}
    by_repo = {}
    for n in names:
        e = lock[n]
        by_repo.setdefault((e["repo"], e["ref"]), []).append(n)
    res = {}
    tmp = tempfile.mkdtemp(prefix="skillclaude_")
    env = dict(os.environ, GIT_LFS_SKIP_SMUDGE="1", MSYS_NO_PATHCONV="1")
    try:
        for i, ((repo, ref), group) in enumerate(sorted(by_repo.items())):
            todo = [n for n in group if not os.path.exists(os.path.join(sd, n))]
            for n in group:
                if n not in todo:
                    res[n] = "exists"
            if not todo:
                continue
            if dry:
                for n in todo:
                    res[n] = f"would download {repo}/{lock[n]['path']}"
                continue
            d = os.path.join(tmp, f"{i:03d}_" + repo.replace("/", "__"))
            for attempt in range(2):          # a second try covers a dropped connection
                ok = subprocess.run(["git", "-c", "core.longpaths=true", "-c", "core.symlinks=false", "clone", "-q",
                                     "--filter=blob:none", "--no-checkout", f"https://github.com/{repo}", d],
                                    env=env, capture_output=True).returncode == 0
                if ok:
                    paths = sorted({"/" + lock[n]["path"] + "/" if lock[n]["path"] else "/*" for n in todo})
                    ok = subprocess.run(["git", "-C", d, "sparse-checkout", "set", "--no-cone"] + paths,
                                        env=env, capture_output=True).returncode == 0
                    ok = ok and subprocess.run(["git", "-C", d, "-c", "core.longpaths=true", "checkout", "-q",
                                                ref if ref != "HEAD" else "HEAD"], env=env, capture_output=True).returncode == 0
                if ok:
                    break
                shutil.rmtree(d, ignore_errors=True)
                d += "_2"
            if ok:
                for p in {lock[n]["path"] for n in todo}:
                    fill_links(d, p, env)
            for n in todo:
                src = os.path.join(d, *lock[n]["path"].split("/")) if lock[n]["path"] else d
                if ok and os.path.isfile(os.path.join(src, "SKILL.md")):
                    res[n] = copy_dir(src, os.path.join(sd, n), dry)
                    if res[n] == "installed" and not dry:
                        fix_name(os.path.join(sd, n, "SKILL.md"), n)
                else:
                    res[n] = f"FAILED ({repo} {lock[n]['path']})"
            log(f"  {repo}: {sum(1 for n in todo if res[n] == 'installed')}/{len(todo)}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", choices=["claude", "codex", "both"])
    ap.add_argument("--snapshot")
    ap.add_argument("--cinatech-source", help="Authorized local extension folders, never downloaded or published")
    ap.add_argument("--cinatech-core", action="store_true", help="Skip 12 optional extension imports")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--update-own", action="store_true", help="refresh own skills (my-skills/) that changed; old copy is backed up")
    ap.add_argument("--tools", action="store_true", help="also install the free tools the skills need (FFmpeg, Real-ESRGAN, Python packages); see tools/setup_tools.py")
    ap.add_argument("--tools-dir", help="folder for downloaded tools (with --tools)")
    ap.add_argument("--extras", action="store_true", help="also unpack the uncurated extras zip (not recommended)")
    a = ap.parse_args()

    if a.target:
        targets = ["claude", "codex"] if a.target == "both" else [a.target]
    else:
        targets = ["claude", "codex"] if os.path.isdir(C.CODEX_DIR) else ["claude"]
    if not a.dry_run:
        json.dump({"targets": targets}, open(C.LOCAL, "w", encoding="utf-8"), indent=1)
    sd = os.path.join(C.CODEX_DIR if targets == ["codex"] else C.CLAUDE_DIR, "skills")
    log(f"targets: {targets}\nskills folder: {sd}")
    os.makedirs(sd, exist_ok=True)

    reg = json.load(open(C.REG, encoding="utf-8"))
    lock = json.load(open(os.path.join(HERE, "lock.json"), encoding="utf-8"))["skills"]
    report = {}

    if a.extras:
        log("0) extra skills and reference data")
        from_extras(sd, a.dry_run)

    log("1) own skills (my-skills)")
    for n in sorted(os.listdir(C.MY_SKILLS)):
        if os.path.isfile(os.path.join(C.MY_SKILLS, n, "SKILL.md")):
            report[n] = (update_own if a.update_own else copy_dir)(os.path.join(C.MY_SKILLS, n), os.path.join(sd, n), a.dry_run)
            if report[n].startswith("installed") and not a.dry_run:
                localise(os.path.join(sd, n, "SKILL.md"))

    for old, new in reg.get("renamed", {}).items():      # skills that got a new name: move the old folder aside
        o = os.path.join(sd, old)
        if os.path.isdir(o) and not a.dry_run and os.path.isfile(os.path.join(sd, new, "SKILL.md")):
            import datetime
            bak = os.path.join(sd + "_backup", old + "_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
            os.makedirs(os.path.dirname(bak), exist_ok=True)
            shutil.move(o, bak)
            log(f"   renamed: {old} -> {new} (old copy in skills_backup)")

    from pathlib import Path
    from cinatech_portable import import_addons
    personal = Path(a.cinatech_source) if a.cinatech_source else None
    report.update(import_addons(personal, Path(sd), a.dry_run, a.cinatech_core))
    wanted = [n for n, s in reg["skills"].items() if not s.get("plugin") and n not in report]
    missing_lock = [n for n in wanted if n not in lock]
    wanted = [n for n in wanted if n in lock]
    vend = [n for n in wanted if lock[n].get("vendor")]
    wanted = [n for n in wanted if n not in vend]
    for n in vend:
        src = os.path.join(HERE, "vendor", n)
        report[n] = copy_dir(src, os.path.join(sd, n), a.dry_run) if os.path.isdir(src) else "FAILED (missing in vendor/)"
    log(f"2) third-party skills: {len(wanted)} + {len(vend)} kept in vendor/" +
        (f" (from snapshot {a.snapshot})" if a.snapshot else " (from GitHub)"))
    if a.snapshot:
        report.update(from_snapshot(a.snapshot, wanted, sd, a.dry_run))
        left = [n for n in wanted if report.get(n) == "not in snapshot"]
        if left:
            report.update(from_github(lock, left, sd, a.dry_run))
    else:
        report.update(from_github(lock, wanted, sd, a.dry_run))
    for addon, spec in reg["skills"].items():
        if spec.get("cinatech_addon") and not report[addon].startswith(("exists","installed")):
            log("  " + addon + " | " + report[addon] + " | " + spec.get("source",""))
    for n in missing_lock:
        report[n] = "no source in lock.json"

    if not a.dry_run:
        log("3) hubs and routing")
        import build
        build.main()

    if a.tools and not a.dry_run:
        log("4) free tools (tools/setup_tools.py --install)")
        cmd = [sys.executable, os.path.join(HERE, "tools", "setup_tools.py"), "--install"] + (["--dir", a.tools_dir] if a.tools_dir else [])
        subprocess.call(cmd)

    con = json.load(open(os.path.join(HERE, "connectors.json"), encoding="utf-8"))
    side = "claude" if "claude" in targets else "codex"
    L = ["# Install report", "", f"Targets: {', '.join(targets)}  ", f"Skills folder: `{sd}`", "",
         "## Skills", "", "| Result | Count |", "|---|---|"]
    from collections import Counter
    for k, v in Counter(r.split(" (")[0] for r in report.values()).most_common():
        L.append(f"| {k} | {v} |")
    bad = [f"- `{n}`: {r}" for n, r in sorted(report.items()) if not r.startswith(("installed", "exists"))]
    upd = [n for n, r in sorted(report.items()) if "updated" in r]
    if upd:
        L += ["", "### Own skills refreshed", ""] + [f"- `{n}`" for n in upd]
    if bad:
        L += ["", "### Not installed", ""] + bad
    L += ["", "## Plugins and connectors to set up by hand", "",
          "Accounts and keys are never stored in this package; connect them yourself.", ""]
    if side == "claude":
        L += ["Marketplaces (run once in a terminal):", "```"] + [m["add"] for m in con["marketplaces"]] + ["```", ""]
    L += ["| Priority | Name | Used by | How |", "|---|---|---|---|"]
    order = {"required": 0, "recommended": 1, "optional": 2}
    for it in sorted(con["items"], key=lambda i: order.get(i["priority"], 3)):
        L.append(f"| {it['priority']} | {it['id']} — {it['what']} | {', '.join(it['hubs'])} | {it[side]} |")
    L += ["", "After installing, restart Claude Code / Codex so the new skills are loaded."]
    out = os.path.join(HERE, "INSTALL_REPORT.md")
    if not a.dry_run:
        open(out, "w", encoding="utf-8").write("\n".join(L) + "\n")
    log(("(dry run) " if a.dry_run else "") + f"done: {dict(Counter(r.split(' (')[0] for r in report.values()))}\nreport: {out}")


if __name__ == "__main__":
    main()
