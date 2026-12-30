"""Personal offline transfer. No pip, subprocess from a skill, network or credentials."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from datetime import datetime

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
CATALOG = 'cinatech-00-studio/references/extensions.json'
PIN = 'LOCAL_BUILD_ONLY'
SKIP = {'.git', '.venv', 'node_modules', '__pycache__', '.cache', '.pytest_cache',
        'env', 'local-tools.json', '.env', '.ssh', '.gitignore', '.idea', '.vscode'}
DEMO = {'.mp4', '.mov', '.avi', '.wav', '.mp3', '.ogg', '.m4a', '.zip'}
SECRET = re.compile(rb'\b(sk-[a-zA-Z0-9_-]{37,}|gh[pso]_[A-Za-z0-9]{35,}|AKIA[A-Z0-9]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(b):
    return hashlib.sha256(b).hexdigest()


def safe(rel):
    parts = rel.split('/')
    require(len(parts) >= 2 and all(part and part not in ('.', '..')
            and not part.endswith((' ', '.')) and not re.search(r'[<>:"\\|?*\x00-\x1f]', part)
            and not re.fullmatch(r'(?i)(con|prn|aux|nul|com[1-9]|lpt[1-9])', part.split('.')[0])
            for part in parts), 'Unsafe relative path: ' + rel)
    return rel


def allowed(rel):
    safe(rel)
    parts = rel.lower().split('/')
    if any(p in SKIP or p.startswith('.env') for p in parts):
        return False
    if parts[0] == 'unrender' and parts[1] == 'results':
        return False
    tail = parts[-1]
    if tail in {'credentials.json', 'id_rsa', 'id_ed25519', 'auth.json', 'cookies.txt'}:
        return False
    if Path(tail).suffix in {'.pyc', '.pfx', '.pem', '.key', '.exe', '.dll', '.db', '.sqlite', '.bak'}:
        return False
    # Do not migrate third-party demo clips, music or archives. Retain the owner's
    # logo and the credited SFX of the existing personal HyperFrames installation.
    if Path(tail).suffix in DEMO:
        return rel == 'cinatech-11-export/assets/logo/cinatech-logo-sting.mp4' or (
            rel.startswith('hyperframes-media/assets/sfx/') and tail.endswith('.mp3'))
    return True


def load_catalog(path):
    rows = json.loads(path.read_text('utf-8-sig'))
    result = {row['name']: row for row in rows}
    require(len(rows) == len(result) == 21 and
            sum(r['mode'] == 'core' for r in rows) == 9 and
            sum(r['mode'] == 'optional' for r in rows) == 12, 'Invalid 9 + 12 catalog')
    return result


def collect(src, name):
    folder = src / name
    require((folder / 'SKILL.md').is_file(), 'Missing source: ' + name)
    for p in sorted(folder.rglob('*')):
        if not p.is_file():
            continue
        rel = p.relative_to(src).as_posix()
        if not allowed(rel):
            continue
        require(p.resolve().is_relative_to(folder.resolve()), 'External file: ' + rel)
        b = p.read_bytes()
        require(not SECRET.search(b), 'Possible credential: ' + rel)
        if rel == name+'/SKILL.md':
            require(b.strip(), 'Empty entry: ' + rel)
        yield rel, b


def build(src, dest, tool_root):
    # Never publish this private archive. This uses the owner's local authorized
    # files for a transfer to their second computer, outside the Git worktree.
    require(not dest.resolve().is_relative_to(BASE), 'Choose a private location outside the repository')
    require(not dest.exists(), 'Archive already exists')
    import build as hubs
    reg = hubs.load()
    mine = BASE / 'my-skills'
    rows = load_catalog(mine / CATALOG)
    extensions = {n: s['cinatech_addon'] for n, s in reg['skills'].items() if s.get('cinatech_addon')}
    require(extensions == {n: r['mode'] for n, r in rows.items()}, 'Registry mismatch')
    pins = json.loads((HERE/'cinatech_addons.lock.json').read_text('utf8'))
    require(set(pins) == set(rows), 'Incomplete pins')
    for name in rows:
        require(signature(src,name)==pins[name], 'Verify local changes before packaging: ' + name)
    own = {p.parent.name for p in mine.glob('*/SKILL.md')}
    names = own | {n for n, s in reg['skills'].items() if not s.get('plugin')}
    require(not (set(rows) & set(reg['archived'])), 'Duplicate in archive')
    entries, blobs, seen = {}, set(), set()
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        payload = Path(temp) / 'payload.zip'
        with zipfile.ZipFile(payload, 'x', zipfile.ZIP_DEFLATED, compresslevel=4) as z:
            def add(rel, b):
                safe(rel)
                require(rel.casefold() not in seen, 'Duplicate path: ' + rel)
                seen.add(rel.casefold())
                h = digest(b)
                if h not in blobs:
                    z.writestr(h, b)
                    blobs.add(h)
                entries[rel] = h
            for name in sorted(names):
                for rel, b in collect(mine if name in own else src, name):
                    add(rel, b)
            for name in ['style-cinematography-director', 'screenplay-and-scene-writing']:
                lic = src / 'director-skills/LICENSE'
                if name + '/LICENSE' not in entries:
                    require(lic.is_file(), 'Missing director-skills/LICENSE')
                    add(name + '/LICENSE', lic.read_bytes())
            om = tool_root/'OpenMontage/LICENSE'
            if not om.is_file():
                om = src / 'threejs-world-generation/LICENSE'
            require(om.is_file(), 'Missing OpenMontage license: select --tools or use an authorized source including notices')
            if om.is_file():
                for name in rows:
                    if 'openmontageinc/' in reg['skills'][name]['source'] and name+'/LICENSE' not in entries:
                        add(name+'/LICENSE',om.read_bytes())
            for d in reg['domains']:
                text = hubs.hub_text(d, reg).replace(str(hubs.C.skills_dir()), '@@SKILLS@@')
                add(d['hub'] + '/SKILL.md', text.encode())
            meta = {'format': 1, 'files': entries, 'groups': extensions,
                    'hubs': [d['hub'] for d in reg['domains']],
                    'sources': {n: reg['skills'][n]['source'] for n in rows}}
            z.writestr('index.json', json.dumps(meta, ensure_ascii=False))
        h = digest(payload.read_bytes())
        setup = Path(__file__).read_text('utf8').replace("PIN = 'LOCAL_BUILD_ONLY'", "PIN = '" + h + "'", 1)
        with zipfile.ZipFile(dest, 'x', zipfile.ZIP_STORED) as z:
            z.writestr('setup_cinatech.py', setup)
            z.write(payload, 'payload.zip')
            z.write(BASE/'CINATECH_INSTALL.md', 'START_HERE.md')
            z.writestr('install_windows.cmd', '@echo off\r\ncd /d "%~dp0"\r\npython -B setup_cinatech.py install --target both\r\nif errorlevel 1 echo Review messages above.\r\npause\r\n')
        print('Private transfer:', dest, len(names), 'skills,', len(entries), 'files,', len(blobs), 'distinct contents')


def checkpoint(root, rel):
    target = root / safe(rel)
    require(target.resolve().is_relative_to(root.resolve()), 'Linked outside destination: ' + rel)
    return target


def atom(path, b, old):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        f.write(b)
    tmp = Path(f.name)
    try:
        require((path.read_bytes() if path.exists() else None) == old, 'Changed during install: ' + str(path))
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def links(src, dst, names):
    if dst.resolve() == src.resolve():
        return
    dst.mkdir(parents=True, exist_ok=True)
    missing = [n for n in names if not (dst/n).exists()]
    if not missing:
        return
    if os.name == 'nt':
        env = dict(os.environ, CT_SOURCE=str(src), CT_LINKS=str(dst), CT_NAMES=json.dumps(missing))
        # New junctions only. No command interpolation, deletion or privileges.
        script = """$ErrorActionPreference='Stop'
foreach ($name in (ConvertFrom-Json $env:CT_NAMES)) {
  $link = Join-Path $env:CT_LINKS $name
  $source = Join-Path $env:CT_SOURCE $name
  New-Item -ItemType Junction -Path $link -Target $source | Out-Null
}"""
        subprocess.run(['powershell.exe', '-NoProfile', '-NonInteractive', '-Command', script],
                       env=env, check=True)
    else:
        for name in missing:
            (dst/name).symlink_to(src/name, target_is_directory=True)

# Root notices inherited from the upstream projects must not break re-import.
# Unknown or modified notices still participate in the version signature.
NOTICES = {
    "threejs-world-generation": "0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0",
    "style-cinematography-director": "5c609a7d9174ac54756c1cf35d486920618adb9a0a9ee8688121ea9a0d80ee70",
    "hyperframes-core": "0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0",
    "hyperframes-media": "0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0",
    "hyperframes-animation": "0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0",
    "screenplay-and-scene-writing": "5c609a7d9174ac54756c1cf35d486920618adb9a0a9ee8688121ea9a0d80ee70",
    "music-to-video": "0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0"
}


def signature(src, name):
    h = hashlib.sha256()
    for path, b in collect(src, name):
        if b'\0' not in b:
            b = b.replace(b'\r\n',b'\n')
        if path == name+'/LICENSE' and NOTICES.get(name) == digest(b):
            continue
        h.update((path+'\0'+digest(b)+'\n').encode('utf-8'))
    return h.hexdigest()


def import_addons(src, dst, dry=False, core=False):
    """Only accept the approved private copy. Never replace or execute files."""
    index = load_catalog(BASE/'my-skills'/CATALOG)
    pins = json.loads((HERE/'cinatech_addons.lock.json').read_text('utf8'))
    require(set(pins)==set(index), 'Catalog/pin mismatch')
    result = {}
    for name, row in index.items():
        if core and row['mode']!='core':
            result[name]='optional: disabled'
            continue
        p = dst/name
        if p.exists():
            result[name]='exists' if (p/'SKILL.md').is_file() and signature(dst,name)==pins[name] else 'CHECK local differences, preserved'
            continue
        if not src or not (src/name/'SKILL.md').is_file():
            result[name]='NEEDS authorized source'
            continue
        if signature(src,name)!=pins[name]:
            result[name]='CHECK source version'
            continue
        if not dry:
            dst.mkdir(parents=True,exist_ok=True)
            with tempfile.TemporaryDirectory(dir=dst) as tmp:
                for rel,b in collect(src,name):
                    atom(Path(tmp)/rel,b,None)
                require(signature(Path(tmp),name)==pins[name], 'Copy verification failed')
                require(not p.exists(), 'Destination occupied')
                (Path(tmp)/name).rename(p)
        result[name]='would import' if dry else 'installed'
    return result


def transfer(a):
    payload = HERE/'payload.zip'
    require(PIN != 'LOCAL_BUILD_ONLY' and digest(payload.read_bytes()) == PIN, 'Package integrity failure')
    bases = [a.home.resolve()/('.'+app) for app in
             (['claude','codex'] if a.target == 'both' else [a.target])]
    root = (bases[0]/'skills').resolve()
    write = a.action == 'install'
    with zipfile.ZipFile(payload) as z:
        m = json.loads(z.read('index.json'))
        require(m['format'] == 1, 'Unknown package version')
        names = set()
        changes, conflicts = [], []
        table = {}
        for rel, h in m['files'].items():
            name = safe(rel).split('/')[0]
            if a.core and m['groups'].get(name) == 'optional':
                continue
            require(allowed(rel) and re.fullmatch('[a-f0-9]{64}', h), 'Bad file: '+rel)
            names.add(name)
            table[rel] = h
        def content(rel):
            b = z.read(table[rel])
            require(digest(b) == table[rel], 'Damaged: '+rel)
            if rel.split('/')[0] in m['hubs']:
                b = b.replace(b'@@SKILLS@@', str(root).encode())
            return b
        def check(rel, path):
            b = content(rel)
            if not path.exists():
                return 'missing'
            x = path.read_bytes()
            if x == b or (b'\x00' not in b and x.replace(b'\r\n', b'\n') == b.replace(b'\r\n', b'\n')):
                return 'ok'
            return 'changed'
        for rel in table:
            p = checkpoint(root, rel)
            state = check(rel, p)
            if state == 'missing':
                changes.append(rel)
            elif state != 'ok':
                conflicts.append(rel)
        if len(bases) == 2:
            dst = bases[1]/'skills'
            for n in sorted(names):
                if (dst/n).exists() and (dst/n).resolve() != (root/n).resolve():
                    conflicts.append('separate Codex folder: '+n)
                elif not write and not (dst/n).exists():
                    conflicts.append('missing Codex link: '+n)
        print('Checked',len(names),'folders /',len(table),'files. Missing:',len(changes),'Conflicts:',len(conflicts))
        for rel in conflicts[:25]:
            print('CONFLICT',rel)
        if conflicts or (changes and not write):
            for rel in changes[:12]:
                print('MISSING',rel)
            return 2
        if write:
            for rel in changes:
                atom(checkpoint(root,rel),content(rel),None)
            if len(bases)==2:
                links(root, dst, sorted(names))
        for base in bases:
            for name in names:
                require((base/'skills'/name).resolve() == (root/name).resolve(), 'Check link: '+name)
        for rel in changes:
            require(check(rel,root/rel)=='ok','Failed verification: '+rel)
        groups = m['groups']
        for k in ('core','optional'):
            group = [n for n,g in groups.items() if g==k and n in names]
            print(k,len(group),'|',', '.join(group))
        require(all(n+'/SKILL.md' in table for n in names), 'Missing entry')
        external = a.tools.resolve()
        cfg = root/'cinatech-00-studio/local-tools.json'
        if write and not cfg.exists():
            atom(cfg, json.dumps({'root':str(external)},ensure_ascii=False).encode(), None)
        if cfg.is_file():
            external = Path(json.loads(cfg.read_text('utf-8-sig'))['root'])
        if write:
            # Do not replace the owner's routing files or settings.
            hint = ('# CinaTech\n\nبرای ساخت فیلم با سیناتک ابتدا cinatech-00-studio و filmguard را از پوشهٔ skills بخوان. '
                    'فقط مکمل مربوط به مرحله را انتخاب کن. انتخاب گزینه‌های اختیاری، آپلود و هزینه هر یک به تأیید مالک نیاز دارند.\n')
            for base in bases:
                path = base / ('AGENTS.md' if base.name == '.codex' else 'CLAUDE.md')
                if not os.path.lexists(path):
                    atom(path,hint.encode(),None)
        print('Tool root:',external)
        for rel in ['OpenMontage/tools/graphics/threejs_world.py','OpenMontage/AGENT_GUIDE.md',
                    'OpenMontage/.venv/Scripts/python.exe','HyperFrames/node_modules/.bin/hyperframes.cmd']:
            print('FOUND' if (external/rel).is_file() else 'CHECK',rel)
        for cmd in ('blender','node','ffmpeg','ffprobe','tmux'):
            print(cmd,shutil.which(cmd) or 'CHECK PATH')
        print('MadameFX: check connection separately. Unrender: check environment and tmux-agent-team separately.')
        print('Files verified. External engines and accounts were not run.')
    return 0


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    actions=['install','check'] if PIN!='LOCAL_BUILD_ONLY' else ['pack']
    ap.add_argument('action',choices=actions)
    ap.add_argument('--home',type=Path,default=Path.home())
    ap.add_argument('--tools',type=Path,default=Path(os.getenv('CINATECH_TOOLS','G:/AI_Tools')))
    ap.add_argument('--target',choices=['both','codex','claude'],default='both')
    ap.add_argument('--core',action='store_true',help='Only the 9 primary extensions')
    ap.add_argument('--source',type=Path,default=Path.home()/'.claude/skills')
    ap.add_argument('--out',type=Path)
    a=ap.parse_args()
    if a.action=='pack':
        if not a.out:
            ap.error('Specify --out outside the repository. For personal transfer only.')
        build(a.source,a.out,a.tools)
        return 0
    return transfer(a)


if __name__=='__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, zipfile.BadZipFile, subprocess.CalledProcessError) as err:
        print('STOP:',err,file=sys.stderr)
        sys.exit(2)
