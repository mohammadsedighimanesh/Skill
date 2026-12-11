# -*- coding: utf-8 -*-
"""Check and install the free tools the skills need on this computer (Windows).

  python tools/setup_tools.py             check everything, change nothing
  python tools/setup_tools.py --install   install what is missing and free
  python tools/setup_tools.py --install --dir D:\\AI_Tools     where downloaded tools go

What it can install (all free, each from its official source):
  - Python packages with pip: python-docx, faster-whisper, opentimelineio, pymupdf
  - FFmpeg with winget (package Gyan.FFmpeg)
  - Real-ESRGAN (portable ncnn-vulkan build, official GitHub release, sha256 checked)

What it only checks, because the owner installs these by hand:
  - Blender, DaVinci Resolve (Studio is needed for scripting from outside), Git, Git LFS, an NVIDIA/Vulkan GPU

It never asks for or stores passwords, keys or accounts, and it never deletes anything.
The result is written to ~/.claude/cinatech_tools.json (paths only) so the skills can find the tools.
"""
import argparse, glob, hashlib, importlib.util, json, os, shutil, subprocess, sys, urllib.request, zipfile

HOME = os.path.expanduser("~")
OUT = os.path.join(HOME, ".claude", "cinatech_tools.json")
PIP = {"python-docx": "docx", "faster-whisper": "faster_whisper", "opentimelineio": "opentimelineio", "pymupdf": "pymupdf"}
REALESRGAN = {
    "url": "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesrgan-ncnn-vulkan-20220424-windows.zip",
    "sha256": "abc02804e17982a3be33675e4d471e91ea374e65b70167abc09e31acb412802d",
    "size": 45474481,
    "exe": "realesrgan-ncnn-vulkan.exe",
}


def log(*a):
    print(*a, flush=True)


def run(cmd, timeout=1800):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, encoding="utf-8", errors="replace")
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except (OSError, subprocess.TimeoutExpired) as e:
        return 1, str(e)


def first(patterns):
    for p in patterns:
        hits = sorted(glob.glob(p))
        if hits:
            return hits[-1]
    return None


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def tools_dir(arg):
    if arg:
        return arg
    old = json.load(open(OUT, encoding="utf-8")).get("tools_dir") if os.path.exists(OUT) else None
    if old and os.path.isdir(old):
        return old
    return "G:\\AI_Tools" if os.path.isdir("G:\\AI_Tools") else os.path.join(HOME, "AI_Tools")


def check_pip(install, res):
    for pkg, mod in PIP.items():
        ok = importlib.util.find_spec(mod) is not None
        if not ok and install:
            log(f"  installing {pkg} with pip ...")
            code, out = run([sys.executable, "-m", "pip", "install", "--quiet", pkg])
            ok = code == 0 and importlib.util.find_spec(mod) is not None
            if not ok:
                log("   pip failed:", out.strip().splitlines()[-1] if out.strip() else "")
        res["python:" + pkg] = "ok" if ok else "MISSING"


def check_ffmpeg(install, res):
    exe = shutil.which("ffmpeg") or first([os.path.join(HOME, "AppData", "Local", "Microsoft", "WinGet", "Packages", "Gyan.FFmpeg*", "*", "bin", "ffmpeg.exe")])
    if not exe and install and shutil.which("winget"):
        log("  installing FFmpeg with winget (Gyan.FFmpeg) ...")
        run(["winget", "install", "--id", "Gyan.FFmpeg", "-e", "--accept-source-agreements", "--accept-package-agreements", "--silent"])
        exe = first([os.path.join(HOME, "AppData", "Local", "Microsoft", "WinGet", "Packages", "Gyan.FFmpeg*", "*", "bin", "ffmpeg.exe")])
    res["ffmpeg"] = exe or "MISSING (install: winget install Gyan.FFmpeg)"
    probe = os.path.join(os.path.dirname(exe), "ffprobe.exe") if exe else None
    res["ffprobe"] = probe if probe and os.path.exists(probe) else (shutil.which("ffprobe") or "MISSING")


def check_realesrgan(install, base, res):
    dst = os.path.join(base, "RealESRGAN")
    exe = os.path.join(dst, REALESRGAN["exe"])
    if not os.path.isfile(exe) and install:
        cache = os.path.join(base, "_cache", "realesrgan")
        os.makedirs(cache, exist_ok=True)
        z = os.path.join(cache, os.path.basename(REALESRGAN["url"]))
        packed = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dist", "tools", os.path.basename(z))
        if not os.path.isfile(z) and os.path.isfile(packed):      # offline package carries its own copy
            shutil.copyfile(packed, z)
        if not (os.path.isfile(z) and os.path.getsize(z) == REALESRGAN["size"]):
            log("  downloading Real-ESRGAN (45 MB) from its official GitHub release ...")
            urllib.request.urlretrieve(REALESRGAN["url"], z)
        got = sha256(z)
        if got != REALESRGAN["sha256"]:
            res["realesrgan"] = f"REFUSED: downloaded file has sha256 {got}, expected {REALESRGAN['sha256']}; nothing was unpacked"
            return
        os.makedirs(dst, exist_ok=True)
        with zipfile.ZipFile(z) as f:
            root = os.path.abspath(dst)
            for m in f.infolist():                     # refuse paths that leave the folder
                if not os.path.abspath(os.path.join(dst, m.filename)).startswith(root):
                    res["realesrgan"] = "REFUSED: archive contains an unsafe path"
                    return
            f.extractall(dst)
    if os.path.isfile(exe):
        res["realesrgan"] = exe
        res["realesrgan_models"] = sorted({os.path.splitext(n)[0] for n in os.listdir(os.path.join(dst, "models")) if n.endswith(".param")})
    else:
        res["realesrgan"] = "MISSING (run with --install)"


def check_manual(res):
    res["blender"] = first(["C:\\Program Files\\Blender Foundation\\Blender*\\blender.exe"]) or "MISSING (the owner installs Blender)"
    rv = "C:\\Program Files\\Blackmagic Design\\DaVinci Resolve\\Resolve.exe"
    res["davinci_resolve"] = rv if os.path.isfile(rv) else "MISSING (the owner installs DaVinci Resolve)"
    api = os.path.join(os.environ.get("PROGRAMDATA", "C:\\ProgramData"), "Blackmagic Design", "DaVinci Resolve", "Support", "Developer", "Scripting", "Modules")
    res["resolve_scripting_modules"] = api if os.path.isdir(api) else "MISSING"
    res["git"] = shutil.which("git") or "MISSING"
    code, out = run(["git", "lfs", "version"], 30)
    res["git_lfs"] = out.strip().split()[0] if code == 0 and out.strip() else "MISSING"
    code, out = run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"], 30)
    res["gpu"] = out.strip().splitlines()[0] if code == 0 and out.strip() else "no NVIDIA GPU found (Real-ESRGAN needs a Vulkan GPU)"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--install", action="store_true", help="install the free tools that are missing")
    ap.add_argument("--dir", help="folder for downloaded tools (default: G:\\AI_Tools if it exists, else ~/AI_Tools)")
    a = ap.parse_args()
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:
            pass
    base = tools_dir(a.dir)
    res = {"tools_dir": base}
    log(("Installing missing free tools" if a.install else "Checking tools (nothing is changed)") + f"; tools folder: {base}")
    check_pip(a.install, res)
    check_ffmpeg(a.install, res)
    check_realesrgan(a.install, base, res)
    check_manual(res)
    for k, v in res.items():
        log(f"  {k:28} {v}")
    missing = [k for k, v in res.items() if isinstance(v, str) and v.startswith(("MISSING", "REFUSED"))]
    if a.install or os.path.exists(OUT):
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        json.dump(res, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        log("saved:", OUT)
    log("all tools found" if not missing else "still missing: " + ", ".join(missing))
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
