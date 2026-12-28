import unittest

from trim_window import window


class TestTrimWindow(unittest.TestCase):
    def test_extra_frame(self):
        result = window(217, 14, 204, 1777, [("action", 14, 217)])
        self.assertEqual(result["coverage"], "COVERED")
        self.assertEqual(result["events"][0]["edit"], [1, 204])
        self.assertEqual(result["events"][0]["timeline"], [1777, 1980])
        self.assertEqual((result["removed_head"], result["removed_tail"]), (13, 0))

    def test_clipped_words(self):
        for start, end in ((3, 4), (6, 8), (1, 10)):
            r = window(10, 4, 4, 1, [("speech", start, end), ("hand", 5, 5)])
            self.assertEqual(r["coverage"], "CLIPPED")
            self.assertIsNone(r["events"][0]["edit"])
            self.assertEqual(r["events"][1]["timeline"], [2, 2])

    def test_no_evidence(self):
        self.assertEqual(window(7, 1, 7, 1, [])["coverage"], "UNVERIFIED")

    def test_invalid(self):
        for args in ((7, 2, 7, 1, []), (7, 0, 5, 1, []), (7, 1, 0, 1, []),
                     (7, 1, 7, 0, []), (7, 1, 7, 1, [("prop", 6, 3)])):
            with self.assertRaises(ValueError):
                window(*args)
