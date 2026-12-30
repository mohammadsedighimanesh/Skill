r"""Instagram parts of a film longer than 3 minutes (owner's rule 2026-12-19).

A Reel must stay under 3 minutes, so a long film is cut into parts that follow each other with nothing repeated
and nothing left out. Every part is a finished Reel under 3 minutes (2:58 at most): opening card (3 s, names + «بخش k از N»),
the story part with the films' watermark, end card (5.5 s, website and addresses), CinaTech sound logo on both
cards, 1280x720, -14 LUFS, aimed under 20 MB. Each part gets its own 1080x1920 cover.

  python parts.py QA_vNNN/plan.json plan     proposes the cut points -> QA_vNNN/parts.json and prints the table
  python parts.py QA_vNNN/plan.json build    builds every part and cover listed in parts.json (long: background)

plan: the film's own opening title and end credits are left out (each part has its own cards). Cut points are
put inside a silence, on a shot change when one is there; a cut that had to fall inside sound is marked
"check": true. Look at a frame and listen at every cut, then edit parts.json if needed ("start"/"end" in
seconds of the FINAL film, "cover_t" and "cover_x" for the cover) before build. A film of 3 minutes or less
needs no parts: the script says so and writes nothing. Never overwrites.
"""
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402
import quality as Q  # noqa: E402
import overlays as O  # noqa: E402

REEL_LIMIT = 180.0          # Instagram: a Reel is under 3 minutes
PART_MAX = 178.0            # owner's rule 2026-12-21: each part under 3 minutes, cards included (2 s margin)
OPEN_SEC, END_SEC = 3.0, 5.5
PART_MAX_MB = 19.5          # owner's wish: under 20 MB
SEARCH = 12.0               # how far a cut may move from the even split to reach a silence
W, H = 1920, 1080
STING = C.ASSETS / "logo" / "cinatech-logo-sting.mp4"


def load(plan_path):
    pj = json.loads(Path(plan_path).read_text(encoding="utf-8"))
    form, plan = pj["form"], pj["plan"]
    out, n = Path(plan["out_dir"]), plan["names"]
    if "instagram" not in plan.get("outputs", C.OUTPUTS):
        sys.exit("Instagram is not in this plan's outputs (owner's choice): no parts are made.")
    return form, plan, out, n, out / n["final"], out / n["qa_dir"]


def body_window(qa, dur):
    tj = qa / "titles" / "titles.json"
    if tj.exists():
        t = json.loads(tj.read_text(encoding="utf-8"))
        return float(t.get("open_sec", 0)), min(dur, float(t.get("open_sec", 0)) + float(t["film_sec"]))
    return 0.0, dur


def detect(src):
    """Silences (start, end) and shot-change times of the whole film."""
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(src), "-vn", "-af",
                          "silencedetect=n=-32dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True,
                         encoding="utf-8", errors="replace").stderr
    st = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", err)]
    en = [float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", err)]
    sil = list(zip(st, en + [1e9] * (len(st) - len(en))))
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(src), "-an", "-vf",
                          "scale=320:-2,select='gt(scene,0.25)',showinfo", "-f", "null", "-"], capture_output=True,
                         text=True, encoding="utf-8", errors="replace").stderr
    return sil, [float(x) for x in re.findall(r"pts_time:([\d.]+)", err)]


def pick_cut(ideal, lo, hi, sil, scenes):
    """Best cut near ideal inside [lo, hi]: a shot change inside a silence, else a silence, else a shot change."""
    best = None
    for a, b in sil:
        a, b = max(a, lo), min(b, hi)
        if b <= a:
            continue
        inside = [s for s in scenes if a - 0.05 <= s <= b + 0.05]
        t = min(inside, key=lambda s: abs(s - ideal)) if inside else min(max(ideal, a + 0.05), b - 0.05) if b - a > 0.1 else (a + b) / 2
        rank = (0 if inside else 1, abs(t - ideal))
        if best is None or rank < best[0]:
            best = (rank, t, "silence+shot change" if inside else "silence")
    if best:
        return best[1], best[2], False
    near = [s for s in scenes if lo <= s <= hi]
    if near:
        return min(near, key=lambda s: abs(s - ideal)), "shot change (sound continues)", True
    return ideal, "even split (inside sound and inside a shot)", True


def make_plan(plan_path):
    form, plan, out, n, src, qa = load(plan_path)
    dur = C.probe(src)["duration"]
    if dur <= REEL_LIMIT:
        print(json.dumps({"parts": 0, "film_sec": round(dur, 1),
                          "note": "3 minutes or less: the single Instagram film is the Reel, no parts needed"}))
        return
    a, b = body_window(qa, dur)
    body_max = PART_MAX - OPEN_SEC - END_SEC
    count = math.ceil((b - a) / (body_max - 1.0))
    sil, scenes = detect(src)
    cuts, notes = [a], []
    for k in range(1, count):
        ideal = a + (b - a) * k / count
        lo = max(cuts[-1] + 30.0, ideal - SEARCH, b - (count - k) * body_max)
        hi = min(ideal + SEARCH, cuts[-1] + body_max)
        t, how, check = pick_cut(ideal, lo, max(hi, lo), sil, scenes)
        cuts.append(round(t, 3))
        notes.append((how, check))
    cuts.append(round(b, 3))
    v = f"v{plan['version']:03d}"
    parts = []
    for k in range(count):
        tag = f"P{k + 1:02d}of{count:02d}"
        s, e = cuts[k], cuts[k + 1]
        parts.append({"k": k + 1, "start": s, "end": e, "body_sec": round(e - s, 2),
                      "total_sec": round(e - s + OPEN_SEC + END_SEC, 2),
                      "cut_at_end": notes[k][0] if k < count - 1 else "end of the story",
                      "check": bool(k < count - 1 and notes[k][1]),
                      "cover_t": round(s + (e - s) * 0.35, 2), "cover_x": 0.5,
                      "file": f"{plan['base']}_INSTAGRAM_{tag}_{v}_WM.mp4",
                      "cover": f"{plan['base']}_COVER_INSTAGRAM_{tag}_{v}.jpg"})
    dst = qa / "parts.json"
    if dst.exists():
        sys.exit(f"Already exists, nothing was changed: {dst} (edit it, or delete it to plan again)")
    dst.write_text(json.dumps({"film_sec": round(dur, 2), "story": [round(a, 3), round(b, 3)], "count": count,
                               "parts": parts}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"film {dur:.1f} s, story {a:.1f}-{b:.1f} s -> {count} parts  ({dst})")
    for p in parts:
        print(f"  part {p['k']}/{count}: {p['start']:8.2f} - {p['end']:8.2f}  total {p['total_sec']:6.1f} s  "
              f"cut: {p['cut_at_end']}{'   <-- CHECK THIS CUT' if p['check'] else ''}")


def label(form, k, count):
    part = f"بخش {k} از {count}".translate(O.FA_DIGITS)
    if form.get("kind") != "film" and form.get("episode"):
        return f"فصل {form.get('season', 1)} · قسمت {form['episode']} · ".translate(O.FA_DIGITS) + part, part
    return part, part


def validate(pp, dur):
    parts, (a, b) = pp["parts"], pp["story"]
    prob = []
    if abs(parts[0]["start"] - a) > 0.05 or abs(parts[-1]["end"] - b) > 0.05:
        prob.append("the parts do not start and end with the story")
    for p, q in zip(parts, parts[1:]):
        if abs(p["end"] - q["start"]) > 0.001:
            prob.append(f"part {p['k']} ends at {p['end']} but part {q['k']} starts at {q['start']}: a gap or a repeat")
    for p in parts:
        total = p["end"] - p["start"] + OPEN_SEC + END_SEC
        if total > PART_MAX + 0.05:
            prob.append(f"part {p['k']} would be {total:.1f} s (limit {PART_MAX:.0f})")
        if p["end"] - p["start"] < 20:
            prob.append(f"part {p['k']} is shorter than 20 s")
    return prob


def cover(src, form, p, count, dst, work):
    import covers as CV
    from PIL import Image
    f = CV.grab(src, p["cover_t"], work)
    cw = int(f.height * 9 / 16)
    x0 = int(min(max(p.get("cover_x", 0.5) * f.width - cw / 2, 0), f.width - cw))
    ig = f.crop((x0, 0, x0 + cw, f.height)).resize((1080, 1920), Image.LANCZOS)
    CV.shade(ig, 860, 1640)
    blk = CV.title_block(form, 1.4)
    if blk.width > 1000:
        blk = blk.resize((1000, int(blk.height * 1000 / blk.width)), Image.LANCZOS)
    tag = O.text_img(label(form, p["k"], count)[1], O.find_font(O.FA_BOLD), 64, O.CREAM, True)
    top = 1600 - blk.height - tag.height - 26
    O.paste_center(ig, O.shadow(blk, 10, 0.8), top=top + 4)
    O.paste_center(ig, blk, top=top)
    O.paste_center(ig, O.shadow(tag, 8, 0.8), top=1600 - tag.height + 3)
    O.paste_center(ig, tag, top=1600 - tag.height)
    O.paste_center(ig, O.mark(64), top=330)
    ig.convert("RGB").save(dst, quality=92)


def build_part(src, info, form, p, count, out, work):
    import watermark as WMK
    dst = out / p["file"]
    if dst.exists():
        print(f"exists, skipped: {dst.name}")
        return None
    fps = info["fps"]
    dur = p["end"] - p["start"]
    full, _ = label(form, p["k"], count)
    op, en = work / f"open{p['k']}.png", work / f"end{p['k']}.png"
    O.opening_card_wide(op, form["series_fa"], form["title_fa"], full, form.get("series_en"), form.get("title_en"))
    O.end_card_wide(en, form["series_fa"], f"{form['title_fa']} · {label(form, p['k'], count)[1]}")
    wm = C.ASSETS / "watermark" / "cinatech-watermark-1080p.png"
    wx, wy = (2 * int(-(-c * 1.5 // 2)) for c in WMK.CORNERS[0])

    def sting(idx, sec, name):
        return (f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{sec},asetpts=PTS-STARTPTS,"
                f"apad=whole_dur={sec},afade=t=out:st={sec - 0.8:.2f}:d=0.8[{name}]")

    cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{p['start']:.3f}", "-t", f"{dur:.3f}", "-i", src,
           "-loop", "1", "-framerate", fps, "-t", f"{OPEN_SEC}", "-i", op,
           "-loop", "1", "-framerate", fps, "-t", f"{END_SEC}", "-i", en]
    if STING.exists():
        cmd += ["-i", STING, "-i", STING]
        ao, ae = sting(3, OPEN_SEC, "ao"), sting(4, END_SEC, "ae")
    else:
        cmd += ["-f", "lavfi", "-t", f"{OPEN_SEC}", "-i", "anullsrc=r=48000:cl=stereo",
                "-f", "lavfi", "-t", f"{END_SEC}", "-i", "anullsrc=r=48000:cl=stereo"]
        ao, ae = "[3:a]anull[ao]", "[4:a]anull[ae]"
    cmd += ["-loop", "1", "-framerate", fps, "-i", wm]
    card = f"scale={W}:{H}:out_color_matrix=bt709:out_range=tv,setsar=1,fps={fps},format=yuv420p"
    g = [f"[0:v]{C.tag709(info)}scale={W}:{H}:flags=lanczos,setsar=1,fps={fps},format=yuv420p,fade=t=in:st=0:d=0.3,"
         f"fade=t=out:st={dur - 0.3:.3f}:d=0.3[mv]",
         f"[0:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.08,"
         f"afade=t=out:st={max(dur - 0.25, 0):.3f}:d=0.25[ma]",
         f"[5:v]format=rgba,trim=0:{dur:.3f},fade=t=in:st=0.3:d=0.8:alpha=1,"
         f"scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[wm]",
         f"[mv][wm]overlay={wx}:{wy}:shortest=1[m1]",
         f"[1:v]{card},fade=t=in:st=0:d=0.4,fade=t=out:st={OPEN_SEC - 0.35:.2f}:d=0.35[ov]", ao,
         f"[2:v]{card},fade=t=in:st=0:d=0.5[ev]", ae,
         "[ov][ao][m1][ma][ev][ae]concat=n=3:v=1:a=1[vout][aout]"]
    premix = work / f"part{p['k']}.mkv"
    cmd += ["-filter_complex", ";".join(g), "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-preset", "medium",
            "-crf", "10", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
            "-color_trc", "bt709", "-c:a", "pcm_s16le", "-ar", "48000", premix]
    C.run(cmd)
    pick = Q.pick_bitrate(premix, 1280, 720, PART_MAX_MB, Q.IG_AUDIO_K)
    log = str(work / f"pass{p['k']}")
    v = ["-vf", "scale=1280:720:flags=lanczos", *Q.X264, "-b:v", f"{pick['kbps']}k", "-passlogfile", log,
         "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
    C.run(["ffmpeg", "-y", "-v", "error", "-i", premix, *v, "-pass", "1", "-an", "-f", "mp4", Q.NUL])
    C.run(["ffmpeg", "-n", "-v", "error", "-i", premix, *v, "-pass", "2", "-af", C.loudnorm_filter(premix),
           "-c:a", "aac", "-b:a", f"{Q.IG_AUDIO_K}k", "-ar", "48000", "-movflags", "+faststart", dst])
    premix.unlink()
    i = C.probe(dst)
    return {"file": dst.name, "sec": round(i["duration"], 2), "mb": round(dst.stat().st_size / 1e6, 2),
            "kbps": pick["kbps"], "phone_vmaf": pick["phone_vmaf"], "limited_by_size": pick["limited_by_size"]}


def build(plan_path):
    form, plan, out, n, src, qa = load(plan_path)
    pj = qa / "parts.json"
    if not pj.exists():
        sys.exit("Run 'plan' first and look at the cut points.")
    pp = json.loads(pj.read_text(encoding="utf-8"))
    info = C.probe(src)
    prob = validate(pp, info["duration"])
    if prob:
        sys.exit("parts.json has problems:\n" + "\n".join(prob))
    res = []
    with tempfile.TemporaryDirectory(dir=qa) as tmp:
        work = Path(tmp)
        for p in pp["parts"]:
            r = build_part(src, info, form, p, pp["count"], out, work)
            c = out / p["cover"]
            if not c.exists():
                cover(src, form, p, pp["count"], c, work)
            if r:
                res.append(r)
                print(json.dumps(r, ensure_ascii=False))
    (qa / "parts_quality.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 3 or sys.argv[2] not in ("plan", "build"):
        sys.exit(__doc__)
    (make_plan if sys.argv[2] == "plan" else build)(sys.argv[1])
