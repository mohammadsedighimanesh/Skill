"""Tests for take_qc. Run: python -B test_take_qc.py"""
import tempfile, unittest
from pathlib import Path
import numpy as np
from take_qc import repeated, cuts, judge, diffs


def steady(n, v=2.0):
    """Frame-to-frame difference of a clip that moves evenly."""
    return [v + .2 * ((i * 7) % 5) / 5 for i in range(n - 1)]


class Pure(unittest.TestCase):
    def test_even_motion_has_no_repeat_and_no_cut(self):
        d = steady(96)
        self.assertEqual(repeated(d), []); self.assertEqual(cuts(d), [])

    def test_one_repeated_frame_is_found_with_blender_numbering(self):
        d = steady(96); d[5] = 0.01; d[6] = 4.2          # frame 7 (counted from 1) shows the picture of frame 6 again
        self.assertEqual(repeated(d), [7])

    def test_a_still_shot_is_not_a_repeated_frame(self):
        self.assertEqual(repeated([0.02] * 95), [])       # a locked-off quiet shot: nothing moves, nothing is "repeated"

    def test_hard_cut_is_reported_as_first_frame_of_the_new_shot(self):
        d = steady(288); d[215] = 60.0                    # picture changes between frame 216 and frame 217
        self.assertEqual(cuts(d), [217])

    def test_double_step_after_a_repeat_is_not_a_cut(self):
        d = steady(96); d[11] = 0.0; d[12] = 4.4
        self.assertEqual(cuts(d), [])


PLAN = {"fps": 24, "frames": 288, "width": 1920, "height": 1080, "cuts_f": [217], "audio": True}
def meas(**k):
    m = {"fps": 24.0, "frames": 289, "width": 1920, "height": 1080, "audio": True, "cuts_f": [217], "repeated_f": []}
    m.update(k); return m
def verdict(rows, name): return next(r["verdict"] for r in rows if r["check"] == name)


class Judge(unittest.TestCase):
    def test_clean_take_passes(self):
        self.assertTrue(all(r["verdict"] == "PASS" for r in judge(meas(), PLAN)))

    def test_cut_one_frame_off_passes_and_two_fails(self):
        self.assertEqual(verdict(judge(meas(cuts_f=[218]), PLAN), "cut"), "PASS")
        self.assertEqual(verdict(judge(meas(cuts_f=[219]), PLAN), "cut"), "FAIL")

    def test_missing_and_extra_cut_fail(self):
        self.assertEqual(verdict(judge(meas(cuts_f=[]), PLAN), "cut"), "FAIL")
        self.assertEqual(verdict(judge(meas(cuts_f=[100, 217]), PLAN), "cut"), "FAIL")

    def test_repeated_frames_fail(self):
        self.assertEqual(verdict(judge(meas(repeated_f=[7, 10]), PLAN), "repeated frames"), "FAIL")

    def test_wrong_rate_size_or_short_clip_fail(self):
        self.assertEqual(verdict(judge(meas(fps=25.0), PLAN), "frame rate"), "FAIL")
        self.assertEqual(verdict(judge(meas(width=1280, height=720), PLAN), "size"), "FAIL")
        self.assertEqual(verdict(judge(meas(frames=280), PLAN), "frame count"), "FAIL")

    def test_missing_audio_fails_only_when_planned(self):
        self.assertEqual(verdict(judge(meas(audio=False), PLAN), "audio stream"), "FAIL")
        self.assertEqual(verdict(judge(meas(audio=False), dict(PLAN, audio=False)), "audio stream"), "PASS")


class File(unittest.TestCase):
    def test_real_file_with_a_repeat_and_a_cut(self):
        import cv2
        rng = np.random.default_rng(1)
        soft = lambda: cv2.normalize(cv2.GaussianBlur(rng.integers(0, 255, (180, 320, 3), np.uint8), (0, 0), 12), None, 0, 255, cv2.NORM_MINMAX)
        base, other = soft(), soft()                      # smooth pictures: a 3-pixel pan changes little, a cut changes a lot
        frames = []
        for i in range(60):
            src = base if i < 40 else other
            frames.append(np.roll(src, 3 * i, axis=1))
        frames[20] = frames[19].copy()                    # frame 21 (from 1) repeats frame 20; the cut is at frame 41
        with tempfile.TemporaryDirectory() as t:
            p = str(Path(t) / "clip.avi"); w = cv2.VideoWriter(p, cv2.VideoWriter_fourcc(*"MJPG"), 24, (320, 180))
            for f in frames: w.write(f)
            w.release()
            d, n = diffs(p)
        self.assertEqual(n, 60); self.assertEqual(repeated(d), [21]); self.assertEqual(cuts(d), [41])


if __name__ == "__main__": unittest.main()
