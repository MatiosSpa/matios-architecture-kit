"""Native composition, containment, provenance and standalone delivery contracts."""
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
import build_blocks as blocks
import export_blocks
import package_blocks
from import_icons import safe_svg
from validate import check_graph,decode,library
MODULE=blocks.MODULE


def cells(graph):
    result={}
    for node in graph.find('root'):
        c=node if node.tag=='mxCell' else node.find('mxCell')
        result[node.get('id') or c.get('id')]=c
    return result


class BlocksTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries=library(MODULE/'MATIOS_Blocks.xml')
        cls.manifest=json.loads((MODULE/'manifest.json').read_text(encoding='utf-8'))

    def test_complete_library_and_localized_editable_fields(self):
        self.assertEqual(16,len(blocks.BLOCKS));self.assertEqual(32,len(self.entries))
        self.assertEqual({f'blocks-{kind}-{theme}' for kind in blocks.BLOCKS for theme in blocks.THEMES},{e['id'] for e in self.entries})
        for e in self.entries:
            g=decode(e);self.assertGreater(check_graph(g),0);self.assertEqual('none',g.get('adaptiveColors'))
            for node in g.iter('object'):
                self.assertEqual(node.get('label_pt'),node.get('label_pt-br'))
                self.assertTrue(all(node.get('label_'+lang) for lang in blocks.LANGUAGES))
        config=json.loads((MODULE/'MATIOS_Blocks_Configuration.json').read_text(encoding='utf-8'))
        panel=config['libraries'][0]['entries'][0]
        self.assertEqual('matios-blocks',panel['id']);self.assertEqual(4,len(panel['libs']))
        self.assertEqual(self.entries,[e for section in panel['libs'] for e in section['data']])

    def test_native_parentage_bounds_and_connection_targets(self):
        for e in self.entries:
            graph=decode(e);nodes=cells(graph)
            for id,c in nodes.items():
                style=c.get('style','');geo=c.find('mxGeometry');parent=nodes.get(c.get('parent'))
                if 'container=1' in style:
                    self.assertIn('swimlane;',style);self.assertIn('collapsible=0',style)
                    self.assertEqual('1',c.get('connectable'))
                elif c.get('vertex')=='1' and not style.startswith('group;'):
                    self.assertEqual('0',c.get('connectable'),(e['id'],id))
                if geo is None or parent is None or parent.find('mxGeometry') is None:continue
                pg=parent.find('mxGeometry')
                self.assertGreaterEqual(float(geo.get('x','0')),0)
                self.assertGreaterEqual(float(geo.get('y','0')),0)
                # The deliberately offset shadow extends four/five units.
                self.assertLessEqual(float(geo.get('x','0'))+float(geo.get('width','0')),float(pg.get('width'))+4,(e['id'],id))
                self.assertLessEqual(float(geo.get('y','0'))+float(geo.get('height','0')),float(pg.get('height'))+5,(e['id'],id))
                if 'image=' in style:
                    uri=re.search(r'(?:^|;)image=([^;]+)',style).group(1)
                    self.assertTrue(uri.startswith('data:image/svg+xml,'));safe_svg(base64.b64decode(uri.split(',',1)[1]))

    def test_examples_cover_blocks_themes_and_real_containment(self):
        examples=self.manifest['examples'];self.assertEqual(48,len(examples))
        self.assertEqual({(slug,lang,theme) for slug in blocks.SCENARIOS for lang in blocks.LANGUAGES for theme in blocks.THEMES},{(e['scenario'],e['language'],e['theme']) for e in examples})
        self.assertEqual(set(blocks.BLOCKS),{kind for _,kinds in blocks.SCENARIOS.values() for kind in kinds})
        for e in examples:
            p=ROOT/e['path'];self.assertEqual(p.read_bytes(),p.with_suffix('.xml').read_bytes())
            graph=ET.parse(p).find('./diagram/mxGraphModel');check_graph(graph);nodes=cells(graph)
            for fmt in ('svg','png'):export_blocks.check_image(p.with_suffix('.'+fmt),fmt)
            if e['scenario'] in ('platform-composition','environment-comparison'):
                self.assertEqual('workspace-lane-0',nodes['nested-service'].get('parent'))
                self.assertEqual('workspace-lane-1',nodes['nested-data'].get('parent'))
                self.assertIn('container=1',nodes['workspace-lane-0'].get('style'))
            if e['scenario']=='delivery-review':
                for index in range(3):self.assertEqual('workspace-lane-'+str(index),nodes['ticket-'+str(index)].get('parent'))
            if e['scenario']=='service-and-event':
                edge=nodes['publishes'];self.assertEqual(('first','second'),(edge.get('source'),edge.get('target')))
                self.assertIsNotNone(edge.find('mxGeometry/Array/mxPoint'))

    def test_source_integrity_and_self_contained_svg(self):
        sources=json.loads((MODULE/'sources.json').read_text(encoding='utf-8'))
        for icon in sources['icons']:
            source=(MODULE/icon['source']).read_bytes();self.assertEqual(icon['sourceSha256'],hashlib.sha256(source).hexdigest());safe_svg(source)
            for theme in blocks.THEMES:
                path=f'assets/{theme}/{icon["id"]}.svg'
                self.assertEqual((MODULE/path).read_bytes(),(blocks.ICONS/path).read_bytes())
        for notice in (MODULE/'licenses').iterdir():self.assertEqual(notice.read_bytes(),(blocks.ICONS/'licenses'/notice.name).read_bytes())

    def test_export_labels_have_no_unbreakable_overflow(self):
        from PIL import ImageFont
        fonts={}
        for example in self.manifest['examples']:
            for c in ET.parse(ROOT/example['path']).iter('mxCell'):
                value=c.get('value');geometry=c.find('mxGeometry')
                settings=dict(part.split('=',1) for part in c.get('style','').split(';') if '=' in part)
                if not value or geometry is None or settings.get('whiteSpace')!='wrap':continue
                key=(int(settings.get('fontSize','12')),settings.get('fontStyle')=='1')
                if key not in fonts:
                    names=('arialbd.ttf','DejaVuSans-Bold.ttf') if key[1] else ('arial.ttf','DejaVuSans.ttf')
                    for name in names:
                        try:
                            fonts[key]=ImageFont.truetype(name,size=key[0]*4);break
                        except OSError:pass
                    self.assertIn(key,fonts,'Install the documented export fonts')
                available=float(geometry.get('width'))-4
                for word in value.split():
                    self.assertLessEqual(fonts[key].getlength(word)/4,available,(example['path'],c.get('id'),word))

    def test_deterministic_regeneration(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);blocks.generate(root)
            for p in root.rglob('*'):
                if p.is_file():self.assertEqual(p.read_bytes(),(ROOT/p.relative_to(root)).read_bytes(),str(p))

    def test_reproducible_package_and_closed_navigation(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/'a.zip';q=Path(temp)/'b.zip';package_blocks.package(p);package_blocks.package(q)
            self.assertEqual(p.read_bytes(),q.read_bytes());self.assertEqual(p.read_bytes(),(ROOT/'dist/MATIOS_Blocks_preview.zip').read_bytes())
            with zipfile.ZipFile(p) as archive:
                names=set(archive.namelist());self.assertEqual(48,sum(n.endswith('/architecture.drawio') for n in names))
                sources=json.loads(archive.read('src/Matios.Architecture.Kit.Blocks/sources.json'))
                for icon in sources['icons']:
                    self.assertEqual(icon['sourceSha256'],hashlib.sha256(archive.read('src/Matios.Architecture.Kit.Blocks/'+icon['source'])).hexdigest())
                for name in names:
                    if not name.endswith(('.md','.html')):continue
                    for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"',archive.read(name).decode('utf-8')):
                        link=next(s for s in pair if s).split('#')[0]
                        if not link or link.startswith(('https:','http:','mailto:')):continue
                        self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names,(name,link))


if __name__=='__main__':unittest.main()
