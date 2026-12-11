r"""Find local (free) text-to-speech models on this computer. Read-only: never changes anything.

  python voice_discover.py            # prints JSON: candidates, best, notes

Looks in: G:\AI_Tools\MODELS.md (the official list), the folders G:\AI_Tools and E:\AI
(names only, two levels deep), and installed Python packages. Keeps only engines that are known
to speak Persian (or that MODELS.md marks as Persian), ranks them, and names the best.
To add a model: install it, then add a section for it in G:\AI_Tools\MODELS.md with the word
"TTS" and "فارسی"/"Persian" in it, and how to run it.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

MODELS_MD = Path(r"G:\AI_Tools\MODELS.md")
ROOTS = [Path(r"G:\AI_Tools"), Path(r"E:\AI")]
# name keyword -> (display name, speaks Persian?, quality rank: higher is better)
KNOWN = {
    "chatterbox": ("Chatterbox Multilingual", False, 70),
    "f5-tts": ("F5-TTS", False, 65), "f5_tts": ("F5-TTS", False, 65),
    "xtts": ("Coqui XTTS-v2", False, 60), "coqui": ("Coqui TTS", False, 50),
    "fish-speech": ("Fish Speech / OpenAudio", True, 80), "fish_speech": ("Fish Speech / OpenAudio", True, 80),
    "cosyvoice": ("CosyVoice", False, 70), "indextts": ("IndexTTS", False, 70),
    "qwen3-tts": ("Qwen3-TTS", False, 75), "qwen-tts": ("Qwen-TTS", False, 70),
    "piper": ("Piper (fa_IR voices)", True, 40), "mms-tts": ("Meta MMS-TTS fas", True, 30),
    "kokoro": ("Kokoro", False, 55), "bark": ("Bark", False, 35), "orpheus": ("Orpheus", False, 60),
    "vibevoice": ("VibeVoice", False, 70), "higgs-audio": ("Higgs Audio", False, 70),
    "persian-tts": ("Persian TTS", True, 50), "vits-fa": ("VITS Persian", True, 45),
}
PIP_HINTS = {"TTS": "coqui", "piper-tts": "piper", "f5-tts": "f5-tts", "chatterbox-tts": "chatterbox",
             "fish-speech": "fish-speech", "kokoro": "kokoro", "suno-bark": "bark"}


def from_models_md():
    out = []
    if not MODELS_MD.exists():
        return out
    text = MODELS_MD.read_text(encoding="utf-8", errors="replace")
    for sec in re.split(r"\n(?=## )", text):
        head = sec.splitlines()[0] if sec.strip() else ""
        if re.search(r"\bTTS\b|text[- ]to[- ]speech|گفتار|صدا ساز|ساخت صدا", sec, re.I):
            out.append({"name": head.lstrip("# ").strip(), "source": "MODELS.md",
                        "persian": bool(re.search(r"فارسی|Persian|\bfa\b", sec, re.I)),
                        "rank": 90, "how_to_run": "see MODELS.md section"})
    return out


def from_folders():
    out = []
    for root in ROOTS:
        if not root.exists():
            continue
        for p in list(root.glob("*")) + list(root.glob("*/*")):
            low = p.name.lower()
            for key, (name, persian, rank) in KNOWN.items():
                if key in low:
                    out.append({"name": name, "source": str(p), "persian": persian, "rank": rank})
    return out


def from_pip():
    out = []
    try:
        res = subprocess.run([sys.executable, "-m", "pip", "list", "--format=json"],
                             capture_output=True, text=True, timeout=60)
        pkgs = {d["name"].lower() for d in json.loads(res.stdout or "[]")}
    except Exception:  # noqa: BLE001
        return out
    for pkg, key in PIP_HINTS.items():
        if pkg.lower() in pkgs:
            name, persian, rank = KNOWN[key]
            out.append({"name": name, "source": f"pip:{pkg}", "persian": persian, "rank": rank})
    return out


def main():
    found = from_models_md() + from_folders() + from_pip()
    seen, uniq = set(), []
    for c in sorted(found, key=lambda c: -c["rank"]):
        if c["name"] not in seen:
            seen.add(c["name"])
            uniq.append(c)
    persian = [c for c in uniq if c["persian"]]
    result = {"candidates": uniq, "persian_capable": persian, "best": persian[0] if persian else None,
              "note": ("No Persian-capable local TTS model is installed. Use the film's own audio, "
                       "ElevenLabs (paid, with approval) or the user's own file.") if not persian else
                      "Best = highest-ranked Persian-capable model. Run one GPU model at a time."}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
