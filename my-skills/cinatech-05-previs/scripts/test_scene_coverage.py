"""Run python -B test_scene_coverage.py with Pillow."""
import json
import tempfile
import unittest
from pathlib import Path
from PIL import Image
import previs_gate as gate


class Coverage(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.pre = self.root / "05_previs"
        self.manifest = self.root / "03_assets/scene_sheets.json"
        self.sheet = self.manifest.parent / "A.png"
        for d in (self.manifest.parent, self.pre / "board", self.pre / "layout"):
            d.mkdir(parents=True)
        self.image(self.sheet)
        self.ids = ["SC01-SH001", "SC01-SH002", "SC02-SH001"]
        self.rows = {n: {"characters": ["A"]} for n in self.ids}
        self.rows[self.ids[-1]] = {"characters": [], "empty_reason": "mountain"}
        self.save()
        export = []
        for n, row in self.rows.items():
            shot = self.root / "shots" / n / "shot.json"
            shot.parent.mkdir(parents=True)
            shot.write_text("{}")
            self.image(self.board(n))
            poses = {m: {"in_frame": True} for m in ("start", "end")}
            export.append(dict(shot=n, entities={p: poses for p in row["characters"]}))
        (self.pre / "layout/room.export.json").write_text(json.dumps(dict(shots=export)))
        for f in ("shot_states.csv", "motion_plan.csv", "camera_plan.csv"):
            (self.pre / f).write_text("fixture")

    def image(self, f, color="red"):
        Image.new("RGB", (32, 18), color).save(f)

    def board(self, n):
        return self.pre / "board" / (n + "_01.png")

    def save(self):
        self.manifest.write_text(json.dumps({"sheets": {"A": "03_assets/A.png"}, "shots": self.rows}))

    def test_reuse_and_empty_scene(self):
        self.assertEqual(gate.coverage(self.root)[0], [])
        self.assertEqual(len(gate.coverage(self.root)[1]), 5)

    def test_missing_scene(self):
        del self.rows[self.ids[-1]]
        self.save()
        self.assertIn(self.ids[-1], gate.coverage(self.root, False)[0][0])

    def test_missing_sheet(self):
        self.sheet.unlink()
        self.assertEqual(len(gate.coverage(self.root, False)[0]), 2)

    def test_extra_cast_member(self):
        self.rows[self.ids[0]]["characters"].append("B")
        self.save()
        self.assertTrue(gate.coverage(self.root, False)[0])

    def test_undeclared_empty(self):
        self.rows[self.ids[-1]] = {"characters": []}
        self.save()
        self.assertTrue(gate.coverage(self.root)[0])

    def test_blender_cast_omission(self):
        self.rows[self.ids[0]] = self.rows[self.ids[-1]]
        self.save()
        self.assertTrue(gate.coverage(self.root)[0])

    def test_corrupt_and_wrong_id(self):
        f = self.board(self.ids[-1])
        f.write_bytes(b"not a picture")
        self.assertTrue(gate.coverage(self.root)[0])
        f.rename(f.with_name(self.ids[-1] + "0_01.png"))
        self.assertTrue(gate.coverage(self.root)[0])

    def test_panel_is_not_a_sheet(self):
        data = json.loads(self.manifest.read_text())
        data["sheets"]["A"] = self.board(self.ids[0]).relative_to(self.root).as_posix()
        self.manifest.write_text(json.dumps(data))
        self.assertTrue(gate.coverage(self.root)[0])

    def test_missing_shot_metadata(self):
        (self.root / "shots/SC03-SH001").mkdir()
        self.assertTrue(gate.coverage(self.root, False)[0])

    def test_approval_binds_both(self):
        digest = gate.token(self.root)
        self.image(self.sheet, "green")
        changed = gate.token(self.root)
        self.assertNotEqual(digest, changed)
        self.image(self.board(self.ids[1]), "blue")
        self.assertNotEqual(changed, gate.token(self.root))


if __name__ == "__main__":
    unittest.main()
