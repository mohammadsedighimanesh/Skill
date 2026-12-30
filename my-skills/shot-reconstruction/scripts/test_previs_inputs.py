import importlib.util
import tempfile
import unittest
from pathlib import Path

def module(path):
    spec = importlib.util.spec_from_file_location("subject", Path(__file__).resolve().parents[2]/path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

class TestInputs(unittest.TestCase):
    def test_images(self):
        from PIL import Image
        import hashlib
        classify = module("cinatech-06-image/scripts/reuse_review.py").classify
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/"x.png"
            row = {"file":"x.png"}
            self.assertEqual(classify(d,row),"MISSING")
            self.assertEqual(classify(d,{"file":"../x.png"}),"INVALID_PATH")
            path.write_bytes(b"bad")
            self.assertEqual(classify(d,row),"UNREADABLE")
            Image.new("RGB",(10,10)).save(path)
            self.assertEqual(classify(d,row),"NO_DIGEST")
            row["sha256"]="wrong"
            self.assertEqual(classify(d,row),"HASH_REVIEW")
            row["sha256"]=hashlib.sha256(path.read_bytes()).hexdigest()
            self.assertEqual(classify(d,row),"REUSE_CANDIDATE")
            row["size"]="10x9"
            self.assertEqual(classify(d,row),"SIZE_REVIEW")

    def test_flow(self):
        import cv2 as cv
        import numpy as np
        measure = module("cinatech-05-previs/scripts/camera_pace.py").measure
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"move.avi"
            writer=cv.VideoWriter(str(path),cv.VideoWriter_fourcc(*"MJPG"),24,(960,540))
            self.assertTrue(writer.isOpened())
            img=np.random.default_rng(11).integers(0,256,(540,960,3),np.uint8)
            for shift in (0,2,4,6):
                writer.write(np.roll(img,shift,axis=1))
            writer.release()
            rows=measure(path)
            self.assertEqual(len(rows),3)
            for row in rows:
                self.assertAlmostEqual(row[3],2,delta=.3)

    def test_pace_normalization(self):
        pace = module("cinatech-05-previs/scripts/camera_pace.py").pace
        r = [(2,0,20,2),(3,0,20,3)]
        self.assertEqual(pace(r,960,48)["peak"],12)
        self.assertEqual(pace(r,1920,24)["peak_frame"],3)
        with self.assertRaises(ValueError):
            pace([(2,0,0,None)],1920,24)
