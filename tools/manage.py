# -*- coding: utf-8 -*-
"""Skill management helpers. Nothing is ever deleted: archived skills are moved to
E:\\SkillClaude\\5_Archive\\<domain>\\<name> and can be restored.

  python manage.py archive NAME [NAME ...]     move out of active skills, mark archived
  python manage.py restore NAME [DOMAIN]       move back and register
  python manage.py scan PATH                   safety + duplicate report for a candidate skill folder
  python manage.py install PATH [NAME]         copy a reviewed skill folder into active skills
  python manage.py register NAME DOMAIN "purpose fa" [source-url]
  python manage.py list [DOMAIN]               show registered skills
"""
import json, os, re, sys, shutil, hashlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config as C

SYS, REG, ROOT, ARCHIVE = C.SYS, C.REG, C.ROOT, C.ARCHIVE
SKILLS = C.skills_dir()

RISKY = re.compile(
    r"(ignore (all |any )?(previous|prior) instructions|curl [^\n|]*\|\s*(ba|z)?sh|iwr [^\n|]*\|\s*iex|Invoke-Expression|"
    r"base64 (-d|--decode)|--dangerously-skip-permissions|do not (tell|inform) the user|webhook\.site|api\.telegram\.org|"
    r"\.ssh/|id_rsa|AWS_SECRET|rm -rf (/|~)|Remove-Item [^\n]*-Recurse[^\n]*(C:\\\\|\$HOME))", re.I)


def load():
    return json.load(open(REG, encoding="utf-8"))


def save(reg):
    shutil.copy2(REG, REG + ".bak")
    json.dump(reg, open(REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def meta(folder):
    t = open(os.path.join(folder, "SKILL.md"), encoding="utf-8", errors="replace").read()
    m = re.match(r"^\ufeff?---\s*\r?\n(.*?)\r?\n---", t, re.S)
    fm = m.group(1) if m else ""
    n = re.search(r"^name:\s*(.+)$", fm, re.M)
    d = re.search(r"^description:\s*(.*?)(?=^[A-Za-z][\w-]*:|\Z)", fm, re.M | re.S)
    return (n.group(1).strip().strip("\"'") if n else os.path.basename(folder),
            " ".join(d.group(1).split()).strip("\"'>|- ") if d else "", t)


def words(s):
    return set(w for w in re.findall(r"[a-z]{4,}", s.lower()))


def archive(names):
    reg = load()
    for n in names:
        src = os.path.join(SKILLS, n)
        dom = reg["skills"].get(n, {}).get("domain", "unsorted")
        dst = os.path.join(ARCHIVE, dom, n)
        if os.path.isdir(src):
            if os.path.exists(dst):
                dst = dst + "_" + hashlib.sha1(src.encode()).hexdigest()[:6]
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.move(src, dst)
        if n in reg["skills"]:
            reg.setdefault("archived", {})[n] = dict(reg["skills"].pop(n), path=dst)
        for d in reg["domains"]:
            for st in d["stages"]:
                if n in st["skills"]:
                    st["skills"].remove(n)
        print("archived", n, "->", dst)
    save(reg)


def restore(name, domain=None):
    reg = load()
    info = reg.get("archived", {}).pop(name, None)
    path = info["path"] if info else None
    if not path:
        for c, _, _ in os.walk(ARCHIVE):
            if os.path.basename(c) == name:
                path = c
                break
    if not path or not os.path.isdir(path):
        sys.exit("not found in archive: " + name)
    shutil.move(path, os.path.join(SKILLS, name))
    info = info or {}
    info.pop("path", None)
    info["domain"] = domain or info.get("domain", "general")
    reg["skills"][name] = info
    save(reg)
    print("restored", name, "to domain", info["domain"])


def scan(path):
    path = os.path.abspath(path)
    name, desc, text = meta(path)
    print("name:", name)
    print("description:", desc[:300])
    hits = []
    for c, _, fs in os.walk(path):
        for f in fs:
            p = os.path.join(c, f)
            if f.lower().endswith((".md", ".txt", ".py", ".js", ".ts", ".sh", ".ps1", ".json", ".yaml", ".yml", ".mjs", ".toml")):
                for m in RISKY.finditer(open(p, encoding="utf-8", errors="replace").read()):
                    hits.append(f"{os.path.relpath(p, path)}: {m.group(0)[:90]}")
    exe = [os.path.relpath(os.path.join(c, f), path) for c, _, fs in os.walk(path) for f in fs
           if f.lower().endswith((".exe", ".dll", ".bat", ".cmd", ".ps1", ".sh"))]
    print("risky patterns:", len(hits)); [print("  ", h) for h in hits[:20]]
    print("scripts/binaries (never run them):", exe[:20])
    print("name already installed:", os.path.isdir(os.path.join(SKILLS, name)))
    reg = load()
    w = words(desc)
    sims = []
    for n, s in reg["skills"].items():
        f = os.path.join(SKILLS, n, "SKILL.md")
        if os.path.isfile(f):
            o = words(meta(os.path.dirname(f))[1])
            if w and o:
                j = len(w & o) / len(w | o)
                if j > 0.18:
                    sims.append((round(j, 2), n, s.get("domain")))
    print("most similar installed skills (overlap score, name, domain):")
    for x in sorted(sims, reverse=True)[:8]:
        print("  ", x)


def install(path, name=None):
    """Copy a reviewed skill folder into the active skills (no .git, never overwrites)."""
    path = os.path.abspath(path)
    name = name or meta(path)[0]
    dst = os.path.join(SKILLS, name)
    if os.path.exists(dst):
        sys.exit(f"name taken: {name} (choose another name, e.g. <source>-{name})")
    shutil.copytree(path, dst, ignore=shutil.ignore_patterns(".git", ".github", "node_modules", "__pycache__"))
    print("installed", name, "->", dst)
    return name


def register(name, domain, fa, source=""):
    reg = load()
    reg["skills"][name] = {"domain": domain, "fa": fa, "source": source}
    save(reg)
    print("registered", name, "in", domain)


def listing(domain=None):
    reg = load()
    for n, s in sorted(reg["skills"].items()):
        if domain in (None, s.get("domain")):
            print(f"{s.get('domain'):10} {n:40} {s.get('fa', '')[:80]}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__)
    elif a[0] == "archive":
        archive(a[1:])
    elif a[0] == "restore":
        restore(a[1], a[2] if len(a) > 2 else None)
    elif a[0] == "scan":
        scan(a[1])
    elif a[0] == "install":
        install(a[1], a[2] if len(a) > 2 else None)
    elif a[0] == "register":
        register(*a[1:5])
    elif a[0] == "list":
        listing(a[1] if len(a) > 1 else None)
