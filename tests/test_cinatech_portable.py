"""Run from this repository with python -B -m unittest discover -s tests."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import sys
import zipfile
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import cinatech_portable as ct


class Routing(unittest.TestCase):
    def test_groups(self):
        rows = ct.load_catalog(ROOT / 'my-skills' / ct.CATALOG)
        reg = json.loads((ROOT / 'registry.json').read_text(encoding='utf8'))
        pins = json.loads((ROOT / 'tools/cinatech_addons.lock.json').read_text(encoding='utf8'))
        self.assertEqual(set(rows), set(pins))
        self.assertFalse(set(rows) & set(reg['archived']))
        self.assertEqual(set(rows), {n for n,v in reg['skills'].items() if v.get('cinatech_addon')})
        for name, row in rows.items():
            self.assertEqual(reg['skills'][name]['cinatech_addon'], row['mode'])
            self.assertTrue(row['stages'])
            for s in row['stages']:
                hub, = (ROOT/'my-skills').glob('cinatech-'+s+'-*/SKILL.md')
                text = hub.read_text('utf8')
                self.assertIn(name, text)
                self.assertIn('extensions.json', text)
        post=(ROOT/'my-skills/cinatech-08-post/SKILL.md').read_text('utf8')
        self.assertIn('Kling 4.0',post)
        self.assertIn('فقط وقتی مالک صریحاً',post)

    def test_no_private_paths(self):
        for path in ['unrender/env','a/.env.production','a/.venv/bin/b','a/.git/b',
                     'a/credentials.json','a/auth.json','unrender/results/x.png','a/demo.mp4',
                     'a/track.mp3','a/archive.zip','a/local-tools.json']:
            self.assertFalse(ct.allowed(path))
        for path in ['../test','a/../b','C:/a','/a','a/b:ads','a/NUL','a\\b','a/b.']:
            with self.assertRaises(ValueError):
                ct.safe(path)

    def test_idempotent_and_preserve(self):
        with tempfile.TemporaryDirectory() as tmp:
            temp=Path(tmp)
            src=temp/'src'
            dest=temp/'dest'
            for n in ['one','two']:
                (src/n).mkdir(parents=True)
                (src/n/'SKILL.md').write_text(n)
            pins={n:ct.signature(src,n) for n in ['one','two']}
            (temp/'cinatech_addons.lock.json').write_text(json.dumps(pins))
            catalog={'one':{'mode':'core'},'two':{'mode':'optional'}}
            with patch.object(ct,'HERE',temp),patch.object(ct,'load_catalog',return_value=catalog):
                self.assertEqual(ct.import_addons(src,dest,True)['one'],'would import')
                self.assertFalse(dest.exists())
                self.assertEqual(ct.import_addons(src,dest,core=True)['one'],'installed')
                self.assertFalse((dest/'two').exists())
                self.assertEqual(ct.import_addons(src,dest),{'one':'exists','two':'installed'})
                (dest/'two/SKILL.md').write_text('owner')
                self.assertIn('preserved',ct.import_addons(src,dest)['two'])
                self.assertEqual((dest/'two/SKILL.md').read_text(),'owner')

    def test_changed_payload(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(ct,'HERE',Path(tmp)), patch.object(ct,'PIN','0'*64):
            (Path(tmp)/'payload.zip').write_bytes(b'changed')
            with self.assertRaisesRegex(ValueError,'integrity'):
                ct.transfer(None)

    def test_conflict_is_preflighted(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            b=b'new'
            h=hashlib.sha256(b).hexdigest()
            with zipfile.ZipFile(p/'payload.zip','w') as z:
                z.writestr(h,b)
                z.writestr('index.json',json.dumps(dict(format=1,hubs=[],groups={},
                    files={'a/SKILL.md':h, 'b/SKILL.md':h})))
            orig=p/'.codex/skills/b/SKILL.md'
            orig.parent.mkdir(parents=True)
            orig.write_text('owner')
            with patch.object(ct,'HERE',p),patch.object(ct,'PIN',ct.digest((p/'payload.zip').read_bytes())):
                code=ct.transfer(SimpleNamespace(home=p,target='codex',action='install',core=False))
                self.assertEqual(code,2)
                self.assertEqual(orig.read_text(),'owner')
                self.assertFalse((p/'.codex/skills/a').exists())
