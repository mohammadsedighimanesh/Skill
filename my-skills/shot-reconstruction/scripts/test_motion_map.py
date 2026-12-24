"""Tests for motion_map.review(). Run: python -B test_motion_map.py"""
import math, unittest
from motion_map import review

FPS = 24
def line(n, v=1.0, y=0.0, turn_at=None, turn_deg=0, over=1):
    """Walk along x at v m/s; from frame turn_at rotate the heading by turn_deg, spread over `over` frames."""
    x, h, out = 0.0, 0.0, []
    for f in range(n):
        if turn_at is not None and turn_at <= f < turn_at + over: h += turn_deg / over
        out.append([x, y, 0.0, h]); x += v / FPS * math.cos(math.radians(h)); y += v / FPS * math.sin(math.radians(h))
    return out
def data(**tr):
    n = len(next(iter(tr.values()))["p"])
    return {"fps": FPS, "start": 1, "end": n, "tracks": tr, "camera": []}
def t(p, role="person", look=None): return {"role": role, "p": p, "look": look}
def has(res, level, word): return any(l == level and word in m for l, _, m in res)

class T(unittest.TestCase):
    def test_straight_walk_is_clean(self):
        self.assertEqual([r for r in review(data(A=t(line(96)))) if r[0] == "FAIL"], [])
    def test_sudden_turn_fails(self):
        self.assertTrue(has(review(data(A=t(line(96, turn_at=48, turn_deg=60)))), "FAIL", "turn"))
    def test_long_arc_passes(self):
        self.assertFalse(has(review(data(A=t(line(144, turn_at=30, turn_deg=60, over=72)))), "FAIL", "turn"))
    def test_jump_fails(self):
        p = line(96); p[50:] = [[a + 2, b, c, d] for a, b, c, d in p[50:]]
        self.assertTrue(has(review(data(A=t(p))), "FAIL", "jump"))
    def test_bodies_too_close_fail(self):
        self.assertTrue(has(review(data(A=t(line(96)), B=t(line(96, y=.1)))), "FAIL", "close"))
    def test_everyone_stops_together_warns(self):
        s = [[0, 0, 0, 0]] * 96; q = [[3, 0, 0, 0]] * 96
        self.assertTrue(has(review(data(A=t(s), B=t(q))), "WARN", "still"))
    def test_fixed_gaze_warns_and_moving_gaze_does_not(self):
        s = [[0, 0, 0, 0]] * 120
        self.assertTrue(has(review(data(A=t(s, look=[[0, 0]] * 120))), "WARN", "gaze"))
        self.assertFalse(has(review(data(A=t(s, look=[[f * .4, 0] for f in range(120)]))), "WARN", "gaze"))
    def test_head_flip_fails_and_quick_turn_does_not(self):
        s = [[0, 0, 0, 0]] * 96
        self.assertTrue(has(review(data(A=t(s, look=[[180 if f == 50 else 0, 0] for f in range(96)]))), "FAIL", "head"))
        self.assertFalse(has(review(data(A=t(s, look=[[min(90, f * 7), 0] for f in range(96)]))), "FAIL", "head"))
    def test_prop_fast_swing_warns(self):
        p = [[0, 0, 1, 0]] * 40 + [[.12 * i, 0, 1, 0] for i in range(8)] + [[.84, 0, 1, 0]] * 40
        self.assertTrue(has(review(data(A=t([[0, 2, 0, 0]] * 88), S=t(p, "prop"))), "WARN", "fast"))

    def test_heavy_prop_swung_fast_round_its_carrier_fails_and_slow_passes(self):
        man = [[0, 0, 0, 0]] * 96
        fast = [[-.3, 0, 1.3, 0]] * 30 + [[-.3 + .6 * i / 6, 0, 1.3, 0] for i in range(6)] + [[.3, 0, 1.3, 0]] * 60        # 0.6 m in a quarter of a second: 2.4 m/s
        slow = [[-.3, 0, 1.3, 0]] * 20 + [[-.3 + .6 * i / 12, 0, 1.3, 0] for i in range(12)] + [[.3, 0, 1.3, 0]] * 64      # the same in half a second: 1.2 m/s
        heavy = lambda p: dict(t(p, "prop"), heavy=True, carrier="A")
        self.assertTrue(has(review(data(A=t(man), S=heavy(fast))), "FAIL", "heavy"))
        self.assertFalse(has(review(data(A=t(man), S=heavy(slow))), "FAIL", "heavy"))

    def test_someone_behind_the_next_shots_subject_at_the_cut_fails(self):
        n, cut = 60, 41                                    # frames 1..60, the new shot starts at frame 41
        king = dict(t([[0, 0, 0, 0]] * n), s=[[.80, .50, 6.0]] * 40 + [[.50, .45, 2.0]] * 20)
        behind = dict(t([[1, 3, 0, 0]] * n), s=[[.83, .47, 9.5]] * 40 + [[1.6, .40, 5.0]] * 20)
        apart = dict(t([[4, 3, 0, 0]] * n), s=[[.35, .47, 9.5]] * 40 + [[1.9, .40, 5.0]] * 20)
        d = data(King=king, B=behind); d["cuts"] = [cut]
        self.assertTrue(has(review(d), "FAIL", "cut"))
        d = data(King=king, B=apart); d["cuts"] = [cut]
        self.assertFalse(has(review(d), "FAIL", "cut"))
        stays = dict(t([[1, 3, 0, 0]] * n), s=[[.83, .47, 9.5]] * 40 + [[.60, .60, 5.0]] * 20)      # still in the picture after the cut
        d = data(King=king, B=stays); d["cuts"] = [cut]
        self.assertTrue(has(review(d), "WARN", "behind")); self.assertFalse(has(review(d), "FAIL", "cut"))

    def test_someone_passing_behind_a_speaker_during_his_line_warns(self):
        n = 60
        king = dict(t([[0, 0, 0, 0]] * n), s=[[.80, .50, 6.0]] * n, speech=[[21, 40]])               # he speaks from frame 21 to 40
        passer = dict(t(line(n, y=3)), s=[[.40 + i * .02, .47, 9.5] for i in range(n)])               # crosses his head at about frame 21
        early = dict(t(line(n, y=3)), s=[[.70 + i * .02, .47, 9.5] for i in range(n)])                # is past him before he speaks
        front = dict(t(line(n, y=-3)), s=[[.40 + i * .02, .47, 3.0] for i in range(n)])               # nearer to the camera than the speaker
        self.assertTrue(has(review(data(King=king, P=passer)), "WARN", "talk"))
        self.assertFalse(has(review(data(King=king, P=early)), "WARN", "talk"))
        self.assertFalse(has(review(data(King=king, P=front)), "WARN", "talk"))

    def test_people_in_each_shot_are_listed(self):
        from motion_map import people_per_shot
        king = dict(t([[0, 0, 0, 0]] * 60), s=[[.80, .50, 6.0]] * 40 + [[.50, .45, 2.0]] * 20)
        walker = dict(t([[1, 3, 0, 0]] * 60), s=[[.30, .47, 9.5]] * 40 + [[1.6, .40, 5.0]] * 20)      # outside the frame after the cut
        d = data(King=king, W=walker); d["cuts"] = [41]
        self.assertEqual(people_per_shot(d), {1: ["King", "W"], 41: ["King"]})

    def test_person_switched_off_inside_the_picture_fails(self):
        from motion_map import people_per_shot
        king = dict(t([[0, 0, 0, 0]] * 60), s=[[.80, .50, 6.0]] * 40 + [[.50, .45, 2.0]] * 20, v=[1] * 60)
        ghost = dict(t([[1, 3, 0, 0]] * 60), s=[[.30, .47, 9.5]] * 40 + [[.60, .60, 5.0]] * 20, v=[1] * 40 + [0] * 20)   # behind the king in the new shot, render switched off
        d = data(King=king, G=ghost); d["cuts"] = [41]
        self.assertTrue(has(review(d), "FAIL", "hidden"))
        self.assertEqual(people_per_shot(d), {1: ["King", "G"], 41: ["King"]})


if __name__ == "__main__": unittest.main()
