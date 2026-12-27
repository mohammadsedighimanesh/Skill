"""Motion map: every person, prop and the camera of a shot, seen from above, before anything is paid for.

1) read the scene (nothing is changed in the .blend):
   blender -b FILE.blend --python-exit-code 1 -P motion_map.py -- OUT_DIR START END [tracks.json]
2) check and draw (plain Python):
   python -B motion_map.py OUT_DIR

tracks.json: [{"id":"Siamak","fa":"سیامک","object":"A_Siamak","role":"person","look":"Siamak head"}, ...]
  role: person | prop. "look" (optional): the object whose turning shows the gaze; "axis": X (default), -Y, Y, Z, -Z, -X.
  A heavy load: "heavy": true and "carrier": "Siamak" on the prop; it may not move faster than HEAVY against its carrier.
  "speech" (optional): [[from_frame, to_frame], ...] of this person's spoken phrases. Anybody or anything that passes right behind the speaker's
  head during a phrase is a warning: either change the route or write why it is wanted.
  "shown" (optional): the object that is rendered for this person. A person who is inside the picture but switched off in the render fails:
  people are moved out of the picture, never switched off.
Give START and END of the whole clip, every shot and every cut in it, not of the first shot alone.
For every frame it also stores where each head is in the picture (0..1 across, 0..1 up, metres from the camera) and the lens.
At every cut it fails when somebody stands right behind a person who stays in the picture and is gone in the new shot;
if that somebody is still in the picture after the cut it warns, because the text and the picture of the new shot must show them too.
Timeline markers without a camera are stored as named beats; package_gate.py takes the times of the text from them.
It prints who is in the picture in each shot; the text for the model must name exactly those people.
Without tracks.json every object with the custom property ct_entity is read (ct_role=prop for props).
Writes motion.json, then motion_times.csv and motion_map.html. Exit 0: no FAIL, 1: FAIL, 2: bad input.
Limits are for ordinary walking; for running, riding or fighting add "free": true to the track and explain it to the owner.
It measures numbers only. Whether the action is right and looks natural is judged by a person.
"""
import csv, html, json, math, sys
from pathlib import Path

JUMP, WALK, NEAR, TURN, PROP, HEAD = .25, 2.2, .35, 40, 2.5, 15   # m per frame, m/s, m, degrees in one second, m/s, head degrees in one frame
HEAVY, GAP = 2.0, .08                                             # m/s of a heavy load against its carrier (1.7 was accepted by the owner in B018), share of the picture width between two heads at a cut
FA = {"jump": "پرش: {0} متر در یک فریم، فریم {1}", "turn": "پیچ ناگهانی: {0} درجه در یک ثانیه، فریم {1}",
      "speed": "سرعت زیاد: {0} متر بر ثانیه، فریم {1}", "close": "بدن‌ها در هم: فاصلهٔ {0} متر، فریم {1}",
      "still": "همهٔ آدم‌ها با هم {0} ثانیه بی‌حرکت‌اند، از فریم {1}", "gaze": "نگاه {0} ثانیه ثابت مانده، از فریم {1}",
      "head": "پرش سر: {0} درجه در یک فریم، فریم {1}",
      "fast": "حرکت تند وسیله: {0} متر بر ثانیه، فریم {1}",
      "hidden": "در قاب است ولی از رندر خاموش شده، {0} فریم، از فریم {1}. آدم را خاموش نکن؛ مسیرش را عوض کن تا بیرون قاب باشد",
      "slide": "لغزش در تکیه، متر {0} فریم {1}",
      "hand": "فاصله دست یا خوانایی کافی نیست {0} فریم {1}",
      "no_contact": "شاهد تماس ناکافی {0} فریم {1}",
      "heavy": "بار سنگین تند جابه‌جا شده: {0} متر بر ثانیه نسبت به کسی که آن را می‌برد، فریم {1}",
      "talk": "هنگام حرف‌زدن نفر دوم، نفر اول درست از پشت سر او رد می‌شود: {0} فریم، از فریم {1}",
      "behind": "نفر اول در آخرین فریم پیش از برش درست پشت نفر دوم است و در نمای بعد هم در قاب می‌ماند؛ متن و عکس نمای بعد باید او را هم نشان بدهند: فاصله روی تصویر {0} از پهنای قاب، فریم {1}",
      "cut": "نفر اول در آخرین فریم پیش از برش درست پشت نفر دوم است و در نمای بعد نیست: فاصله روی تصویر {0} از پهنای قاب، فریم {1}"}


def runs(flags):
    """(start index, length) of every run of True."""
    out, s = [], None
    for i, v in enumerate(list(flags) + [False]):
        if v and s is None: s = i
        if not v and s is not None: out.append((s, i - s)); s = None
    return out


def speeds(p, fps, w=4):
    n = len(p)
    return [math.dist(p[max(0, i - w)][:3], p[min(n - 1, i + w)][:3]) * fps / max(1, min(n - 1, i + w) - max(0, i - w)) for i in range(n)]


def headings(p, sp, w=3):
    out, last = [], None
    for i in range(len(p)):
        a, b = p[max(0, i - w)], p[min(len(p) - 1, i + w)]
        if sp[i] > .3 and math.hypot(b[0] - a[0], b[1] - a[1]) > .03:
            h = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
            last = h if last is None else last + (h - last + 180) % 360 - 180
            out.append(last)
        else: out.append(None); last = None
    return out


def inside(q): return q[2] > 0 and 0 <= q[0] <= 1 and 0 <= q[1] <= 1


def find_cuts(d):
    """First frame of every new shot: from the camera markers, else from a jump of the camera."""
    if d.get("cuts"): return list(d["cuts"])
    c = d.get("camera") or []
    return [d["start"] + i for i in range(1, len(c)) if math.dist(c[i][:3], c[i - 1][:3]) > 1 or abs((c[i][3] - c[i - 1][3] + 180) % 360 - 180) > 25]


def people_per_shot(d):
    """{first frame of the shot: [people whose head is inside the picture at some frame of it]}"""
    first, tr = d["start"], d["tracks"]; n = len(next(iter(tr.values()))["p"]); edge = [first] + sorted(find_cuts(d)) + [first + n]
    seen = lambda v, i: inside(v["s"][i]) and (not v.get("v") or v["v"][i])
    return {a: [k for k, v in tr.items() if v["role"] == "person" and v.get("s") and any(seen(v, i) for i in range(a - first, b - first))] for a, b in zip(edge, edge[1:])}


def review(d):
    fps, first, res, tr = d["fps"], d["start"], [], d["tracks"]
    sp = {k: speeds(v["p"], fps) for k, v in tr.items()}
    people = [k for k, v in tr.items() if v["role"] == "person"]
    def add(level, who, key, val, i): res.append((level, who, f"{key}|{val}|{first + i}"))
    for k, v in tr.items():
        p = v["p"]
        step = [math.dist(a[:3], b[:3]) for a, b in zip(p, p[1:])] or [0]
        jump = max(step) > JUMP
        if jump: add("FAIL", k, "jump", round(max(step), 2), step.index(max(step)) + 1)
        if v.get("free"): continue
        top = max(sp[k])
        if v["role"] != "person":
            if top > PROP and not jump: add("WARN", k, "fast", round(top, 1), sp[k].index(top))
            continue
        if top > WALK and not jump: add("FAIL", k, "speed", round(top, 1), sp[k].index(top))
        h, s = headings(p, sp[k]), int(round(fps)); worst = (0, 0)
        for i in range(len(h)):
            seg = h[i:i + s + 1]
            if None in seg or len(seg) < 2: seg = seg[:seg.index(None)] if None in seg else seg
            if len(seg) > 1: worst = max(worst, (max(seg) - min(seg), i))
        if worst[0] > TURN: add("FAIL", k, "turn", round(worst[0]), worst[1])
        if v.get("look"):
            q, a = v["look"], 0
            hs = [max(abs((y[0] - x[0] + 180) % 360 - 180), abs(y[1] - x[1])) for x, y in zip(q, q[1:])] or [0]
            if max(hs) > HEAD: add("FAIL", k, "head", round(max(hs)), hs.index(max(hs)) + 1)
            for i in range(1, len(q) + 1):
                if i == len(q) or max(abs((q[i][0] - q[a][0] + 180) % 360 - 180), abs(q[i][1] - q[a][1])) > 3:
                    if (i - a) / fps > 2.5 and max(sp[k][a:i]) < .3: add("WARN", k, "gaze", round((i - a) / fps, 1), a)
                    a = i
    for k in people:
        off = [i for i, q in enumerate(tr[k].get("s") or []) if tr[k].get("v") and inside(q) and not tr[k]["v"][i]]
        if off: add("FAIL", k, "hidden", len(off), off[0])
    for a, va in tr.items():
        for b, vb in tr.items():
            if b == a or not va.get("speech") or not va.get("s") or not vb.get("s"): continue
            hit = [i for x, y in va["speech"] for i in range(x - first, y - first + 1) if 0 <= i < len(va["s"]) and inside(va["s"][i]) and inside(vb["s"][i])
                   and abs(vb["s"][i][0] - va["s"][i][0]) < GAP and vb["s"][i][2] > va["s"][i][2]]
            if hit: add("WARN", b + " / " + a, "talk", len(hit), hit[0])
    for k, v in tr.items():
        if v.get("heavy") and v.get("carrier") in tr:
            rel = [[a[j] - b[j] for j in range(3)] for a, b in zip(v["p"], tr[v["carrier"]]["p"])]
            rs = speeds(rel, fps, 2); top = max(rs)
            if top > HEAVY: add("FAIL", k, "heavy", round(top, 1), rs.index(top))
    for c in find_cuts(d):
        i = c - first
        for a in people:
            sa = tr[a].get("s")
            if not sa or not (inside(sa[i - 1]) and inside(sa[i])): continue          # a stays in the picture across the cut
            for b in people:
                sb = tr[b].get("s")
                if b == a or not sb or not inside(sb[i - 1]): continue
                gap = abs(sb[i - 1][0] - sa[i - 1][0])
                if gap < GAP and sb[i - 1][2] > sa[i - 1][2]: add("WARN" if inside(sb[i]) else "FAIL", b + " / " + a, "behind" if inside(sb[i]) else "cut", round(gap, 2), i - 1)
    for i, a in enumerate(people):
        for b in people[i + 1:]:
            g = [math.dist(x[:2], y[:2]) for x, y in zip(tr[a]["p"], tr[b]["p"])]
            if min(g) < NEAR: add("FAIL", a + " / " + b, "close", round(min(g), 2), g.index(min(g)))
    if len(people) > 1:
        for s, n in runs([all(sp[k][i] < .05 for k in people) for i in range(len(tr[people[0]]["p"]))]):
            if n / fps > 1.5: add("WARN", "all", "still", round(n / fps, 1), s)
    for c in d.get("contacts",[]):
        k,i=c["id"],c["frame"]-first
        if c.get("confidence",0)<.8 or not 0<=i<len(tr[k]["p"]):
            add("FAIL",k,"no_contact",0,i)
        elif c["kind"]=="hand":
            if not c.get("readable") or c["gap_m"]<c["min_m"]: add("FAIL",k,"hand",c["gap_m"],i)
        else:
            foot,ground=c["foot"],c["ground"]
            if len(foot)!=len(ground) or len(foot)<2 or i+len(foot)>len(tr[k]["p"]):
                add("FAIL",k,"no_contact",0,i)
                continue
            rel=[[a-b for a,b in zip(x,y)] for x,y in zip(foot,ground)]
            slip=max(math.dist(x,rel[0]) for x in rel)
            if slip>c["tol_m"]: add("FAIL",k,"slide",round(slip,4),i)
    return res


def table(d):
    """One row per move or stop: who, what, from which second to which, from where to where."""
    fps, rows = d["fps"], []
    for k, v in d["tracks"].items():
        s, p = speeds(v["p"], fps), v["p"]
        mv = [x > .12 for x in s]; seg = [(a, n, True) for a, n in runs(mv)] + [(a, n, False) for a, n in runs([not x for x in mv])]
        for a, n, m in sorted(seg):
            if n < fps * .25: continue
            b = a + n - 1
            rows.append({"id": k, "fa": v.get("fa", k), "do": "move" if m else "stay", "from_s": round(a / fps, 1), "to_s": round((b + 1) / fps, 1),
                         "from_xy": f"{p[a][0]:.1f},{p[a][1]:.1f}", "to_xy": f"{p[b][0]:.1f},{p[b][1]:.1f}",
                         "metres": round(sum(math.dist(x[:3], y[:3]) for x, y in zip(p[a:b], p[a + 1:b + 1])), 2), "max_m_s": round(max(s[a:b + 1]), 2)})
    return rows


def page(d, res, rows):
    name = lambda k: " / ".join("همه" if x == "all" else d["tracks"].get(x, {}).get("fa", x) for x in k.split(" / "))
    note = lambda m: FA[m.split("|")[0]].format(*m.split("|")[1:])
    col = {"FAIL": "رد", "WARN": "هشدار"}
    li = "".join(f'<li class="{l}"><b>{col[l]}</b> {html.escape(name(k))}: {html.escape(note(m))}</li>' for l, k, m in res) or '<li class="OK">موردی پیدا نشد</li>'
    tb = "".join(f'<tr><td>{html.escape(r["fa"])}</td><td>{"حرکت" if r["do"] == "move" else "ایست"}</td><td>{r["from_s"]} تا {r["to_s"]}</td><td>{r["metres"]}</td><td>{r["max_m_s"]}</td></tr>' for r in rows)
    js = json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
    sh = "".join(f'<li>از فریم {a}: {len(w)} نفر در قاب، {html.escape("، ".join(name(x) for x in w) or "هیچ‌کس")}</li>' for a, w in people_per_shot(d).items()) if any(v.get("s") for v in d["tracks"].values()) else "<li>جای آدم‌ها در قاب ثبت نشده؛ صحنه را دوباره با همین ابزار بخوان</li>"
    return PAGE.replace("@LI@", li).replace("@TB@", tb).replace("@SH@", sh).replace("@DATA@", js)


PAGE = """<!doctype html><html lang="fa" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>نقشهٔ حرکت نما</title>
<style>body{font:16px/1.8 Vazirmatn,Tahoma,sans-serif;margin:0 auto;max-width:1100px;padding:20px;background:#f6f4ef;color:#222}canvas{width:100%;background:#fff;border:1px solid #ccc;border-radius:8px}
.bar{display:flex;gap:12px;align-items:center;margin:10px 0}input{flex:1}button{font:inherit;padding:6px 18px}table{border-collapse:collapse;width:100%;background:#fff}td,th{border:1px solid #ddd;padding:5px 9px;text-align:right}
.FAIL b{color:#b3261e}.WARN b{color:#9a6700}.OK{color:#1a6b34}</style>
<h1>نقشهٔ حرکت نما، دید از بالا</h1><p>خط هر رنگ مسیر یک نفر یا یک وسیله است. خط کوتاه روی هر نقطه جهت نگاه را نشان می‌دهد. مثلث خاکستری دوربین است.</p>
<canvas id="c" width="1500" height="820"></canvas><p id="k"></p><div class="bar"><button id="b">پخش</button><input id="r" type="range" dir="ltr" min="0" value="0"><span id="t"></span></div>
<h2>کنترل خودکار</h2><ul>@LI@</ul><h2>چه کسانی در هر نما دیده می‌شوند</h2><ul>@SH@</ul><h2>جدول زمان</h2><table><tr><th>کی یا چی</th><th>کار</th><th>ثانیه</th><th>متر</th><th>بیشترین سرعت، متر بر ثانیه</th></tr>@TB@</table>
<script>const D=@DATA@,c=document.getElementById('c'),g=c.getContext('2d'),r=document.getElementById('r'),K=Object.keys(D.tracks),C=['#c0392b','#2471a3','#1e8449','#9a6700','#7d3c98','#117a65','#d35400','#34495e','#a93272'];
let P=[];K.forEach(k=>P.push(...D.tracks[k].p));P.push(...D.camera);const n=D.tracks[K[0]].p.length;r.max=n-1;
const X=P.map(p=>p[0]),Y=P.map(p=>p[1]),x0=Math.min(...X)-1,x1=Math.max(...X)+1,y0=Math.min(...Y)-1,y1=Math.max(...Y)+1,S=Math.min(1500/(x1-x0),820/(y1-y0));
const q=p=>[(p[0]-x0)*S+(1500-(x1-x0)*S)/2,820-(p[1]-y0)*S-(820-(y1-y0)*S)/2];
function draw(i){g.clearRect(0,0,1500,820);g.strokeStyle='#eee';g.lineWidth=1;for(let m=Math.ceil(x0);m<x1;m++){const a=q([m,y0]),b=q([m,y1]);g.beginPath();g.moveTo(...a);g.lineTo(...b);g.stroke()}for(let m=Math.ceil(y0);m<y1;m++){const a=q([x0,m]),b=q([x1,m]);g.beginPath();g.moveTo(...a);g.lineTo(...b);g.stroke()}
const path=(a,s,w)=>{g.strokeStyle=s;g.lineWidth=w;g.beginPath();a.forEach((p,j)=>j?g.lineTo(...q(p)):g.moveTo(...q(p)));g.stroke()};if(D.camera.length){path(D.camera,'#999',2);const p=D.camera[i],a=q(p),h=-p[3]*Math.PI/180;g.fillStyle='#777';g.beginPath();g.moveTo(...a);g.lineTo(a[0]+46*Math.cos(h-.45),a[1]+46*Math.sin(h-.45));g.lineTo(a[0]+46*Math.cos(h+.45),a[1]+46*Math.sin(h+.45));g.fill()}
g.font='24px Vazirmatn,Tahoma';K.forEach((k,j)=>{const t=D.tracks[k],s=C[j%C.length],a=q(t.p[i]);path(t.p,s,3);g.fillStyle=s;for(let f=0;f<n;f+=D.fps)g.fillRect(q(t.p[f])[0]-3,q(t.p[f])[1]-3,6,6);
g.beginPath();t.role==='prop'?g.rect(a[0]-9,a[1]-9,18,18):g.arc(...a,13,0,7);g.fill();const l=t.look?t.look[i][0]:null;if(l!==null){const h=-l*Math.PI/180;g.lineWidth=5;g.beginPath();g.moveTo(...a);g.lineTo(a[0]+34*Math.cos(h),a[1]+34*Math.sin(h));g.stroke()}g.fillText(t.fa||k,a[0]+(j%2?20:-20),a[1]+[-20,38,-46,64][j%4])});
document.getElementById('t').textContent='ثانیهٔ '+(i/D.fps).toFixed(1)+'، فریم '+(D.start+i)}
document.getElementById('k').innerHTML=K.map((k,j)=>'<b style="color:'+C[j%C.length]+';margin-inline-end:22px">'+(D.tracks[k].role==='prop'?'■ ':'● ')+(D.tracks[k].fa||k)+'</b>').join('');
let T=null;r.oninput=()=>draw(+r.value);document.getElementById('b').onclick=e=>{if(T){clearInterval(T);T=null;e.target.textContent='پخش';return}e.target.textContent='ایست';T=setInterval(()=>{r.value=(+r.value+1)%n;draw(+r.value)},1000/D.fps)};draw(0)</script></html>"""


def read_scene(out, start, end, spec):
    import bpy
    from mathutils import Vector
    from bpy_extras.object_utils import world_to_camera_view as view
    s = bpy.context.scene; AX = {"X": (1, 0, 0), "-X": (-1, 0, 0), "Y": (0, 1, 0), "-Y": (0, -1, 0), "Z": (0, 0, 1), "-Z": (0, 0, -1)}
    if spec is None:
        spec = [{"id": str(o["ct_entity"]), "object": o.name, "role": str(o.get("ct_role", "person"))} for o in s.objects if o.get("ct_entity")]
    if not spec: raise SystemExit("no tracks: give tracks.json or set ct_entity on the objects")
    miss = [n for t in spec for n in (t["object"], t.get("look"), t.get("shown")) if n and n not in s.objects]
    if miss: raise SystemExit("objects not in the scene: " + ", ".join(miss))
    d = {"file": bpy.data.filepath, "fps": round(s.render.fps / s.render.fps_base, 3), "start": start, "end": end, "camera": [], "cuts": [],
         "markers": sorted([m.frame, m.name] for m in s.timeline_markers if not m.camera and start <= m.frame <= end),
         "tracks": {t["id"]: {"fa": t.get("fa", t["id"]), "role": t.get("role", "person"), "free": bool(t.get("free")), "heavy": bool(t.get("heavy")), "carrier": t.get("carrier"), "speech": t.get("speech"),
                              "p": [], "s": [], "v": [] if t.get("shown") else None, "look": [] if t.get("look") else None} for t in spec}}
    def ang(o, axis):
        v = o.matrix_world.to_3x3() @ Vector(AX[axis]); return round(math.degrees(math.atan2(v.y, v.x)), 1), round(math.degrees(math.atan2(v.z, math.hypot(v.x, v.y))), 1)
    marks = sorted((m.frame, m.camera) for m in s.timeline_markers if m.camera)
    prev = None
    for f in range(start, end + 1):
        s.frame_set(f)
        cam = next((c for a, c in reversed(marks) if a <= f), s.camera)
        if prev is not None and cam != prev: d["cuts"].append(f)
        prev = cam
        for t in spec:
            o, e = s.objects[t["object"]], d["tracks"][t["id"]]; w = o.matrix_world.translation
            e["p"].append([round(w.x, 4), round(w.y, 4), round(w.z, 4), ang(o, "X")[0]])
            if t.get("look"): e["look"].append(ang(s.objects[t["look"]], t.get("axis", "X")))
            if t.get("shown"): e["v"].append(0 if s.objects[t["shown"]].evaluated_get(bpy.context.evaluated_depsgraph_get()).hide_render else 1)
            if cam: q = view(s, cam, s.objects[t["look"]].matrix_world.translation if t.get("look") else w); e["s"].append([round(q.x, 4), round(q.y, 4), round(q.z, 3)])
        if cam: w = cam.matrix_world.translation; d["camera"].append([round(w.x, 4), round(w.y, 4), round(w.z, 4), ang(cam, "-Z")[0], round(cam.data.lens, 1)])
    out.mkdir(parents=True, exist_ok=True); (out / "motion.json").write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8"); print("motion.json", len(spec), "tracks")


def main():
    try:
        import bpy; a = sys.argv[sys.argv.index("--") + 1:]
    except ImportError: a = None
    if a is not None:
        return read_scene(Path(a[0]), int(a[1]), int(a[2]), json.loads(Path(a[3]).read_text(encoding="utf-8")) if len(a) > 3 else None)
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2 or not (Path(sys.argv[1]) / "motion.json").is_file(): print(__doc__); return 2
    out = Path(sys.argv[1]); d = json.loads((out / "motion.json").read_text(encoding="utf-8")); res, rows = review(d), table(d)
    with (out / "motion_times.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
    (out / "motion_map.html").write_text(page(d, res, rows), encoding="utf-8")
    for l, k, m in res: print(l, k, FA[m.split("|")[0]].format(*m.split("|")[1:]))
    for a, w in people_per_shot(d).items(): print("SHOT from frame", a, "people in the picture:", len(w), ", ".join(w))
    bad = any(l == "FAIL" for l, _, _ in res); print("RESULT", "FAIL" if bad else "PASS"); return int(bad)


if __name__ == "__main__": sys.exit(main())
