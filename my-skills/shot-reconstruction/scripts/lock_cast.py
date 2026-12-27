"""Independent lock, cast and dependency checks for schema 2."""
from pathlib import Path
import csv, hashlib, json

def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def inside(root, name):
    root = Path(root).resolve()
    p = (root / name).resolve()
    if not p.is_relative_to(root):
        raise ValueError("outside episode: "+str(name))
    return p

def records(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def active(root, seq, alias, take):
    ptr = inside(root, "state/active_locks.json")
    spec = json.loads(ptr.read_text(encoding="utf-8-sig"))[seq]
    file = inside(root, spec["file"])
    if digest(file) != spec["sha256"]:
        raise ValueError("changed lock manifest")
    rows = [r for r in records(file) if r["alias"] == alias]
    if len(rows)!=2 or {r["role"] for r in rows}!={"start","end"}:
        raise ValueError("need one start and one end")
    for r in rows:
        if (r["take"]!=take or r["source"]!=spec["version"] or not r["status"].startswith("LOCKED")
            or digest(inside(root,r["file"]))!=r["sha256"]):
            raise ValueError("stale or mismatched "+r["role"])
    return spec, {r["role"]:r for r in rows}

def lock_check(pk, root, motion):
    spec, rows = active(root, pk["sequence"], pk["alias"], pk["shot"])
    if spec!=pk["active_lock"] or not pk["alias"].startswith(pk["sequence"]+"-"):
        raise ValueError("wrong sequence/version")
    for role, r in rows.items():
        photos=[f for f in pk["files"] if f.get("anchor")==role or f["role"]==role+"_image"]
        if (len(photos)!=1 or photos[0]["sha256"]!=r["sha256"] or photos[0]["frame"]!=int(r["frame"])
            or motion[role]!=int(r["frame"]) or photos[0]["role"] not in ("image",role+"_image")):
            raise ValueError("wrong "+role+" anchor, frame or role")
    if motion["fps"]!=pk["fps"] or pk["frames"]!=motion["end"]-motion["start"]+1:
        raise ValueError("wrong duration")

def cast_check(pk, root, d, prompt):
    import motion_map
    rows=[r for r in records(inside(root,"05_previs/shot_states.csv")) if r["shot"]==pk["shot"] and r["scene"]==pk["sequence"]]
    states={(r["entity"],r["moment"]):r for r in rows}
    if len(states)!=len(rows): raise ValueError("duplicate state")
    assets=records(inside(root,"03_assets/assets.csv"))
    ids=[r["asset_id"] for r in assets if r.get("asset_id")]
    visible=set().union(*motion_map.people_per_shot(d).values())
    wanted=visible | {r["entity"] for r in rows if r.get("kind","person")=="person" and r["in_picture"].lower() in ("yes","true","1")}
    cards={f["sha256"]:f for f in pk["files"] if f["role"]=="image"}
    cast={c["id"]:c for c in pk["cast"]}
    if not wanted or set(cast)!=wanted or len(cast)!=len(pk["cast"]):
        raise ValueError("cast missing, extra or duplicate: "+str(wanted^set(cast)))
    used={}
    pending=[]
    for k,c in cast.items():
        if ids.count(k)!=1: raise ValueError(k+" asset missing or duplicated")
        seen=[i+d["start"] for i,s in enumerate(d["tracks"][k]["s"]) if motion_map.inside(s) and (not d["tracks"][k].get("v") or d["tracks"][k]["v"][i])]
        if not seen or c["span"]!=[min(seen),max(seen)]: raise ValueError(k+" visibility")
        prior=None
        for moment in ("start","end"):
            r=states[k,moment]
            pair=(r["state"],r["holding"])
            if not all(pair) or list(pair)!=c[moment]: raise ValueError(k+" state / holding mismatch")
            if prior and prior!=pair and not r.get("event"): raise ValueError(k+" unexplained transition")
            prior=pair
            ref=c.get(moment+"_ref",c.get("ref"))
            if not ref:
                if c.get("near") is not False or not c.get("description") or c["description"] not in prompt:
                    raise ValueError(k+" needs a matching reference")
                continue
            card=cards[ref]
            if card.get("approved") is not True: pending.append(k)
            region=c.get("region",[])
            if region and (len(region)!=4 or not (0<=region[0]<region[2]<=1 and 0<=region[1]<region[3]<=1)):
                raise ValueError(k+" invalid region")
            key=(ref,tuple(region))
            if any(a==ref and (not b or not region) and v!=k for (a,b),v in used.items()) or used.setdefault(key,k)!=k:
                raise ValueError("ambiguous shared sheet")
            target=next(t for t in card["subjects"] if t["id"]==k and t.get("region",[])==region)
            if target.get("neutral") and target.get("state"): raise ValueError("neutral sheet must not prescribe a load")
            if not target.get("neutral") and target.get("state")!=list(pair):
                raise ValueError(k+" wrong load or state")

    if pending: raise ValueError("unapproved: "+", ".join(sorted(set(pending))))

def strict(pk,folder,d,prompt,row):
    root=(folder/pk["episode"]).resolve()
    for name, check in (("active lock",lambda:lock_check(pk,root,d)),("cast",lambda:cast_check(pk,root,d,prompt))):
        try: check()
        except (OSError,KeyError,TypeError,IndexError,StopIteration,ValueError) as e:
            row(name,"FAIL",str(e) or "missing evidence")
        else: row(name,"PASS","matched")
    deps=[folder/pk["motion"],folder/pk.get("beats","beats.csv"),root/"03_assets/assets.csv",
          root/"05_previs/shot_states.csv",root/"state/active_locks.json"]
    row("bound inputs","PASS" if all(f.is_file() and pk.get("inputs",{}).get(f.name)==digest(f) for f in deps) else "FAIL","motion, beats, assets, states, pointer")
    if d and any(v in ("pending","unknown","") for c in pk["cast"] for t in ("start","end") for v in c[t]):
        row("unresolved states","UNVERIFIED","fill confirmed state/holding")
    if not pk.get("maker"): row("maker","FAIL","missing")
    if not d or not d.get("contacts_reviewed") or not d.get("contacts") or not any(c["kind"]=="hand" for c in d["contacts"]):
        row("contact evidence","UNVERIFIED","review stances and hand clearance before ordering")
