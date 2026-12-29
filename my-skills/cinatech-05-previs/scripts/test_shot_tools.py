"""Run with python -B test_shot_tools.py. No production files are read."""
import csv
import json
from pathlib import Path
import tempfile
import unittest

import previs_gate as gate


class ShotTools(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.d = self.root / "05_previs"
        (self.d / "layout").mkdir(parents=True)
        self.n = "SC01-SH001"
        shot = self.root / "shots" / self.n / "shot.json"
        shot.parent.mkdir(parents=True)
        shot.write_text("{}")
        from PIL import Image
        (self.d / "board").mkdir()
        Image.new("RGB", (32, 18)).save(self.d / "board" / (self.n + "_01.png"))
        (self.root / "03_assets").mkdir()
        (self.root / "03_assets/scene_sheets.json").write_text(json.dumps(
            {"sheets": {}, "shots": {self.n: {"characters": [], "empty_reason": "empty room"}}}))
        self.mode = self.d / "blender_mode.json"
        self.mode.write_text('{"mode":"full3d"}')
        for name in ("shot_states.csv", "motion_plan.csv", "camera_plan.csv", "guide.mp4", "asset.png"):
            (self.d / name).write_text("fixture")
        b = self.d / "room.blend"
        b.write_bytes(b"fixture only")
        data = dict(blend="05_previs/room.blend", blend_sha256=gate.sha(b), location="room",
                    unit_system="METRIC", scale_length=1, marks=["A"], fps=[24, 1],
                    resolution=[800, 450], shots=[dict(shot=self.n, entities={})])
        (self.d / "layout/room.export.json").write_text(json.dumps(data))
        self.path = self.d / "shot_tools.csv"
        self.rows = [[self.n, t, "na", "", "Static shot with no character"] for t in gate.TOOLS]
        self.rows[0][2:] = ["reused", "05_previs/asset.png", "Existing prop silhouette"]
        self.rows[4][2:] = ["used", "05_previs/room.blend", "Camera and lighting"]
        self.rows[5][2:] = ["planned", "05_previs/guide.mp4", "Depth control after lock"]

    def save(self):
        with self.path.open("w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows([gate.TOOL_FIELDS, *self.rows])

    def test_modes(self):
        self.assertTrue(gate.c_scenes(self.root))
        self.mode.write_text('{"mode":"layout"}')
        self.assertFalse(gate.c_scenes(self.root))

    def test_plan(self):
        self.assertFalse(gate.tool_plan(self.root))
        self.assertEqual(len(gate.c_scenes(self.root)), 6)
        self.save()
        self.assertTrue(gate.tool_plan(self.root))
        self.assertFalse(gate.c_scenes(self.root))

    def test_changes(self):
        self.save()
        self.assertFalse(gate.c_scenes(self.root))
        token = gate.token(self.root)
        f = self.d / "asset.png"
        f.write_bytes(b"changed")
        self.assertNotEqual(token, gate.token(self.root))
        f.unlink()
        self.assertTrue(gate.c_scenes(self.root))

    def test_invalid(self):
        for i, col, value in [(1, 4, ""), (4, 2, "na"), (4, 3, "05_previs/asset.png"),
                              (5, 2, "used"), (0, 3, "../outside"), (1, 1, "SAM2")]:
            with self.subTest(value=value):
                old = self.rows[i][col]
                self.rows[i][col] = value
                self.save()
                self.assertTrue(gate.c_scenes(self.root))
                self.rows[i][col] = old
        self.rows.pop()
        self.save()
        self.assertTrue(gate.c_scenes(self.root))


if __name__ == "__main__":
    unittest.main()
