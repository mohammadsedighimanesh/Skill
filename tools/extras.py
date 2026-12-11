# -*- coding: utf-8 -*-
"""Pack every installed skill that is NOT in registry.json, plus ~/.claude/reference:

  python tools/extras.py    -> dist/extras-YYYY-MM-DD.zip and extras.json

install.py unpacks it without overwriting anything. Files that look like secrets are left out.
"""
import datetime, glob, json, os, re, sys, zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config as C

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "synced", "skill-packs"}
SECRET_NAME = re.compile(r"^(\.env(\.local|\.production)?|auth\.json|credentials.*\.json|cookies.*\.txt|.*\.(pem|key|pyc))$", re.I)
SECRET_TEXT = re.compile(rb"(?<![A-Za-z0-9_-])(sk-(ant-|proj-)?[A-Za-z0-9]{32,}|gh[pousr]_[A-Za-z0-9]{36}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|sk_[a-f0-9]{40,})"
                         rb"|-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----\r?\n[A-Za-z0-9+/]{40}")


def main():
    reg = json.load(open(C.REG, encoding="utf-8"))
    known = set(reg["skills"]) | {d["hub"] for d in reg["domains"]} | set(reg.get("system", []))
    sd = C.skills_dir()
    names = sorted(n for n in os.listdir(sd) if n not in known and n not in SKIP_DIRS
                   and os.path.isfile(os.path.join(sd, n, "SKILL.md")))
    out = os.path.join(C.SYS, "dist", f"extras-{datetime.date.today().isoformat()}.zip")
    left_out, files = [], 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, strict_timestamps=False) as z:
        roots = [(os.path.join(sd, n), "skills/" + n) for n in names]
        roots.append((os.path.join(C.CLAUDE_DIR, "reference"), "reference"))
        for top, arc in roots:
            for cur, dirs, fs in os.walk(top, followlinks=True):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for f in fs:
                    p = os.path.join(cur, f)
                    if SECRET_NAME.match(f) or (os.path.getsize(p) < 2_000_000 and SECRET_TEXT.search(open(p, "rb").read())):
                        left_out.append(p)
                        continue
                    z.write(p, arc + "/" + os.path.relpath(p, top).replace(os.sep, "/"))
                    files += 1
    json.dump(names, open(os.path.join(C.SYS, "extras.json"), "w", encoding="utf-8"), indent=0)
    print(f"{out}: {len(names)} skills, {files} files, {os.path.getsize(out) / 1e6:.1f} MB")
    for p in left_out:
        print("LEFT OUT (looks like a secret):", p)


if __name__ == "__main__":
    main()
