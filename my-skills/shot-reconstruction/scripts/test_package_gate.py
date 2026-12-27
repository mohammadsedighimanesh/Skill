"""Tests for package_gate. Run: python -B test_package_gate.py"""
from unittest.mock import patch
import datetime, hashlib, json, shutil, subprocess, tempfile, unittest
from pathlib import Path
from package_gate import gate, times, sha

DAY = datetime.date(2026, 12, 25)
PROMPT = """SCENE two shots, hard cut at 1.0 s.
@Video1 is the grey blocking preview. @Image1 = the place. @Audio1 = the dialogue.
SHOT 1, 0.0 to 1.0 s. The walker crosses. At 0.5 s the king looks up.
SHOT 2, 1.0 to 5.0 s. The king alone.
"""


def motion(cut=25, n=120):
    king = {"fa": "شاه", "role": "person", "p": [[0, 0, 0, 0]] * n, "s": [[.8, .5, 6.0]] * (cut - 1) + [[.5, .45, 2.0]] * (n - cut + 1), "look": None}
    walk = {"fa": "رهگذر", "role": "person", "p": [[-4 + i * .04, 3, 0, 0] for i in range(n)], "s": [[.2 + i * .004, .5, 9.0] for i in range(cut - 1)] + [[1.7, .5, 5.0]] * (n - cut + 1), "look": None}
    return {"fps": 24, "start": 1, "end": n, "camera": [], "cuts": [cut], "markers": [[13, "KING_LOOKS_UP"]], "tracks": {"King": king, "Walker": walk}}


def make(t, edit=None, prompt=PROMPT, mot=None, review=True, beats=True):
    t = Path(t); t.mkdir(parents=True, exist_ok=True)
    (t / "PROMPT.txt").write_text(prompt, encoding="utf-8")
    for n in ("Image1.png", "Video1.mp4", "Audio1.wav"): (t / n).write_bytes(n.encode())
    (t / "motion.json").write_text(json.dumps(mot or motion()), encoding="utf-8")
    if beats: (t / "beats.csv").write_text("start_s,end_s,who,what,source\n0.5,0.5,,KING_LOOKS_UP,marker\n", encoding="utf-8")
    pk = {"shot": "TEST", "maker": "Claude", "fps": 24, "frames": 120, "model": "seedance_2_6_flash", "mode": "omni_reference", "resolution": "1080p",
          "lock": {"source": "short.csv", "frames": 120, "same_as_lock": True}, "motion": "motion.json", "beats": "beats.csv",
          "shots": [{"from_f": 1, "people": ["King", "Walker"]}, {"from_f": 25, "people": ["King"]}],
          "files": [{"role": "prompt", "file": "PROMPT.txt"}, {"tag": "@Image1", "role": "image", "file": "Image1.png", "owns": ["place", "light"], "guide_frame": None},
                    {"tag": "@Video1", "role": "video", "file": "Video1.mp4", "owns": ["camera", "framing", "timing", "positions", "cut"]},
                    {"tag": "@Audio1", "role": "audio", "file": "Audio1.wav", "owns": ["mood of the voices"]}],
          "lines": [{"id": "L1", "speaker": "King", "lip": "L0"}], "lip_pass": "none",
          "facts": [{"fact": f, "prompt": "x", "references": "x", "same": True} for f in ("time of day", "sky", "light direction", "people per shot", "props", "where people stand")]}
    for f in pk["files"]: f["sha256"] = sha(t / f["file"])
    if edit: edit(pk)
    (t / "package.json").write_text(json.dumps(pk), encoding="utf-8")
    if review: (t / "review.json").write_text(json.dumps({"reviewer": "Codex", "verdict": "PASS", "manifest": sha(t / "package.json")}), encoding="utf-8")
    return t


def v(rows, name): return next(r["verdict"] for r in rows if r["check"] == name)


class Gate(unittest.TestCase):
    def setUp(self): self.tmp = tempfile.TemporaryDirectory(); self.t = Path(self.tmp.name)
    def tearDown(self): self.tmp.cleanup()
    def run_gate(self, **k): return gate(make(self.t / "p", **k), today=DAY)

    @patch("package_gate.has_sound", return_value=False)
    def test_clean_package_passes_everything(self, probe):
        self.assertEqual({r["verdict"] for r in self.run_gate()}, {"PASS"})

    def test_times_are_read_from_the_text(self):
        self.assertEqual(times(PROMPT), [0.0, 0.5, 1.0, 5.0])

    def test_changed_file_fails(self):
        p = make(self.t / "p"); (p / "Image1.png").write_bytes(b"other")
        self.assertEqual(v(gate(p, today=DAY), "files and hashes"), "FAIL")

    def test_tag_without_file_and_file_without_tag_fail(self):
        self.assertEqual(v(self.run_gate(prompt=PROMPT + "@Image2 = the face.\n"), "tags"), "FAIL")
        self.assertEqual(v(self.run_gate(prompt=PROMPT.replace("@Audio1 = the dialogue.", "")), "tags"), "FAIL")
        self.assertEqual(v(self.run_gate(prompt=PROMPT.replace("@Image", "@image").replace("@Video", "@video").replace("@Audio", "@audio")), "tags"), "PASS")   # Happy Wan writes its tags in lower case

    def test_model_limits(self):
        def many(pk): pk["files"] += [{"tag": f"@Image{i}", "role": "image", "file": "Image1.png", "sha256": pk["files"][1]["sha256"]} for i in range(2, 13)]
        self.assertEqual(v(self.run_gate(edit=many), "model limits"), "FAIL")
        self.assertEqual(v(self.run_gate(edit=lambda pk: pk.update(resolution="4k")), "model limits"), "FAIL")
        self.assertEqual(v(self.run_gate(edit=lambda pk: pk.update(model="some_new_model")), "model limits"), "UNVERIFIED")
        self.assertEqual(v(self.run_gate(edit=lambda pk: pk.update(model="happy_wan", mode="generate", resolution="720p")), "model limits"), "PASS")
        self.assertEqual(v(self.run_gate(edit=lambda pk: pk.update(model="happy_wan", mode="generate", resolution="480p")), "model limits"), "FAIL")     # offered by the service, not used by us
        self.assertEqual(v(gate(make(self.t / "old"), today=datetime.date(2027, 3, 1)), "model limits"), "UNVERIFIED")      # the record is too old to trust

    def test_start_image_with_references_fails_on_happy_wan(self):
        def e(pk): pk.update(model="happy_wan", mode="generate"); pk["files"][1]["role"] = "start_image"
        self.assertEqual(v(self.run_gate(edit=e), "model limits"), "FAIL")

    def test_time_without_a_beat_in_blender_fails(self):
        self.assertEqual(v(self.run_gate(prompt=PROMPT.replace("At 0.5 s", "At 0.7 s")), "times from Blender"), "FAIL")
        self.assertEqual(v(self.run_gate(prompt=PROMPT.replace("At 0.5 s", "At 0.55 s")), "times from Blender"), "PASS")     # inside two frames

    def test_people_of_a_shot_differ_from_blender(self):
        def e(pk): pk["shots"][1]["people"] = ["King", "Walker"]
        self.assertEqual(v(self.run_gate(edit=e), "people and cuts"), "FAIL")
        self.assertEqual(v(self.run_gate(edit=lambda pk: pk["shots"][1].update(from_f=30)), "people and cuts"), "FAIL")

    def test_motion_map_fail_blocks(self):
        m = motion(); m["tracks"]["Walker"]["p"][20:] = [[a + 3, b, c, d] for a, b, c, d in m["tracks"]["Walker"]["p"][20:]]
        self.assertEqual(v(self.run_gate(mot=m), "motion map"), "FAIL")

    def test_lip_plan(self):
        two = lambda pk: pk.update(lines=[{"id": "L1", "speaker": "King", "lip": "L2"}, {"id": "L2", "speaker": "Siamak", "lip": "L2"}], lip_pass="LatentSync")
        self.assertEqual(v(self.run_gate(edit=two), "lip plan"), "FAIL")
        no_pass = lambda pk: pk.update(lines=[{"id": "L1", "speaker": "King", "lip": "L2"}], lip_pass="none")
        self.assertEqual(v(self.run_gate(edit=no_pass), "lip plan"), "FAIL")
        one = lambda pk: pk.update(lines=[{"id": "L1", "speaker": "King", "lip": "L2"}], lip_pass="LatentSync")
        self.assertEqual(v(self.run_gate(edit=one), "lip plan"), "PASS")
        fed = lambda pk: pk.update(lines=[{"id": "L1", "speaker": "King", "lip": "L2"}], lip_pass="model audio reference")
        self.assertEqual(v(self.run_gate(edit=fed), "lip plan"), "FAIL")     # a sound file given to the model is not a lip lock
        self.assertEqual(v(self.run_gate(edit=lambda pk: pk.update(lines=[{"id": "L1", "speaker": "King"}])), "lip plan"), "FAIL")

    def test_facts_table(self):
        def clash(pk): pk["facts"][0].update(prompt="low evening sun", references="blue daytime sky", same=False)
        self.assertEqual(v(self.run_gate(edit=clash), "text against pictures"), "FAIL")
        self.assertEqual(v(self.run_gate(edit=lambda pk: pk["facts"].pop()), "text against pictures"), "UNVERIFIED")

    def test_where_people_stand_is_compared_with_the_guide(self):
        gone = lambda pk: pk.update(facts=[f for f in pk["facts"] if f["fact"] != "where people stand"])
        r = self.run_gate(edit=gone); self.assertEqual(v(r, "text against pictures"), "UNVERIFIED")
        self.assertIn("where people stand", next(x["note"] for x in r if x["check"] == "text against pictures"))
        def clash(pk): pk["facts"][-1].update(prompt="travelers ahead of Siamak", guide="ahead of Siamak, mid distance", references="behind the elder at frame-left", same=False)
        r = self.run_gate(edit=clash); self.assertEqual(v(r, "text against pictures"), "FAIL")
        self.assertIn('the guide shows "ahead of Siamak, mid distance"', next(x["note"] for x in r if x["check"] == "text against pictures"))

    def test_one_job_per_reference(self):
        self.assertEqual(v(self.run_gate(), "one job per reference"), "PASS")
        note = lambda r: next(x["note"] for x in r if x["check"] == "one job per reference")
        r = self.run_gate(edit=lambda pk: pk["files"][1].update(owns=["King face", "framing"]))       # an image may not own what the guide owns
        self.assertEqual(v(r, "one job per reference"), "FAIL"); self.assertIn("framing", note(r))
        def twice(pk): pk["files"].append(dict(pk["files"][1], tag="@Image2")); pk["files"][0]["sha256"] = ""
        r = gate(make(self.t / "two", edit=twice, prompt=PROMPT + "@Image2 = the place again.\n"), today=DAY)
        self.assertEqual(v(r, "one job per reference"), "FAIL"); self.assertIn("place", note(r))
        r = self.run_gate(edit=lambda pk: pk["files"][1].pop("owns"))
        self.assertEqual(v(r, "one job per reference"), "UNVERIFIED"); self.assertIn("Image1.png", note(r))

    def test_stills_are_made_from_the_guide_that_is_sent(self):
        note = lambda r: next(x["note"] for x in r if x["check"] == "stills from this guide")
        self.assertEqual(v(self.run_gate(), "stills from this guide"), "PASS")                       # a card or an empty place: guide_frame null
        r = self.run_gate(edit=lambda pk: pk["files"][1].pop("guide_frame"))
        self.assertEqual(v(r, "stills from this guide"), "UNVERIFIED"); self.assertIn("Image1.png", note(r))
        same = lambda pk: pk["files"][1].update(guide_frame=1, guide_sha256=pk["files"][2]["sha256"])
        self.assertEqual(v(self.run_gate(edit=same), "stills from this guide"), "PASS")
        old = lambda pk: pk["files"][1].update(guide_frame=1, guide_sha256="0" * 64)                  # the guide changed after the still was made
        r = self.run_gate(edit=old); self.assertEqual(v(r, "stills from this guide"), "FAIL"); self.assertIn("another version of the guide", note(r))

    def test_words_for_the_time_of_day_must_match_the_pictures(self):
        day = lambda pk: pk["facts"][0].update(prompt="pale blue daytime sky", references="daytime, blue sky, neutral light")
        note = lambda r: next(x["note"] for x in r if x["check"] == "text against pictures")
        r = gate(make(self.t / "eve", edit=day, prompt=PROMPT + "Low evening sun, long shadows.\n"), today=DAY)
        self.assertEqual(v(r, "text against pictures"), "FAIL"); self.assertIn("evening", note(r))
        r = gate(make(self.t / "day", edit=day, prompt=PROMPT + "Pale blue daytime sky.\nNEGATIVE: no sunset, no night.\n"), today=DAY)
        self.assertEqual(v(r, "text against pictures"), "PASS")                                      # the same word as the pictures; words after NEGATIVE are not read

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "needs ffmpeg and ffprobe")
    def test_guide_with_a_sound_track_fails(self):
        def real(folder, sound):
            p = make(folder); a = ["-f", "lavfi", "-i", "sine=frequency=440:duration=1"] if sound else []
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=gray:s=64x36:r=24:d=1", *a, "-pix_fmt", "yuv420p", str(p / "Video1.mp4")], check=True)
            pk = json.loads((p / "package.json").read_text()); pk["files"][2]["sha256"] = sha(p / "Video1.mp4"); (p / "package.json").write_text(json.dumps(pk))
            (p / "review.json").write_text(json.dumps({"reviewer": "Codex", "verdict": "PASS", "manifest": sha(p / "package.json")})); return gate(p, today=DAY)
        r = real(self.t / "loud", True); self.assertEqual(v(r, "files and hashes"), "FAIL")
        self.assertIn("sound track", next(x["note"] for x in r if x["check"] == "files and hashes"))
        self.assertEqual(v(real(self.t / "quiet", False), "files and hashes"), "PASS")

    def test_lock_row(self):
        lab = lambda pk: pk.update(lock={"source": "short.csv", "frames": 151, "same_as_lock": False})
        self.assertEqual(v(self.run_gate(edit=lab), "lock"), "TEST ONLY")
        lie = lambda pk: pk.update(lock={"source": "short.csv", "frames": 151, "same_as_lock": True})
        self.assertEqual(v(self.run_gate(edit=lie), "lock"), "FAIL")
        self.assertEqual(v(self.run_gate(edit=lambda pk: pk.pop("lock")), "lock"), "UNVERIFIED")

    def test_one_variable_comparison(self):
        make(self.t / "a")
        one = lambda pk: pk.update(model="happy_wan", mode="generate", compare={"to": "../a/package.json", "one_variable": "model"})
        self.assertEqual(v(gate(make(self.t / "b", edit=one), today=DAY), "one variable"), "PASS")
        two = lambda pk: pk.update(model="happy_wan", mode="generate", resolution="720p", compare={"to": "../a/package.json", "one_variable": "model"})
        self.assertEqual(v(gate(make(self.t / "c", edit=two), today=DAY), "one variable"), "FAIL")

    def test_second_reviewer(self):
        self.assertEqual(v(self.run_gate(review=False), "second reviewer"), "UNVERIFIED")
        p = make(self.t / "same"); (p / "review.json").write_text(json.dumps({"reviewer": "Claude", "verdict": "PASS", "manifest": sha(p / "package.json")}))
        self.assertEqual(v(gate(p, today=DAY), "second reviewer"), "FAIL")
        p = make(self.t / "late"); pk = json.loads((p / "package.json").read_text()); pk["resolution"] = "720p"; (p / "package.json").write_text(json.dumps(pk))
        self.assertEqual(v(gate(p, today=DAY), "second reviewer"), "FAIL")              # the package changed after the review


if __name__ == "__main__": unittest.main()
