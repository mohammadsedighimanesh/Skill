"""Persian narration with MOSS-TTS-Nano-Persian (local, free) for book-to-video.

Loads the model once, makes one wav per line, trims silence, checks every line
with faster-whisper (Persian), retries a bad line once with another seed,
then joins the lines with pauses, normalises loudness with ffmpeg and writes
timing.json (line id, text, start, end, transcript, cer).

Run with the MOSS venv python, from anywhere:
  <venv>/python.exe tts_moss.py --lines lines.json --out audio/E01 --ref ref.wav \
      --moss-repo E:/AIModels/persian-tts/MOSS-TTS-Nano
lines.json: [{"id": "L01", "text": "...", "pause_after": 0.4}, ...]
Set HF_HOME to the model cache before running.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 48000
CER_LIMIT = 0.12


def norm(t: str) -> str:
    t = t.replace("\u200c", "").replace("ي", "ی").replace("ك", "ک")
    t = re.sub(r"[^\w]", "", t, flags=re.UNICODE)
    return t


def cer(ref: str, hyp: str) -> float:
    r, h = norm(ref), norm(hyp)
    if not r:
        return 0.0
    prev = list(range(len(h) + 1))
    for i, rc in enumerate(r, 1):
        cur = [i] + [0] * len(h)
        for j, hc in enumerate(h, 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (rc != hc))
        prev = cur
    return prev[-1] / len(r)


def to_mono48(path: Path) -> np.ndarray:
    a, sr = sf.read(str(path), dtype="float32", always_2d=True)
    a = a.mean(axis=1)
    if sr != SR:
        import torch, torchaudio
        a = torchaudio.functional.resample(torch.from_numpy(a), sr, SR).numpy()
    return a


def trim(a: np.ndarray, thr_db: float = -42.0, pad: float = 0.06) -> np.ndarray:
    win = int(0.02 * SR)
    if len(a) < win * 3:
        return a
    frames = len(a) // win
    rms = np.sqrt((a[: frames * win].reshape(frames, win) ** 2).mean(axis=1) + 1e-12)
    db = 20 * np.log10(rms)
    voiced = np.where(db > thr_db)[0]
    if len(voiced) == 0:
        return a
    s = max(0, voiced[0] * win - int(pad * SR))
    e = min(len(a), (voiced[-1] + 1) * win + int(pad * SR))
    return a[s:e]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lines", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ref", required=True, help="reference voice wav (voice_clone)")
    ap.add_argument("--moss-repo", required=True)
    ap.add_argument("--checkpoint", default="nimaaaAI/MOSS-TTS-Nano-Persian")
    ap.add_argument("--codec", default="OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--tries", type=int, default=2)
    ap.add_argument("--default-pause", type=float, default=0.4)
    ap.add_argument("--whisper", default="medium")
    ap.add_argument("--lufs", type=float, default=-16.0)
    ap.add_argument("--only", nargs="*", help="regenerate only these line ids")
    args = ap.parse_args()

    import torch
    from transformers import AutoModelForCausalLM
    from faster_whisper import WhisperModel

    out = Path(args.out)
    (out / "lines").mkdir(parents=True, exist_ok=True)
    lines = json.loads(Path(args.lines).read_text(encoding="utf-8"))

    dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    dtype = torch.bfloat16 if dev.type == "cuda" else torch.float32
    model = AutoModelForCausalLM.from_pretrained(args.checkpoint, trust_remote_code=True)
    model.to(device=dev, dtype=dtype)
    if hasattr(model, "_set_attention_implementation"):
        model._set_attention_implementation("sdpa" if dev.type == "cuda" else "eager")
    model.eval()
    asr = WhisperModel(args.whisper, device="cpu", compute_type="int8")

    report = []
    for ln in lines:
        lid, text = ln["id"], ln["text"]
        final = out / "lines" / f"{lid}.wav"
        if args.only and lid not in args.only and final.exists():
            a = to_mono48(final)
            report.append({**ln, "dur": len(a) / SR, "cer": ln.get("cer"), "transcript": ln.get("transcript", "")})
            continue
        best = None
        for t in range(args.tries):
            seed = args.seed + t * 101
            torch.manual_seed(seed)
            torch.cuda.manual_seed_all(seed)
            raw = out / "lines" / f"{lid}_raw{t}.wav"
            model.inference(
                text=text, output_audio_path=str(raw), mode="voice_clone",
                prompt_audio_path=args.ref, text_tokenizer_path=args.checkpoint,
                audio_tokenizer_type="moss-audio-tokenizer-nano",
                audio_tokenizer_pretrained_name_or_path=args.codec,
                device=dev, max_new_frames=600, do_sample=True, use_kv_cache=True,
            )
            a = trim(to_mono48(raw))
            a16 = to_mono16(a)
            segs, _ = asr.transcribe(a16, language="fa", beam_size=5)
            hyp = " ".join(s.text.strip() for s in segs)
            c = cer(text, hyp)
            print(f"{lid} try{t} seed={seed} dur={len(a)/SR:.2f}s cer={c:.3f} | {hyp}", flush=True)
            if best is None or c < best[0]:
                best = (c, a, hyp, seed)
            if c <= CER_LIMIT:
                break
        c, a, hyp, seed = best
        sf.write(str(final), a, SR)
        report.append({**ln, "dur": len(a) / SR, "cer": round(c, 3), "transcript": hyp, "seed": seed})

    # join with pauses
    parts, t0, timing = [], 0.0, []
    lead = np.zeros(int(0.3 * SR), dtype=np.float32)
    parts.append(lead)
    t0 = len(lead) / SR
    for r in report:
        a = to_mono48(out / "lines" / f"{r['id']}.wav")
        timing.append({"id": r["id"], "text": r["text"], "start": round(t0, 3), "end": round(t0 + len(a) / SR, 3),
                       "cer": r.get("cer"), "transcript": r.get("transcript", "")})
        parts.append(a)
        pause = float(r.get("pause_after", args.default_pause))
        parts.append(np.zeros(int(pause * SR), dtype=np.float32))
        t0 += len(a) / SR + pause
    joined = np.concatenate(parts)
    rawj = out / "narration_raw.wav"
    sf.write(str(rawj), joined, SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(rawj), "-af",
                    f"loudnorm=I={args.lufs}:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "1",
                    str(out / "narration.wav")], check=True)
    total = len(joined) / SR
    (out / "timing.json").write_text(json.dumps({"duration": round(total, 3), "lines": timing},
                                                ensure_ascii=False, indent=2), encoding="utf-8")
    bad = [r["id"] for r in report if r.get("cer") is not None and r["cer"] > CER_LIMIT]
    print(f"done: {len(report)} lines, {total:.1f}s, lines over CER {CER_LIMIT}: {bad}")


def to_mono16(a: np.ndarray) -> np.ndarray:
    import torch, torchaudio
    return torchaudio.functional.resample(torch.from_numpy(a), SR, 16000).numpy()


if __name__ == "__main__":
    sys.exit(main())
