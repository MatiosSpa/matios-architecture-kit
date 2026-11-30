"""Semantic, localization, contrast, provenance and packaging regression checks."""
import hashlib
import json
import posixpath
from pathlib import Path
import sys
import re
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from build import build, PALETTES, ROLES, theme, source
from catalog import SCENARIOS, LANGUAGES, native_body, tr
from package import package
from validate import validate


class DeliveryTests(unittest.TestCase):
    def test_generated_sources_and_navigation_are_reproducible(self):
        with tempfile.TemporaryDirectory() as tmp:
            target=Path(tmp)
            build(target)
            for file in target.rglob('*'):
                if file.is_file():
                    self.assertEqual(file.read_bytes(),(ROOT/file.relative_to(target)).read_bytes(),str(file))

    def test_all_previews_match_sources_and_theme(self):
        self.assertEqual(validate()['examples'],138)

    def test_flow_references_and_translations_are_complete(self):
        for item in SCENARIOS:
            for key in ('title','subtitle','note'):
                for language in LANGUAGES:
                    self.assertTrue(tr(item[key],language).strip())
            if item['kind'] != 'flowchart':
                continue
            ids={node['id'] for node in item['nodes']}
            self.assertEqual(len(ids),len(item['nodes']))
            for node in item['nodes']:
                for language in LANGUAGES:
                    self.assertTrue(tr(node['label'],language))
                    self.assertTrue(tr(node['detail'],language))
            for edge in item['edges']:
                self.assertIn(edge['source'],ids)
                self.assertIn(edge['target'],ids)
                for language in LANGUAGES:
                    self.assertTrue(tr(edge['label'],language))
            boundary_members=[]
            for boundary,label,members in item['boundaries']:
                self.assertNotIn(boundary,ids)
                self.assertTrue(set(members)<=ids)
                boundary_members.extend(members)
            self.assertEqual(len(boundary_members),len(set(boundary_members)))

    def test_semantic_contracts_are_not_lost(self):
        items={item['slug']:item for item in SCENARIOS}
        links=lambda slug:{(e['source'],e['target'],e['kind']) for e in items[slug]['edges']}
        self.assertIn(('inbox','ack','sync'),links('webhook-receiver'))
        self.assertNotIn(('verify','ack','sync'),links('webhook-receiver'))
        self.assertIn(('approve','tool','sync'),links('tool-authority'))
        self.assertNotIn(('model','tool','sync'),links('tool-authority'))
        self.assertIn(('quality','quarantine','failure'),links('quality-pipeline'))
        self.assertIn(('long','gate','sync'),links('burn-rate-response'))
        self.assertIn(('short','gate','sync'),links('burn-rate-response'))
        self.assertIn(('broker','relay','control'),links('transactional-outbox'))
        er=native_body(items['order-model'],'en')
        self.assertIn('order_id PK,FK',er)
        self.assertIn('line_number PK',er)
        self.assertIn('ORDER ||--|{ LINE',er)
        classes=native_body(items['domain-classes'],'en')
        self.assertIn('Order "1" *-- "1..*" Line',classes)
        self.assertIn('Product "1" <-- "0..*" Line',classes)

    def test_label_contrast_and_theme_portability(self):
        def luminance(color):
            rgb=[int(color[i:i+2],16)/255 for i in (1,3,5)]
            linear=[v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4 for v in rgb]
            return sum(a*b for a,b in zip(linear,(0.2126,0.7152,0.0722)))
        def contrast(a,b):
            bright,dark=sorted((luminance(a),luminance(b)),reverse=True)
            return (bright+0.05)/(dark+0.05)
        for mode,p in PALETTES.items():
            config=theme(mode)
            self.assertEqual(config['theme'],'base')
            self.assertFalse(config['htmlLabels'])
            self.assertGreaterEqual(contrast(p['text'],p['surface']),4.5)
            self.assertGreaterEqual(contrast(p['muted'],p['surface']),4.5)
            for role,(_,light,dark,_,_) in ROLES.items():
                self.assertGreaterEqual(contrast(p['text'],dark if mode=='dark' else light),4.5,(mode,role))

    def test_only_theme_changes_between_modes(self):
        for item in SCENARIOS:
            for language in LANGUAGES:
                a=source(item,language,'light').split('---\n',2)[-1]
                b=source(item,language,'dark').split('---\n',2)[-1]
                canonical=lambda s:[line for line in s.splitlines() if not line.strip().startswith(('classDef','linkStyle'))]
                self.assertEqual(canonical(a),canonical(b))

    def test_archive_is_reproducible_and_contains_delivery_only(self):
        shipped=ROOT/'dist/MATIOS_Mermaid_preview.zip'
        self.assertEqual(hashlib.sha256(shipped.read_bytes()).hexdigest(),shipped.with_suffix('.zip.sha256').read_text().split()[0])
        with tempfile.TemporaryDirectory() as tmp:
            first=package(Path(tmp)/'first.zip');second=package(Path(tmp)/'second.zip')
            self.assertEqual(first.read_bytes(),second.read_bytes())
            self.assertEqual(first.read_bytes(),shipped.read_bytes())
            with zipfile.ZipFile(first) as archive:
                self.assertIsNone(archive.testzip())
                self.assertEqual(len([n for n in archive.namelist() if n.endswith('.mmd')]),138)
                self.assertEqual(len([n for n in archive.namelist() if n.endswith('.png')]),138)
                for name in archive.namelist():
                    self.assertNotIn('node_modules',name)
                    self.assertNotIn('__pycache__',name)
                    self.assertNotIn('.render-staging',name)
                    self.assertFalse(Path(name).is_absolute())
                    data=(ROOT/name).read_bytes()
                    self.assertEqual(archive.read(name),data if name.endswith('.png') else data.replace(b'\r\n',b'\n'))
                    if name.endswith(('.md','.html')):
                        for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"',archive.read(name).decode('utf-8')):
                            target=next(value for value in pair if value).split('#')[0]
                            if target and not re.match(r'^[a-zA-Z][\w+.-]*:',target):
                                resolved=posixpath.normpath(posixpath.join(posixpath.dirname(name),target))
                                self.assertIn(resolved,archive.namelist(),(name,target))


if __name__ == '__main__':
    unittest.main()
