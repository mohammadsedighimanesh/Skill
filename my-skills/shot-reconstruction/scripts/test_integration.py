"""Negative controls. Local fixtures, no service calls."""
import copy,json,sqlite3,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import lock_cast as lc, motion_map, package_gate as pg, take_qc as qc
from test_package_gate import DAY,make,motion,v
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"cinatech-07-video/scripts"))
import take_ticket as tt

class Checks(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.p=Path(t.name)
    def test_time(self):
        self.assertEqual(pg.times("0-3.7s at 4.4s"),[0,3.7,4.4])
        self.assertFalse(pg.check_time("00:15",{},[]))
        self.assertFalse(pg.check_time("not timed",{},[]))
        beats=[dict(start_s=0,what="turn"),dict(start_s=1,what="walk")]
        self.assertTrue(pg.check_time("turn then walk",dict(beat_order=["turn","walk"]),beats))
        self.assertFalse(pg.check_time("walk then turn",dict(beat_order=["turn","walk"]),beats))
    def test_unreadable(self):
        with patch("package_gate.has_sound",return_value=None):
            self.assertEqual(v(pg.gate(make(self.p),DAY),"files and hashes"),"UNVERIFIED")
    def test_roles(self):
        for role in ("unknown","end_image"):
            def change(pk):
                pk.update(model="happy_wan",mode="generate")
                pk["files"][1]["role"]=role
            self.assertEqual(v(pg.gate(make(self.p,edit=change),DAY),"model limits"),"FAIL")
    def test_order(self):
        pk=json.loads((make(self.p)/"package.json").read_text())
        pk["files"][2]["role"]="image"
        a=pg.variables(pk,self.p)
        pk["files"].reverse()
        self.assertNotEqual(a,pg.variables(pk,self.p))
    def test_camera(self):
        self.assertIsNone(qc.camera_metrics((0,0,1),(.002,0,1))[0])
        self.assertEqual(qc.camera_metrics((.1,0,1),(-.1,0,1))[1],"reverse")
        self.assertEqual(qc.background(None,dict(moving_camera=True))[0]["verdict"],"UNVERIFIED")
    def test_feet(self):
        for dx,expected in [(4,"FAIL"),(0,"PASS")]:
            self.assertEqual(qc.foot_stance([(0,0),(8+dx,1)],[(1,1),(9,2)],.9,2)[0],expected)
        self.assertEqual(qc.foot_stance([],[],0,2)[0],"UNVERIFIED")
    def test_guide(self):
        d=motion()
        d["contacts"]=[dict(id="King",frame=1,kind="toe",foot=[[0,0],[.08,0]],ground=[[0,0],[0,0]],confidence=1,tol_m=.03),
                       dict(id="Walker",frame=1,kind="hand",gap_m=.01,min_m=.05,readable=True,confidence=1)]
        self.assertEqual({m.split("|")[0] for lvl,k,m in motion_map.review(d) if lvl=="FAIL"},{"hand","slide"})
    def test_cast(self):
        pk=dict(files=[dict(role="image",sha256="x",approved=True,subjects=[dict(id="King",neutral=True)])],
                cast=[dict(id="King",span=[1,120],start=["A","load"],end=["A","none"],ref="x"),
                      dict(id="Walker",span=[1,24],start=["A","none"],end=["A","none"],near=False,description="walker")],shot="T",sequence="S")
        # A distant walker's description alone cannot replace the identity file.
        data=[dict(scene="S",shot="T",moment=m,entity=c["id"],in_picture="yes",state="A",holding=c[m][1],event="drop") for c in pk["cast"] for m in ("start","end")]
        def check():
            with patch("lock_cast.records",side_effect=[data,[dict(asset_id=k) for k in ("King","Walker")]]):
                lc.cast_check(pk,self.p,motion(),"walker")
        with self.assertRaisesRegex(ValueError, "independent"):
            check()
        pk["cast"][1]["ref"]="y"
        pk["files"].append(dict(role="image",sha256="y",approved=True,subjects=[dict(id="Walker",neutral=True)]))
        check()
        pk["files"][0]["subjects"].append(dict(id="Walker",neutral=True))
        with self.assertRaisesRegex(ValueError, "single-subject"):
            check()
        pk["files"][0]["subjects"].pop()
        pk["files"][0]["guide_frame"]=1
        with self.assertRaisesRegex(ValueError, "separate"):
            check()
        pk["files"][0]["guide_frame"]=None
        data[1]["event"]=""
        with self.assertRaises(ValueError):check()
        data[1]["event"]="drop"
        pk["files"][0]["subjects"][0].update(neutral=False,state=["A","load"])
        with self.assertRaises(ValueError):check()
        pk["cast"].pop()
        with self.assertRaises(ValueError):check()
    def test_separate_images(self):
        d = motion()
        shots = [dict(from_f=1, board_frames=[1, 13, 24]), dict(from_f=25, board_frames=[25, 120])]
        images = [dict(role="image", sha256=str(i), media_id=f"id{i}", tag=f"@Image{i}",
                       frame=n, guide_frame=n) for i, n in enumerate([None, None, 1, 13, 24, 25, 120], 1)]
        pk = dict(shots=shots, files=images)
        lc.separate_inputs(pk, d)
        auto = dict(d, cuts=[], camera=[[0, 0, 0, 0]] * 24 + [[2, 0, 0, 0]] * 96)
        lc.separate_inputs(pk, auto)
        for change in (
            lambda p: p["files"][0].update(subjects=[dict(id="King"), dict(id="Walker")]),
            lambda p: p["files"].pop(3),
            lambda p: p["files"][3].update(sha256="1"),
            lambda p: p["files"][3].update(media_id="id1"),
            lambda p: p["files"][3].update(tag="@Image6"),
            lambda p: p["files"][3].update(frame=1),
            lambda p: p["files"][3].update(guide_frame=None),
            lambda p: p["shots"][0].pop("board_frames"),
            lambda p: p["shots"][0].update(board_frames=[1, 24, 13]),
            lambda p: p["shots"][0].update(board_frames=[1, 24]),
            lambda p: p["shots"][1].update(board_frames=[24, 25, 120]),
        ):
            trial = copy.deepcopy(pk)
            change(trial)
            with self.subTest(trial=trial), self.assertRaises(ValueError):
                lc.separate_inputs(trial, d)
        images[-2]["also_frames"] = [120]
        images.pop()
        lc.separate_inputs(pk, d)

    def test_single_shot_anchors(self):
        pk = dict(shots=[dict(from_f=101)], files=[
            dict(role="image", sha256=str(i), tag=f"@image{i}", guide_frame=i, frame=n)
            for i, n in enumerate([101, 102], 1)])
        lc.separate_inputs(pk, dict(start=101, end=102))
        pk["files"].pop()
        with self.assertRaisesRegex(ValueError, "missing"):
            lc.separate_inputs(pk, dict(start=101, end=102))

    def test_ticket(self):
        db=sqlite3.connect(":memory:");self.addCleanup(db.close)
        def op(action,key="one",h="hash",receipt=None):
            return tt.record(db,action,key,h,{"shot":"T"},4,100,receipt)
        self.assertEqual(op("issue"),"READY")
        with self.assertRaises(ValueError):op("consume",h="changed")
        self.assertEqual(op("consume"),"UNKNOWN")
        with self.assertRaises(ValueError):op("issue","two")
        op("settle",receipt=dict(status="NO_CHARGE",actual=0,evidence="test only"))
        with self.assertRaises(ValueError):op("consume")
        with self.assertRaises(ValueError):op("issue")
    def test_approval(self):
        f=self.p/"package.json";make(self.p)
        pk=json.loads(f.read_text());pk.update(schema=2,episode=".",cast=[1],aspect_ratio="16:9",generate_audio=True)
        for i,m in enumerate(pk["files"]):m.update(media_id=str(i),approved=True)
        f.write_text(json.dumps(pk))
        media=[[m["role"],m["tag"],m["sha256"],m["media_id"]] for m in pk["files"][1:]]
        spec={k:pk[k] for k in ("shot","model","mode","frames","fps","resolution","aspect_ratio","generate_audio")}
        spec.update(episode=str(self.p.resolve()),manifest=pg.sha(f),scope="TEST ONLY",media=media)
        grant=dict(approved=True,owner_evidence="synthetic",id="1",expires=200,cap=10,binding=tt.binding(spec),scope="TEST ONLY")
        quote=dict(binding=grant["binding"],credits=10,checked=90)
        req=dict(media=copy.deepcopy(media),spec=spec,prompt_sha256=pk["files"][0]["sha256"],credits=10)
        def validate():
            for name,obj in [("approval",grant),("quote",quote)]: (self.p/(name+".json")).write_text(json.dumps(obj))
            with patch("take_ticket.gate",return_value=[dict(verdict="PASS")]): tt.validate(self.p,self.p,req,100)
        validate()
        for obj,key,bad in [(grant,"expires",90),(quote,"credits",11),(quote,"checked",-900),(grant,"approved",False),(req,"media",media[::-1])]:
            old=obj[key];obj[key]=bad
            with self.assertRaises(ValueError): validate()
            obj[key]=old
        f.write_text(f.read_text()+" ")
        with self.assertRaises(ValueError):validate()

if __name__=="__main__":unittest.main()
