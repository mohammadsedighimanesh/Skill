# -*- coding: utf-8 -*-
"""Zip every registered skill exactly as installed here, for offline installs:

  python snapshot.py        -> 0_System/dist/skills-snapshot-YYYY-MM-DD.zip

install.py --snapshot <zip> installs from it without internet.
"""
import datetime, json, os, sys, zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config as C


def main():
    reg = json.load(open(C.REG, encoding="utf-8"))
    sd = C.skills_dir()
    dist = os.path.join(C.SYS, "dist")
    os.makedirs(dist, exist_ok=True)
    out = os.path.join(dist, f"skills-snapshot-{datetime.date.today().isoformat()}.zip")
    n = 0
    home = os.path.expanduser("~")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, s in sorted(reg["skills"].items()):
            src = os.path.join(sd, name)
            own = os.path.join(C.MY_SKILLS, name)
            if s.get("plugin") or s.get("cinatech_addon"):  # private/local import only
                continue
            if os.path.isfile(os.path.join(own, "SKILL.md")):
                src = own                      # the user's own skills: master copy, no local paths
            if not os.path.isdir(src):
                continue
            for c, ds, fs in os.walk(src):
                ds[:] = [d for d in ds if d not in (".git", "node_modules", "__pycache__")]
                for f in fs:
                    p = os.path.join(c, f)
                    arc = name + "/" + os.path.relpath(p, src).replace(os.sep, "/")
                    data = None
                    if os.path.getsize(p) < 3_000_000:      # never ship this computer's user folder
                        raw = open(p, "rb").read()
                        for h in {home.encode(), home.replace("\\", "/").encode(), home.replace("\\", "\\\\").encode()}:
                            if h in raw:
                                data = (data or raw).replace(h, b"~")
                    if data is None:
                        z.write(p, arc)
                    else:
                        z.writestr(arc, data)
            n += 1
    print(f"{out}: {n} skills, {os.path.getsize(out) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
