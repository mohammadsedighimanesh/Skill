"""Local pre-dispatch journal. No provider calls. Issue, consume once, reconcile."""
import argparse, hashlib, json, math, sqlite3, subprocess, sys, time
from pathlib import Path
SKILLS=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(SKILLS/"shot-reconstruction/scripts"))
from package_gate import gate,sha

def read(f):
    return json.loads(Path(f).read_text(encoding="utf-8-sig"))

def require(ok, reason):
    if not ok: raise ValueError(reason)

def binding(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()

def validate(root,folder,request,now):
    pk=read(folder/"package.json")
    require(pk.get("schema")==2 and (folder/pk["episode"]).resolve()==root.resolve(),"episode/schema")
    grant=read(folder/"approval.json")
    scope=grant["scope"]
    require(scope in ("PRODUCTION","TEST ONLY"),"scope")
    if scope=="PRODUCTION":
        subprocess.run([sys.executable,"-B",str(SKILLS/"cinatech-tool-state/scripts/episode_audit.py"),str(root),"--before-video"],check=True)
    require(pk.get("lock",{}).get("same_as_lock") or (scope=="TEST ONLY" and pk["lock"].get("source")==pk["active_lock"]["version"]),"unnamed historical test")
    require(pk["mode"] in ("omni_reference","generate"),"only verified reference routes")
    require(pk.get("shots") and pk.get("cast") and any(f["role"]=="video" for f in pk["files"]),"guide and cast required")
    require(all(f.get("approved") is True for f in pk["files"] if f["role"]=="image" and not f.get("anchor")),"reference approval required")
    checks=gate(folder)
    require(checks and all(c["verdict"]=="PASS" or (scope=="TEST ONLY" and c["check"]=="lock" and c["verdict"]=="TEST ONLY") for c in checks),"gate blocked")
    media=[[f["role"],f.get("tag"),f["sha256"],f["media_id"]] for f in pk["files"] if f["role"]!="prompt"]
    require(all(isinstance(m[3],str) and m[3].strip() for m in media) and media==request["media"],"actual ordered dispatch mismatch")
    spec={k:pk[k] for k in ("shot","model","mode","frames","fps","resolution","aspect_ratio","generate_audio")}
    spec.update(episode=str(root.resolve()),manifest=sha(folder/"package.json"),scope=scope,media=media)
    require(set(request)=={"media","spec","prompt_sha256","credits"},"unexpected dispatch fields")
    require(request["spec"]==spec and request["prompt_sha256"]==next(f["sha256"] for f in pk["files"] if f["role"]=="prompt"),"dispatch settings")
    quote=read(folder/"quote.json")
    require(quote["binding"]==grant["binding"]==binding(spec),"wrong approval or price binding")
    require(grant["approved"] is True and grant["owner_evidence"] and grant["id"] and grant["expires"]>now,"approval expired/missing")
    require(0<=now-quote["checked"]<=600 and 0<quote["credits"]<=grant["cap"] and math.isfinite(grant["cap"]),"price or freshness")
    require(quote["credits"]==request["credits"],"price changed")
    review=read(folder/pk.get("review","review.json"))
    return grant["id"],binding([spec,grant,review,request]),spec,quote["credits"]

def record(db,action,key,h,spec,cost,now,receipt=None):
    db.execute("CREATE TABLE IF NOT EXISTS tickets(id TEXT PRIMARY KEY, hash TEXT, shot TEXT, state TEXT, price REAL, spec TEXT)")
    db.execute("CREATE TABLE IF NOT EXISTS history(id TEXT, state TEXT, at REAL, evidence TEXT)")
    db.execute("BEGIN IMMEDIATE")
    try:
        prev=db.execute("SELECT hash,state FROM tickets WHERE id=?",(key,)).fetchone()
        if action=="settle":
            require(prev and prev[1]=="UNKNOWN" and receipt["status"] in ("BILLED","NO_CHARGE") and receipt["evidence"],"reconciliation evidence")
            state=receipt["status"]
            require(math.isfinite(receipt["actual"]) and (receipt["actual"]>0 if state=="BILLED" else receipt["actual"]==0),"actual charge")
        else:
            require(not db.execute("SELECT 1 FROM tickets WHERE state='UNKNOWN'").fetchone(),"reconcile previous dispatch first")
            if action=="issue":
                require(not prev,"approval already used")
                db.execute("INSERT INTO tickets VALUES(?,?,?,?,?,?)",(key,h,spec["shot"],"READY",cost,json.dumps(spec)))
                state="READY"
            else:
                require(action=="consume" and prev==(h,"READY"),"changed or used ticket")
                state="UNKNOWN"
        db.execute("UPDATE tickets SET state=? WHERE id=?",(state,key))
        db.execute("INSERT INTO history VALUES(?,?,?,?)",(key,state,now,json.dumps(receipt)))
        db.commit()
        return state
    except Exception:
        db.rollback()
        raise

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("episode",type=Path);p.add_argument("action",choices=["issue","consume","settle"])
    p.add_argument("file",type=Path,help="dispatch JSON in package folder, or receipt JSON")
    a=p.parse_args(); r=read(a.file); now=time.time()
    args=(r["id"],None,None,None) if a.action=="settle" else validate(a.episode,a.file.parent,r,now)
    with sqlite3.connect(a.episode/"state/take_tickets.sqlite") as db:
        print(record(db,a.action,*args,now,r if a.action=="settle" else None))

if __name__=="__main__": main()
