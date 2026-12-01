"""Independent icon provenance, portability, variants and delivery contracts."""
import base64
import hashlib
import json
from pathlib import Path
import posixpath
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import build_icons
import export_icons
import import_icons
import package_icons
from validate import decode,check_graph,library
MODULE=import_icons.MODULE

class IconsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog=build_icons.catalog()
        cls.entries=library(MODULE/'MATIOS_Icons.xml')
        cls.manifest=json.loads((MODULE/'manifest.json').read_text(encoding='utf-8'))

    def test_identity_counts_and_pinned_source_integrity(self):
        icons=self.catalog['icons']
        self.assertEqual(533,len(icons));self.assertEqual(533,len({i['id'] for i in icons}))
        self.assertEqual({'brand':287,'concept':141,'file':105},self.manifest['counts'])
        self.assertEqual({'devicon':'2.18.0','lucide-static':'1.84.0'},self.catalog['providers'])
        for i in icons:
            self.assertEqual({'en','es','pt'},set(i['labels']))
            self.assertTrue(all(i['labels'].values()))
            if i['source']:
                data=(MODULE/i['source']).read_bytes()
                self.assertEqual(i['sourceSha256'],hashlib.sha256(data).hexdigest())
                import_icons.safe_svg(data)
        for name in ('devicon','lucide-static'):
            self.assertIn('Permission',(MODULE/f'licenses/{name}-LICENSE.txt').read_text(encoding='utf-8'))
        self.assertIn('Feather',(MODULE/'licenses/lucide-static-LICENSE.txt').read_text(encoding='utf-8'))

    def test_svg_source_guard_rejects_active_or_remote_content(self):
        for fragment in ('<script>alert(1)</script>','<image href="https://example.test/a.svg"/>','<use href="https://example.test/a.svg#x"/>','<path onload="alert(1)"/>'):
            with self.assertRaises(AssertionError):
                import_icons.safe_svg(('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80">'+fragment+'</svg>').encode())

    def test_every_entry_is_self_contained_and_structurally_valid(self):
        self.assertEqual(2132,len(self.entries));self.assertEqual(2132,len({e['id'] for e in self.entries}))
        for entry in self.entries:
            graph=decode(entry);check_graph(graph)
            self.assertEqual('none',graph.get('adaptiveColors'))
            glyphs=[]
            for cell in graph.iter('mxCell'):
                style=cell.get('style','')
                if 'image=' in style:
                    uri=re.search(r'(?:^|;)image=([^;]+)',style).group(1)
                    self.assertTrue(uri.startswith('data:image/svg+xml,'))
                    svg=base64.b64decode(uri.split(',',1)[1]);import_icons.safe_svg(svg);glyphs.append(svg)
            self.assertEqual(1,len(glyphs))
            identity,presentation,theme=entry['id'].rsplit('-',2)
            self.assertEqual((MODULE/f'assets/{theme}/{identity}.svg').read_bytes(),glyphs[0])
            if presentation=='badge':
                labels=list(graph.iter('object'));self.assertEqual(1,len(labels))
                self.assertTrue(labels[0].get('label_pt-br'))
            else:self.assertEqual((80,80),(entry['w'],entry['h']))

    def test_category_libraries_partition_the_flat_library(self):
        ids=[]
        for category in self.catalog['categories']:
            entries=library(MODULE/f'libraries/MATIOS_Icons_{category}.xml')
            count=sum(i['category']==category for i in self.catalog['icons'])
            self.assertEqual(count*4,len(entries));ids.extend(e['id'] for e in entries)
        self.assertEqual(sorted(e['id'] for e in self.entries),sorted(ids))
        config=json.loads((MODULE/'MATIOS_Icons_Configuration.json').read_text(encoding='utf-8'))
        panel=config['libraries'][0]['entries'][0]
        self.assertEqual('matios-icons',panel['id']);self.assertEqual(14,len(panel['libs']))
        self.assertEqual(sorted(ids),sorted(e['id'] for s in panel['libs'] for e in s['data']))

    def test_generated_icons_keep_brand_paths_and_support_both_themes(self):
        for i in self.catalog['icons']:
            for theme in build_icons.THEMES:
                output=(MODULE/f'assets/{theme}/{i["id"]}.svg').read_bytes()
                self.assertEqual(output,build_icons.glyph(i,theme,self.catalog))
                parsed=import_icons.safe_svg(output)
                if i['kind']=='brand':
                    source=ET.parse(MODULE/i['source']).getroot()
                    nested=parsed.find('{http://www.w3.org/2000/svg}svg')
                    self.assertEqual([ET.tostring(c) for c in source],[ET.tostring(c) for c in nested])
                    for key,value in source.attrib.items():
                        if key not in ('x','y','width','height','preserveAspectRatio'):
                            self.assertEqual(value,nested.get(key))

    def test_complete_localized_sample_matrix_and_real_vector_exports(self):
        self.assertEqual(42,len(self.manifest['examples']))
        expected={(slug,lang,theme) for slug in build_icons.SCENARIOS for lang in build_icons.LANGUAGES for theme in build_icons.THEMES}
        self.assertEqual(expected,{(e['scenario'],e['language'],e['theme']) for e in self.manifest['examples']})
        for example in self.manifest['examples']:
            p=ROOT/example['path']
            self.assertEqual(p.read_bytes(),p.with_suffix('.xml').read_bytes())
            graph=ET.parse(p).find('./diagram/mxGraphModel');check_graph(graph)
            self.assertEqual('none',graph.get('adaptiveColors'))
            export_icons.check_image(p.with_suffix('.svg'),'svg');export_icons.check_image(p.with_suffix('.png'),'png')
            if example['scenario']=='icon-composition':
                edges=[c for c in graph.iter('mxCell') if c.get('edge')=='1']
                self.assertEqual(5,len(edges))
                self.assertTrue(all(c.find('mxGeometry/Array/mxPoint') is not None for c in edges))

    def test_offline_regeneration_matches_committed_assets(self):
        with tempfile.TemporaryDirectory() as temp:
            destination=Path(temp);build_icons.generate(destination)
            for p in destination.rglob('*'):
                if p.is_file():
                    self.assertEqual(p.read_bytes(),(ROOT/p.relative_to(destination)).read_bytes(),str(p.relative_to(destination)))

    def test_package_is_reproducible_and_navigation_is_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/'a.zip';q=Path(temp)/'b.zip'
            package_icons.package(p);package_icons.package(q)
            self.assertEqual(p.read_bytes(),q.read_bytes())
            self.assertEqual(p.read_bytes(),(ROOT/'dist/MATIOS_Icons_preview.zip').read_bytes())
            with zipfile.ZipFile(p) as archive:
                names=set(archive.namelist());self.assertEqual(42,sum(n.endswith('/architecture.drawio') for n in names))
                self.assertIn('src/Matios.Architecture.Kit.Icons/licenses/devicon-LICENSE.txt',names)
                for icon in self.catalog['icons']:
                    if icon['source']:
                        data=archive.read('src/Matios.Architecture.Kit.Icons/'+icon['source'])
                        self.assertEqual(icon['sourceSha256'],hashlib.sha256(data).hexdigest())
                for notice in (MODULE/'licenses').iterdir():
                    self.assertEqual(notice.read_bytes(),archive.read(notice.relative_to(ROOT).as_posix()))
                for name in names:
                    if not name.endswith(('.html','.md')):continue
                    text=archive.read(name).decode('utf-8')
                    for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"',text):
                        link=next(x for x in pair if x).split('#')[0]
                        if not link or link.startswith(('http:','https:','mailto:')):continue
                        target=posixpath.normpath(posixpath.join(posixpath.dirname(name),link))
                        self.assertIn(target,names,(name,link))

if __name__=='__main__':unittest.main()
