"""Find safe cut points between the master take (A) and a stretched take (B).

python cuts.py --stretch 1.0534 --va sep/htdemucs/A48/vocals.wav --vb sep/htdemucs/B48/vocals.wav \
               --na sep/htdemucs/A48/no_vocals.wav --nb sep/htdemucs/B48/no_vocals.wav joins.json

joins.json (times in MASTER A seconds and STRETCHED B seconds):
{"j01_B_to_A_verse4": {"win": [72.5, 77.5], "anchor": [75.94, 72.14], "mode": "beat"},
 "j02_A_to_B_oneline": {"win": [133.6, 135.4], "anchor": [134.60, 121.03], "mode": "gap"}}
 - anchor: the same sung word onset in A and in B (from whisper word timestamps on the vocal
   stems). It gives the rough offset; the accompaniment onsets then fix it to the exact beat.
   Without an anchor the DTW map (wp.npy) is used, which is weak inside instrumental gaps.
 - mode "beat": cut on a beat of A where both vocals are quiet (section joins).
   mode "gap": cut at the quietest 10 ms point (between two words inside a phrase).
Stems are of the UNSTRETCHED takes; --stretch = B original length / B stretched length.
Prints the 3 best candidates per join and writes cuts.json:
 {name: {"a": cut in A, "b": cut in B stretched, "offset": b-a, "corr": accompaniment match,
         "voc_a": vocal level A, "voc_b": vocal level B}}  (levels: 1.0 = loud singing)."""
import argparse, json, numpy as np, librosa

ap = argparse.ArgumentParser()
for k in ('va', 'vb', 'na', 'nb'): ap.add_argument('--' + k, required=True)
ap.add_argument('--stretch', type=float, required=True)
ap.add_argument('joins')
a = ap.parse_args()

SR, H = 22050, 220          # 10 ms frames
fps = SR / H

def load(p, stretch=1.0):
    y, _ = librosa.load(p, sr=SR)
    return librosa.resample(y, orig_sr=SR, target_sr=SR / stretch) if stretch != 1.0 else y

va, vb = load(a.va), load(a.vb, a.stretch)
na, nb = load(a.na), load(a.nb, a.stretch)
rms = lambda y: librosa.feature.rms(y=y, frame_length=1024, hop_length=H)[0]
ra, rb = rms(va), rms(vb)
ref = max(np.percentile(ra, 95), np.percentile(rb, 95))
oa = librosa.onset.onset_strength(y=na, sr=SR, hop_length=H)
ob = librosa.onset.onset_strength(y=nb, sr=SR, hop_length=H)
_, bt = librosa.beat.beat_track(onset_envelope=oa, sr=SR, hop_length=H, tightness=400)
ba = librosa.frames_to_time(bt, sr=SR, hop_length=H)
try:
    wp = np.load('wp.npy')
except FileNotFoundError:
    wp = None

def lvl(r, t, w):
    i0, i1 = int((t - w) * fps), int((t + w) * fps) + 1
    return float(r[max(i0, 0):max(i1, 1)].max()) / ref

def fix_offset(t, d0, win=3.0, lag=0.22):
    sa = oa[int((t - win) * fps):int((t + win) * fps)]
    best = (-1.0, d0)
    for L in range(-int(lag * fps), int(lag * fps) + 1):
        d = d0 + L / fps
        s = ob[int((t + d - win) * fps):int((t + d - win) * fps) + len(sa)]
        if len(s) != len(sa) or len(s) == 0: continue
        c = float(np.dot(sa - sa.mean(), s - s.mean()) / (np.std(sa) * np.std(s) * len(s) + 1e-9))
        if c > best[0]: best = (c, d)
    return best[1], best[0]

res = {}
for name, j in json.load(open(a.joins, encoding='utf-8')).items():
    lo, hi = j['win']; mid = (lo + hi) / 2
    if 'anchor' in j:
        d0 = j['anchor'][1] - j['anchor'][0]
    elif wp is not None:
        d0 = wp[np.argmin(abs(wp[:, 0] - mid)), 1] - mid
    else:
        raise SystemExit(f'{name}: give an anchor or run align.py first')
    if 'offset' in j:          # forced: e.g. the offset of a neighbouring join, to keep the bar
        d, c = float(j['offset']), fix_offset(mid, float(j['offset']), lag=0.0)[1]
    else:
        d, c = fix_offset(mid, d0)
    if j.get('mode', 'beat') == 'beat':
        cand, w = ba[(ba >= lo) & (ba <= hi)], 0.10
    else:
        cand, w = np.arange(lo, hi, 0.01), 0.03
    out = sorted((max(lvl(ra, t, w), lvl(rb, t + d, w)), float(t)) for t in cand)
    best = [{'a': round(t, 3), 'b': round(t + d, 3), 'offset': round(d, 3), 'corr': round(c, 3),
             'voc_a': round(lvl(ra, t, w), 3), 'voc_b': round(lvl(rb, t + d, w), 3)} for _, t in out[:3]]
    res[name] = best[0] if best else None
    print(name, 'offset', round(d, 3), '(rough', round(d0, 3), ') corr', round(c, 3))
    for b in best: print('    A', b['a'], ' B', b['b'], ' vocal A', b['voc_a'], ' vocal B', b['voc_b'])
json.dump(res, open('cuts.json', 'w'), indent=1, default=float)
