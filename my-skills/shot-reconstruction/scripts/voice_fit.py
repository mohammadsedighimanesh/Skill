"""The approved voice on the model's own lips. The picture is never touched; the voice changes speed, not pitch.

Use it when the take is right (picture, lips, timing) and only the pronunciation of the model's voice is wrong,
and the model says the same words as the approved line. Proved on B018 T08 (2026-12-24), accepted by the owner.

   python -B voice_fit.py words TAKE.mp4 VOICE.wav OUT.txt [--lang fa]
        rough word times in both sounds and, first of all, whether the words are the same (needs faster_whisper).
   python -B voice_fit.py pair  TAKE.mp4 T0 T1 VOICE.wav T0 T1 OUT.jpg
        two spectrograms with a line every .05 s: read the landmarks from them (s/sh noise, silence before b, k, d, start of a vowel).
   python -B voice_fit.py rates MAP.json
        speed between every two landmarks. FAST above 1.5, SLOW below .7: listen there, or move a landmark whose mouth is not seen.
   python -B voice_fit.py make  TAKE.mp4 VOICE.wav MAP.json OUT.mp4 [--under -21] [--gain 0]
        OUT.mp4 = the picture stream copied bit for bit + the model's own ambience without its voice + the fitted voice.
        Beside it: OUT_voice.wav (fitted voice alone, for the Resolve dialogue track) and OUT_ambience.wav.

MAP.json: {"lines": [{"name": "king 1", "map": [[second in VOICE, second in TAKE], ...]}, ...],
           "model_voice": [[from, to], ...]}      every stretch of the take where the model's own voice, breath or murmur is heard
Example: examples_B018/voice_map_T08.json.

Read the landmarks twice: once against the model's sound, then against the mouth itself (lip_table.py strip). The mouth wins:
in T08 Siamak's lips ran about two frames ahead of the model's own sound. While the mouth is hidden the line may start earlier,
so the visible part needs less speed. The approved file is only read. The result is judged by the owner's ear.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np

SR = 48000


def read(path, ch=1, sr=SR):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float)
    return x if ch == 1 else x.reshape(-1, ch)


def rates(lines, fast=1.5, slow=.7):
    out, end = [], -1.0
    for l in lines:
        m = l["map"]
        if len(m) < 2 or any(b[0] <= a[0] or b[1] <= a[1] for a, b in zip(m, m[1:])): raise ValueError(f'{l.get("name")}: a map needs two points or more and must run forward in both sounds')
        if m[0][1] < end: raise ValueError(f'{l.get("name")}: starts before the line before it has ended')
        end = m[-1][1]
        for a, b in zip(m, m[1:]):
            r = (b[0] - a[0]) / (b[1] - a[1]); out.append(dict(name=l.get("name", ""), at=a[1], to=b[1], rate=r, flag="FAST" if r > fast else "SLOW" if r < slow else ""))
    return out


def fit(x, lines, n):
    """Overlap-add of 24 ms pieces, each taken where it best continues the one before it (WSOLA): speed changes, pitch does not."""
    rates(lines); W = int(.024 * SR); H = W // 2; R = int(.0075 * SR); w = np.hanning(W + 1)[:W]; pad = W * 2 + R; x = np.pad(x, (pad, pad + SR)); out = np.zeros(n)
    for l in lines:
        s, t = np.array(l["map"], float).T * SR; N = int(t[-1] - t[0]); y = np.zeros(N + 2 * W); g = np.zeros(N + 2 * W); prev = None
        for k in range(0, N + H, H):
            c = int(np.interp(t[0] + k, t, s)) + pad
            if prev is not None:
                ref = x[prev + H:prev + H + W]; z = x[c - R:c + R + W]
                c += int(np.argmax(np.correlate(z, ref, "valid") / np.sqrt(np.convolve(z ** 2, np.ones(W), "valid") + 1e-9))) - R
            y[k:k + W] += x[c:c + W] * w; g[k:k + W] += w; prev = c
        y = (y / np.maximum(g, .3))[:N]; f = int(.012 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
        p = int(t[0]); e = min(n, p + N); out[p:e] += y[:e - p]
    return out


def air(m, speech, seed=8):
    """The model's sound with every speech stretch replaced by fresh noise of the same colour as the quiet moments around it."""
    from scipy.signal import istft, stft
    kw = dict(fs=SR, nperseg=2048, noverlap=1536); n = len(m); rng = np.random.default_rng(seed); _, t, Z = stft(m.T, **kw); P = np.abs(Z) ** 2; talk = np.zeros(len(t), bool); T = np.arange(n) / SR; bed = m.copy()
    for a, b in speech: talk |= (t > a - .03) & (t < b + .03)
    for a, b in speech:
        near = ~talk & (t > a - 1.6) & (t < b + 1.6)
        if near.sum() < 8: raise ValueError(f"no quiet moment within 1.6 s of {a}-{b}: give ambience from the library instead")
        e = P[:, :, near].sum((0, 1)); q = np.where(near)[0][e <= np.percentile(e, 60)]; psd = np.median(P[:, :, q], 2) / np.log(2)
        _, _, N = stft(rng.standard_normal((m.shape[1], n)), **kw); _, y = istft(N * np.sqrt(psd / np.mean(np.abs(N) ** 2))[:, :, None], **kw); y = np.pad(y, ((0, 0), (0, max(0, n - y.shape[1]))))[:, :n].T
        k = np.clip(np.minimum((T - a) / .04 + .5, (b - T) / .04 + .5), 0, 1)[:, None]; bed = np.where(k > 0, bed * np.sqrt(1 - k) + y * np.sqrt(k), bed)
    return bed


def make(take, voice, spec, out, under=-21.0, gain=0.0):
    from scipy.io import wavfile
    from scipy.signal import butter, fftconvolve, sosfilt, sosfiltfilt
    out = Path(out); wavs = [out.with_name(out.stem + s) for s in ("_voice.wav", "_ambience.wav")]
    for p in (out, *wavs):
        if p.exists(): raise FileExistsError(f"{p} exists: give a new name")
    m = read(take, 2); n = len(m); bed = air(m, spec["model_voice"]); dx = sosfiltfilt(butter(2, 75, "highpass", fs=SR, output="sos"), fit(read(voice), spec["lines"], n))
    act = lambda s: 20 * np.log10(np.sqrt((s[np.abs(s) > np.abs(s).max() * .05] ** 2).mean()) + 1e-9)
    for l in spec["lines"]:      # each line follows the level of the model's own line, at most 6 dB either way
        i, j = int(l["map"][0][1] * SR), int(l["map"][-1][1] * SR); dx[i:j] *= 10 ** (np.clip(act(m[i:j].mean(1)) - act(dx[i:j]), -6, 6) / 20)
    ir = np.random.default_rng(8).standard_normal((SR // 2, 2)) * np.exp(-np.arange(SR // 2) / SR / .1)[:, None]; ir = sosfilt(butter(2, [250, 3800], "bandpass", fs=SR, output="sos"), ir, axis=0); ir /= np.sqrt((ir ** 2).sum(0)); p = SR // 50
    DX = np.stack([dx, dx], 1) + np.stack([np.concatenate([np.zeros(p), fftconvolve(dx, ir[:, k])])[:n] for k in (0, 1)], 1) * 10 ** (under / 20)
    wavfile.write(wavs[0], SR, DX.astype(np.float32)); wavfile.write(wavs[1], SR, bed.astype(np.float32)); mix = (bed + DX) * 10 ** (gain / 20)
    r = subprocess.run(["ffmpeg", "-v", "error", "-n", "-i", str(take), "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "alimiter=limit=0.8:level=disabled:latency=1", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", str(out)], input=mix.astype(np.float32).tobytes())
    if r.returncode: raise SystemExit("ffmpeg failed")
    sig = [subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-map", "0:v", "-c", "copy", "-f", "md5", "-"], capture_output=True, text=True).stdout.strip() for f in (take, out)]
    print("picture unchanged", "PASS" if sig[0] == sig[1] else "FAIL"); hp = lambda x: sosfiltfilt(butter(4, 150, "highpass", fs=SR, output="sos"), x); s, o = hp(read(out)), hp(m.mean(1))      # rumble below 150 Hz correlates by chance
    for a, b in spec["model_voice"]:
        i, j = int((a + .05) * SR), int((b - .05) * SR); c = float(np.corrcoef(s[i:j], o[i:j])[0, 1]); print(f"model voice {a:.2f}-{b:.2f} correlation {c:+.3f}", "PASS" if abs(c) < .15 else "FAIL")
    return sig[0] == sig[1]


def pair(take, a0, a1, voice, b0, b1, out):
    import cv2
    from scipy.signal import stft
    im = []
    for p, t0, t1, lab in ((take, a0, a1, "take"), (voice, b0, b1, "approved voice")):
        f, t, Z = stft(read(p, sr=16000), 16000, nperseg=200, noverlap=168, nfft=1024); L = 20 * np.log10(np.abs(Z) + 1e-7)[f < 6000][:, (t >= t0) & (t < t1)]; L = np.clip((L - L.max() + 58) / 58, 0, 1)
        g = cv2.cvtColor(255 - (cv2.resize(L[::-1], (1900, 420)) * 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)
        for k in range(int(np.ceil(t0 * 20)), int(t1 * 20) + 1):
            x = int((k / 20 - t0) / (t1 - t0) * 1900); cv2.line(g, (x, 0), (x, 420), (0, 0, 255) if k % 2 == 0 else (255, 190, 150), 1)
            if k % 2 == 0: cv2.putText(g, f"{k / 20:.1f}", (x + 3, 14), 0, .5, (200, 0, 0), 1)
        cv2.putText(g, lab, (6, 410), 0, .7, (0, 120, 0), 2); im.append(g)
    cv2.imencode(".jpg", np.vstack(im))[1].tofile(str(out))


def words(take, voice, out, lang="fa"):
    from faster_whisper import WhisperModel
    try: w = WhisperModel("large-v3", device="cuda", compute_type="float16")
    except Exception: w = WhisperModel("large-v3", device="cpu", compute_type="int8")
    t = []
    for n, p in (("take", take), ("voice", voice)):
        s, _ = w.transcribe(str(p), language=lang, word_timestamps=True, condition_on_previous_text=False); t += [f"{n} {x.start:.2f} {x.end:.2f} {x.word}" for g in s for x in g.words]
    Path(out).write_text("\n".join(t), encoding="utf-8")


def main(a):
    opt = lambda k, d: a[a.index(k) + 1] if k in a else d
    if a[:1] == ["words"]: return words(a[1], a[2], a[3], opt("--lang", "fa"))
    if a[:1] == ["pair"]: return pair(a[1], float(a[2]), float(a[3]), a[4], float(a[5]), float(a[6]), a[7])
    if a[:1] == ["rates"]:
        for r in rates(json.loads(Path(a[1]).read_text(encoding="utf-8"))["lines"]): print(f'{r["name"]:12} {r["at"]:7.3f}-{r["to"]:.3f}  x{r["rate"]:.2f} {r["flag"]}')
        return
    if a[:1] == ["make"]: return 0 if make(a[1], a[2], json.loads(Path(a[3]).read_text(encoding="utf-8")), a[4], float(opt("--under", -21)), float(opt("--gain", 0))) else 1
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
