"""Align master take with a take already stretched to the master tempo.
python align.py A48.wav Bs48.wav
Writes in the current folder: wp.npy (DTW path, seconds: [:,0]=master, [:,1]=other),
a_beats.npy, b_beats.npy (beat times of each file). Prints the mapping every 20 s."""
import sys, numpy as np, librosa

SR, HOP = 22050, 1024
fa_, fb_ = sys.argv[1], sys.argv[2]
ya, _ = librosa.load(fa_, sr=SR); yb, _ = librosa.load(fb_, sr=SR)

def feats(y):
    c = librosa.feature.chroma_cqt(y=y, sr=SR, hop_length=HOP)
    m = librosa.feature.mfcc(y=y, sr=SR, hop_length=HOP, n_mfcc=13)[1:]
    m = (m - m.mean(1, keepdims=True)) / (m.std(1, keepdims=True) + 1e-9)
    n = min(c.shape[1], m.shape[1])
    return np.vstack([c[:, :n] * 2, m[:, :n] * 0.3])

D, wp = librosa.sequence.dtw(X=feats(ya), Y=feats(yb), metric='cosine')
wp = wp[::-1] * HOP / SR
np.save('wp.npy', wp)
for name, y in (('a', ya), ('b', yb)):
    o = librosa.onset.onset_strength(y=y, sr=SR, hop_length=256)
    _, b = librosa.beat.beat_track(onset_envelope=o, sr=SR, hop_length=256, tightness=400)
    np.save(f'{name}_beats.npy', librosa.frames_to_time(b, sr=SR, hop_length=256))
for t in np.arange(0, wp[:, 0].max(), 20):
    i = np.argmin(abs(wp[:, 0] - t)); print(f'master {t:6.1f} s  ->  other {wp[i, 1]:6.2f} s')
