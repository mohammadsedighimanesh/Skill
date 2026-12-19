"""Assemble the chosen pieces of several takes into one song.

python splice.py plan.json OUT.wav

plan.json:
{"takes": {"A": "A48.wav", "B": "Bs48.wav"},      # same sample rate, B already stretched to A's tempo
 "gain_db": {"B": -0.2},                           # optional loudness match per take
 "xfade": 0.04,                                    # crossfade seconds at every join (equal power)
 "segments": [["B", 0.0, 71.95], ["A", 75.88, 133.10], ...]}
Consecutive segments meet at their cut points: segment i ends at its 'end', segment i+1
starts at its 'start'; both are matching beats in their own takes. Writes 24-bit WAV and a
joins.json with the output time of every join (for the listening check). Never overwrites.
"""
import json, os, sys
import numpy as np, soundfile as sf

def main(plan_path, out):
    if os.path.exists(out):
        sys.exit(f'exists, choose a new version name: {out}')
    p = json.load(open(plan_path, encoding='utf-8'))
    takes, sr = {}, None
    for k, f in p['takes'].items():
        y, r = sf.read(f, dtype='float32', always_2d=True)
        if sr and r != sr: sys.exit('sample rates differ')
        sr = r; takes[k] = y * (10 ** (p.get('gain_db', {}).get(k, 0) / 20))
    xf = int(p.get('xfade', 0.04) * sr); h = xf // 2
    fade = np.sin(np.linspace(0, np.pi / 2, xf, dtype=np.float32))[:, None]
    out_y = np.zeros((0, 2), np.float32); joins = []
    segs = p['segments']
    for i, (k, a, b) in enumerate(segs):
        y = takes[k]
        s = int(round(a * sr)) - (h if i > 0 else 0)
        e = int(round(b * sr)) + (h if i < len(segs) - 1 else 0)
        seg = y[max(s, 0):min(e, len(y))].copy()
        if i > 0:
            seg[:xf] *= fade
            out_y[-xf:] *= fade[::-1]
            joins.append({'join': i, 'from': segs[i - 1][0], 'to': k,
                          'out_time': round((len(out_y) - h) / sr, 3)})
            out_y = np.concatenate([out_y[:-xf], out_y[-xf:] + seg[:xf], seg[xf:]])
        else:
            out_y = seg
    peak = float(np.abs(out_y).max())
    if peak > 0.999: out_y *= 0.999 / peak
    sf.write(out, out_y, sr, subtype='PCM_24')
    json.dump(joins, open(os.path.splitext(out)[0] + '_joins.json', 'w'), indent=1)
    print('wrote', out, round(len(out_y) / sr, 2), 's, joins', [j['out_time'] for j in joins])

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
