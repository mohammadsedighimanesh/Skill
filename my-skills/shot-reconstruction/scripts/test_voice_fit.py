import tempfile, unittest
from pathlib import Path
import numpy as np
import voice_fit as vf

SR = vf.SR


def tone(sec, hz=140):
    t = np.arange(int(sec * SR)) / SR
    return .3 * np.sign(np.sin(2 * np.pi * hz * t)) * .5 + .2 * np.sin(2 * np.pi * hz * t)


class Fit(unittest.TestCase):
    def test_landmarks_land_where_the_map_says(self):
        x = np.zeros(SR * 3); x[int(.5 * SR):int(1.0 * SR)] = tone(.5); x[int(1.5 * SR):int(2.0 * SR)] = tone(.5, 180)
        y = vf.fit(x, [{"name": "a", "map": [[.4, 1.0], [1.0, 1.4], [1.5, 1.6], [2.1, 2.1]]}], SR * 3)
        on = np.abs(y) > .1; self.assertAlmostEqual(np.argmax(on) / SR, 1.0 + .1 * .4 / .6, delta=.02)
        gap = np.abs(y[int(1.45 * SR):int(1.55 * SR)]).max(); self.assertLess(gap, .05)

    def test_pitch_is_kept(self):
        x = np.pad(tone(1.0), (SR // 2, SR)); y = vf.fit(x, [{"name": "a", "map": [[.6, .2], [1.4, .8]]}], SR)
        s = y[int(.3 * SR):int(.7 * SR)]; f = np.argmax(np.abs(np.fft.rfft(s * np.hanning(len(s)), SR * 2))) / 2
        self.assertAlmostEqual(f, 140, delta=3)

    def test_rates_are_reported_and_fast_places_flagged(self):
        r = vf.rates([{"name": "a", "map": [[0, 0], [1, 1], [2, 1.5]]}])
        self.assertEqual([round(v["rate"], 2) for v in r], [1.0, 2.0]); self.assertEqual([v["flag"] for v in r], ["", "FAST"])

    def test_a_map_that_runs_back_is_refused(self):
        for m in ([[0, 0], [1, 1], [.9, 1.2]], [[0, 0], [1, 1], [1.2, .9]], [[0, 0]]):
            with self.assertRaises(ValueError): vf.rates([{"name": "a", "map": m}])

    def test_lines_that_overlap_are_refused(self):
        with self.assertRaises(ValueError): vf.rates([{"name": "a", "map": [[0, 0], [1, 1]]}, {"name": "b", "map": [[1, .9], [2, 2]]}])

    def test_model_voice_is_gone_and_the_rest_is_untouched(self):
        rng = np.random.default_rng(1); m = rng.standard_normal((SR * 4, 2)) * .003; v = np.zeros_like(m); v[int(1.5 * SR):int(2.2 * SR)] = tone(.7)[:, None]
        bed = vf.air(m + v, [[1.45, 2.25]]); a, b = int(1.55 * SR), int(2.15 * SR)
        self.assertLess(abs(np.corrcoef(bed[a:b, 0], v[a:b, 0])[0, 1]), .05); self.assertLess(np.sqrt((bed[a:b] ** 2).mean()), .009)
        np.testing.assert_array_equal(bed[:int(1.3 * SR)], m[:int(1.3 * SR)])


if __name__ == "__main__":
    unittest.main()
