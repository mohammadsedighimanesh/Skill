"""Build src/timeline.json for the Remotion template (word-level timing).

Two modes:
  plan  : no audio yet. Word times are estimated from --wpm so style frames and the
          shot list can be built and checked before narration (never for the final render).
  audio : word times come from faster-whisper word timestamps of narration.wav, aligned
          line by line to the approved text (the text on screen is always the script text).

usage:
  python build_timeline.py --lines lines.json --shots shots.json --settings 00_settings.json \
      --out video/E01/src/timeline.json [--wpm 110] [--tail 3.5]
  python build_timeline.py ... --audio audio/E01/narration.wav --timing audio/E01/timing.json
"""
import argparse, json, re

PUNCT = "،؛:.؟?!"


def words_of(text):
    return [w for w in text.split() if w.strip()]


def plan_words(lines, wpm, lead=0.4):
    t, out = lead, []
    for ln in lines:
        ws = words_of(ln["text"])
        weights = [max(2, len(re.sub(r"[‌" + PUNCT + "]", "", w))) + 2.5 for w in ws]
        dur = len(ws) / wpm * 60 * 1.0
        k = dur / sum(weights)
        wl, c = [], t
        for w, wt in zip(ws, weights):
            d = wt * k
            wl.append({"w": w, "start": round(c, 3), "end": round(c + d * 0.92, 3)})
            c += d
        out.append({**ln, "start": round(t, 3), "end": round(c, 3), "words": wl})
        t = c + float(ln.get("pause_after", 0.4))
    return out


def norm(s):
    return re.sub(r"[‌ً-ْـ" + PUNCT + r"\s]", "", s)


def audio_words(lines, audio, timing):
    """Align whisper words to script words inside each line's [start,end] from timing.json."""
    from faster_whisper import WhisperModel
    tim = {x["id"]: x for x in json.load(open(timing, encoding="utf-8"))["lines"]}
    model = WhisperModel("medium", device="cpu", compute_type="int8")
    segs, _ = model.transcribe(audio, language="fa", word_timestamps=True, vad_filter=False)
    hyp = [{"w": w.word.strip(), "start": w.start, "end": w.end} for s in segs for w in s.words]
    out = []
    for ln in lines:
        T = tim[ln["id"]]
        ws = words_of(ln["text"])
        inside = [h for h in hyp if h["start"] >= T["start"] - 0.15 and h["end"] <= T["end"] + 0.25]
        wl = []
        if inside:
            # proportional alignment by cumulative character length (robust to whisper splitting words)
            hc = [len(norm(h["w"])) or 1 for h in inside]
            sc = [len(norm(w)) or 1 for w in ws]
            H, S = sum(hc), sum(sc)
            bounds, acc = [], 0
            for h, n in zip(inside, hc):
                bounds.append((acc / H, (acc + n) / H, h)); acc += n
            acc = 0
            for w, n in zip(ws, sc):
                a, b = acc / S, (acc + n) / S; acc += n
                hs = [h for (x, y, h) in bounds if y > a + 1e-6 and x < b - 1e-6] or [bounds[-1][2]]
                wl.append({"w": w, "start": round(hs[0]["start"], 3), "end": round(hs[-1]["end"], 3)})
            for i in range(1, len(wl)):  # monotonic
                wl[i]["start"] = max(wl[i]["start"], wl[i - 1]["start"] + 0.04)
        else:  # fallback: spread over the line
            d = (T["end"] - T["start"]) / len(ws)
            wl = [{"w": w, "start": round(T["start"] + i * d, 3), "end": round(T["start"] + (i + 1) * d, 3)} for i, w in enumerate(ws)]
        out.append({**ln, "start": T["start"], "end": T["end"], "words": wl, "aligned": bool(inside)})
    return out


def chunks_of(lines, max_words=7):
    """subtitle chunks: split at punctuation or max_words, never leave a 1-word orphan."""
    ch = []
    for ln in lines:
        groups, cur = [], []
        for w in ln["words"]:
            cur.append(w)
            if w["w"][-1] in PUNCT or len(cur) >= max_words:
                groups.append(cur); cur = []
        if cur:
            groups.append(cur)
        merged = []
        for g in groups:
            if merged and (len(g) == 1 or len(merged[-1]) == 1) and len(merged[-1]) + len(g) <= max_words + 2:
                merged[-1] = merged[-1] + g
            else:
                merged.append(g)
        for g in merged:
            ch.append({"text": " ".join(x["w"] for x in g), "start": g[0]["start"], "end": g[-1]["end"], "words": g})
    return ch


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lines", required=True)
    ap.add_argument("--shots", required=True)
    ap.add_argument("--settings", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--wpm", type=float, default=110)
    ap.add_argument("--tail", type=float, default=3.5, help="seconds after the last line (end card)")
    ap.add_argument("--audio")
    ap.add_argument("--timing")
    a = ap.parse_args()
    lines = json.load(open(a.lines, encoding="utf-8"))
    shots = json.load(open(a.shots, encoding="utf-8"))
    st = json.load(open(a.settings, encoding="utf-8"))
    mode = "audio" if a.audio else "plan"
    L = audio_words(lines, a.audio, a.timing) if a.audio else plan_words(lines, a.wpm)
    by = {x["id"]: x for x in L}
    last = L[-1]["end"] + float(lines[-1].get("pause_after", 0.5))
    duration = round(last + a.tail, 3)
    S = []
    for i, s in enumerate(shots):
        if s.get("lines"):
            fr = max(0.0, by[s["lines"][0]]["start"] - 0.3) if i else 0.0
        else:
            fr = round(last, 3)
        S.append({**s, "from": round(fr, 3)})
    for i, s in enumerate(S):
        s["to"] = S[i + 1]["from"] if i + 1 < len(S) else duration
    sub = st.get("subtitles", {})
    tl = {"mode": mode, "duration": duration, "lines": L, "shots": S, "chunks": chunks_of(L),
          "subtitles": {"enabled": sub.get("enabled", True), "size": sub.get("size", "large"),
                        "position": sub.get("position", "bottom"), "highlight": sub.get("highlight", False)},
          "audio": "narration.wav" if a.audio else None}
    json.dump(tl, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{mode}: {len(L)} lines, {len(S)} shots, {len(tl['chunks'])} chunks, duration {duration}s")


if __name__ == "__main__":
    main()
