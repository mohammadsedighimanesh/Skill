"""Compare takes: length, loudness, exact tempo (comb search) and key.
python analyze.py A48.wav B48.wav [C48.wav ...]
Prints one block per take. Same key is required for splicing; tempo is fixed later by stretching."""
import subprocess, sys, re
import numpy as np, librosa

NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.6, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])

def loudness(f):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True, encoding='utf-8', errors='ignore').stderr
    i = re.findall(r'I:\s+(-?[\d.]+) LUFS', r); tp = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)
    return (i[-1] if i else '?'), (tp[-1] if tp else '?')

def comb_tempo(o, fps, lo_bpm, hi_bpm, t0, t1):
    best = (0, 0)
    for p in np.arange(60 / hi_bpm, 60 / lo_bpm, 0.00005):
        ts = np.arange(t0, t1, p)
        for ph in np.arange(0, p, 0.004):
            idx = ((ts + ph) * fps).astype(int); idx = idx[idx < len(o)]
            s = o[idx].mean()
            if s > best[0]: best = (s, p)
    return best[1]

for f in sys.argv[1:]:
    y, sr = librosa.load(f, sr=22050)
    dur = len(y) / sr
    hop = 64; o = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop); o = o / o.max(); fps = sr / hop
    rough, _ = librosa.beat.beat_track(onset_envelope=o, sr=sr, hop_length=hop)
    rough = float(np.atleast_1d(rough)[0])
    lo, hi = rough * 0.95, rough * 1.05
    wins = [(max(10, dur * 0.15), dur * 0.5), (dur * 0.5, dur * 0.85)]
    per = [comb_tempo(o, fps, lo, hi, a, b) for a, b in wins]
    ch = librosa.feature.chroma_cqt(y=y, sr=sr).mean(1)
    sc = sorted([(np.corrcoef(np.roll(MAJ, k), ch)[0, 1], NAMES[k] + ' major') for k in range(12)] +
                [(np.corrcoef(np.roll(MIN, k), ch)[0, 1], NAMES[k] + ' minor') for k in range(12)], reverse=True)
    I, TP = loudness(f)
    print(f'{f}\n  length {dur:.2f} s | loudness {I} LUFS, true peak {TP} dBFS'
          f'\n  tempo first half {60 / per[0]:.2f} BPM (beat {per[0]:.5f} s), second half {60 / per[1]:.2f} BPM (beat {per[1]:.5f} s)'
          f'\n  key {sc[0][1]} ({sc[0][0]:.2f}), next {sc[1][1]} ({sc[1][0]:.2f})')
