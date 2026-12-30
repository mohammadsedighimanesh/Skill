r"""Remove proven obsolete versions from the episode folder; originals, finals and unknown files stay.
Everything of an episode lives in its own folder; nothing is backed up elsewhere.

  python cleanup.py move  <episode folder> moves.json   # put files of an old film into the standard folders
  python cleanup.py plan  <episode folder> keep.json <list.csv>
  python cleanup.py apply <episode folder> <list.csv>

moves.json: [{"from": "rel/path", "to": "rel/path"}, ...] inside the episode folder; never overwrites.
keep.json: explicit keep, dependencies, dependencies_reviewed and remove with reason + replacement.
Unlisted files stay. Authorize before apply.
"""
import csv
import fnmatch
import json
import os
import shutil
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402

PROTECT_DIRS = {"گزارش‌ها", ".git"}


def rel(root, p):
    return p.relative_to(root).as_posix()


def protected(root):
    keep = set()
    st = root / "state"
    if st.is_dir():
        keep |= {rel(root, p) for p in st.iterdir() if p.is_file() and p.suffix in (".json", ".csv")}
    plans = sorted((root / "11_export").glob("QA_v*/plan.json"))
    if plans:
        pl = json.loads(plans[-1].read_text(encoding="utf-8"))["plan"]
        out = Path(pl["out_dir"])
        pj = plans[-1].parent / "parts.json"
        extra = [x for p_ in json.loads(pj.read_text(encoding="utf-8"))["parts"] for x in (p_["file"], p_["cover"])] if pj.exists() else []
        for k in [*pl.get("outputs", C.OUTPUTS), *extra]:
            f = out / (pl["names"][k] if k in pl["names"] else k)
            if f.exists() and root in f.resolve().parents:
                keep.add(rel(root, f.resolve()))
    return keep


def cmd_move(root, mj):
    moves = json.loads(Path(mj).read_text(encoding="utf-8"))
    for m in moves:
        a, b = (root / m["from"]).resolve(), (root / m["to"]).resolve()
        for x in (a, b):
            if root not in x.parents:
                sys.exit(f"outside the episode folder: {x}")
        if not a.exists():
            print(f"missing, skipped: {m['from']}")
            continue
        if b.exists():
            sys.exit(f"target exists, nothing more was moved: {m['to']}")
        b.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(a), str(b))
        print(f"moved: {m['from']} -> {m['to']}")


def digest(p):
    import hashlib
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def checked(root,name):
    if not name or any(x in name for x in (':','\\','*','?')) or Path(name).is_absolute() or any(x in ('','.','..') or x.rstrip('. ')!=x for x in name.split('/')):
        raise ValueError(name)
    p=root
    for bit in name.split('/'):
        p=p/bit
        if p.is_symlink() or getattr(p.lstat(),'st_file_attributes',0)&1024:
            raise ValueError(name)
    if root not in p.resolve().parents or not p.is_file():raise ValueError(name)
    return p

def rows_for(root,spec):
    if root.parent==root or spec.get('dependencies_reviewed')!=True:raise ValueError('Audit editor dependencies first')
    refs=[root/'08_post/edit.json',*root.glob('shots/*/shot.json')]
    state=root/'state/project_state.json'
    doc=json.loads(state.read_text('utf-8-sig')) if state.exists() else {}
    live=[doc.get(k) for k in ('locks','preparation')]
    live.extend(v for k,v in doc.items() if k.endswith('_master'))
    live.extend(json.loads(p.read_text('utf-8-sig')) for p in refs if p.exists())
    text=json.dumps(live,ensure_ascii=False).replace('\\\\','/').casefold()
    keep=protected(root)
    for name in spec['dependencies']:
        checked(root,name)
        keep.add(name)
    pats=[k.casefold() for k in list(keep)+spec['keep']]
    targets={x['replacement'].casefold() for x in spec['remove'].values()}
    rows=[]
    for name,x in spec['remove'].items():
        p=checked(root,name);q=checked(root,x['replacement']);k=name.casefold()
        if not x['reason'].strip() or not q.stat().st_size or k in targets or p.samefile(q):raise ValueError(name)
        if '/' not in k or set(k.split('/'))&{'state','.git','گزارش‌ها'} or k in text or p.suffix.lower() in ('.drp','.blend','.prproj','.aep') or any(fnmatch.fnmatchcase(k,g) or k.startswith(g.rstrip('/')+'/') for g in pats):raise ValueError('protected '+name)
        s=p.stat()
        rows.append([name,str(s.st_size),str(s.st_mtime_ns),digest(p),x['replacement'],digest(q),x['reason']])
    return rows

def cmd_plan(root,kj,out_csv):
    spec=json.loads(Path(kj).read_text('utf-8-sig'))
    rows=rows_for(root,spec)
    path=Path(out_csv);meta=Path(out_csv+'.json')
    if meta.exists():raise FileExistsError(meta)
    with path.open('x',encoding='utf-8-sig',newline='') as f:
        wr=csv.writer(f);wr.writerow(['path','bytes','mtime_ns','sha256','replacement','replacement_sha256','reason']);wr.writerows(rows)
    meta.write_text(json.dumps(dict(root=str(root),spec=spec,sha256=digest(path)),ensure_ascii=False),'utf8')
    for folder in sorted({r[0].split('/')[0] for r in rows}):
        subset=[r for r in rows if r[0].startswith(folder+'/')]
        print(folder,len(subset),sum(int(r[1]) for r in subset))

def cmd_apply(root,out_csv):
    path=Path(out_csv);meta=json.loads(Path(out_csv+'.json').read_text('utf8'))
    if str(root)!=meta['root'] or digest(path)!=meta['sha256']:raise ValueError('plan mismatch')
    with path.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.reader(f))[1:]
    if rows!=rows_for(root,meta['spec']):raise ValueError('changed since plan')
    total=0
    for name,size,mtime,h,repl,rh,reason in rows:
        p=checked(root,name);q=checked(root,repl)
        if p.stat().st_mtime_ns!=int(mtime) or digest(p)!=h or digest(q)!=rh:raise ValueError(name)
        total+=int(size) if p.stat().st_nlink==1 else 0
        p.unlink()
        d=p.parent
        while d!=root and not any(d.iterdir()):
            d.rmdir();d=d.parent
    print(json.dumps(dict(deleted=len(rows),removed_bytes=total)))


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    act, root = sys.argv[1], Path(sys.argv[2]).resolve()
    if not root.is_dir():
        sys.exit(f"not a folder: {root}")
    if act == "move":
        cmd_move(root, sys.argv[3])
    elif act == "plan" and len(sys.argv) == 5:
        cmd_plan(root, sys.argv[3], sys.argv[4])
    elif act == "apply":
        cmd_apply(root, sys.argv[3])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
