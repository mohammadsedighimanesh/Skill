r"""Dialogue timeline of a film, to choose teaser cuts (and as a draft for SRT).

  python transcribe.py film.mp4 out.json [--model small] [--srt out.srt]

Uses faster-whisper on CPU (int8), Persian. Output JSON: [{"start", "end", "text"}].
Whisper text is a rough guide: check names and spelling before using it in an SRT.
"""
import argparse
import json
import subprocess
import wave
from pathlib import Path

import numpy as np


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("film")
    ap.add_argument("out")
    ap.add_argument("--model", default="small")
    ap.add_argument("--srt")
    a = ap.parse_args()
    wav = Path(a.out).with_suffix(".16k.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", a.film, "-vn", "-ac", "1", "-ar", "16000",
                    "-c:a", "pcm_s16le", str(wav)], check=True)
    with wave.open(str(wav)) as w:
        audio = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    from faster_whisper import WhisperModel
    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    segs, _ = model.transcribe(audio, language="fa", vad_filter=True, beam_size=5)
    rows = [{"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip()} for s in segs]
    Path(a.out).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    if a.srt:
        Path(a.srt).write_text("\n".join(
            f"{i}\n{srt_time(r['start'])} --> {srt_time(r['end'])}\n{r['text']}\n"
            for i, r in enumerate(rows, 1)), encoding="utf-8")
    wav.unlink()
    print(f"{len(rows)} lines -> {a.out}")


if __name__ == "__main__":
    main()
