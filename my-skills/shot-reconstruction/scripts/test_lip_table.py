"""Tests for lip_table. Run: python -B test_lip_table.py"""
import unittest
from lip_table import segments, check


def env(fps_env, spans, total):
    """Loudness curve in dB: speech at -20 inside the spans (seconds), silence at -70 elsewhere."""
    return [-20.0 if any(a <= i / fps_env < b for a, b in spans) else -70.0 for i in range(int(total * fps_env))]


def ev(**k):
    r = {"line": "L1", "speaker": "King", "audio_start_f": 95, "audio_end_f": 162, "mouth_first_f": 95, "mouth_last_f": 162, "mouth_px": 30, "note": ""}
    r.update(k); return {a: str(b) for a, b in r.items()}


class Voice(unittest.TestCase):
    def test_two_phrases_are_found_in_frames_counted_from_one(self):
        s = segments(env(100, [(1.0, 2.0), (3.0, 3.5)], 5), 100, fps=24)
        self.assertEqual([(a, b) for a, b, *_ in s], [(25, 48), (73, 84)])      # 1.0 s = frame 25, last voiced frame of 2.0 s = frame 48

    def test_a_short_breath_between_words_does_not_split_the_phrase(self):
        s = segments(env(100, [(1.0, 1.5), (1.6, 2.0)], 4), 100, fps=24, gap=.25)
        self.assertEqual(len(s), 1)

    def test_start_offset_moves_every_frame(self):
        s = segments(env(100, [(1.0, 2.0)], 3), 100, fps=24, at_f=49)           # the file starts at frame 49 of the shot
        self.assertEqual(s[0][:2], (73, 96))


class Check(unittest.TestCase):
    def test_in_tolerance(self):
        r = check([ev(mouth_first_f=97, mouth_last_f=160)])
        self.assertEqual(r[0]["verdict"], "IN"); self.assertEqual(r[0]["start_off_f"], 2)

    def test_three_frames_early_is_out_and_signed(self):
        r = check([ev(mouth_first_f=92)])
        self.assertEqual((r[0]["verdict"], r[0]["start_off_f"], r[0]["start_off_ms"]), ("OUT", -3, -125))

    def test_small_or_unread_mouth_is_unverified_not_pass(self):
        self.assertEqual(check([ev(mouth_px=10)])[0]["verdict"], "UNVERIFIED")
        self.assertEqual(check([ev(mouth_first_f="", mouth_last_f="")])[0]["verdict"], "UNVERIFIED")

    def test_mouth_that_never_moves_is_out(self):
        self.assertEqual(check([ev(mouth_first_f="none", mouth_last_f="none")])[0]["verdict"], "OUT")

    def test_growing_drift_is_named(self):
        r = check([ev(line="L1", audio_start_f=95, mouth_first_f=95), ev(line="L2", audio_start_f=120, audio_end_f=140, mouth_first_f=117, mouth_last_f=137),
                   ev(line="L3", audio_start_f=150, audio_end_f=170, mouth_first_f=145, mouth_last_f=165)])
        self.assertIn("drift", r[2]["note"])

    def test_off_lip_line_is_not_measured(self):
        r = check([ev(lip="L0", mouth_first_f="", mouth_last_f="")])
        self.assertEqual(r[0]["verdict"], "N/A")


if __name__ == "__main__": unittest.main()
