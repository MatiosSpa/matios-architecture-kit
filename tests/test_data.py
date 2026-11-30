"""Data palette, topology, rendering and independent delivery regressions."""
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_data as data
import data_shapes as shapes
import export_drawio
import package_data
from validate import library, decode, check_graph


def nodes(graph):
    return {node.get("id"): node for node in graph.iter("mxCell") if node.get("id")}


def graph(slug, language="en", theme="light"):
    return ET.fromstring(data.sample(slug, language, theme)).find("diagram/mxGraphModel")


class DataTests(unittest.TestCase):
    def test_palette_translation_geometry_and_configuration(self):
        entries = library(data.MODULE / "MATIOS_Data.xml")
        self.assertEqual(154, len(entries))
        self.assertEqual(154, len({entry['id'] for entry in entries}))
        config = json.loads((data.MODULE / 'MATIOS_Data_Configuration.json').read_text(encoding='utf-8'))
        panel = config['libraries'][0]['entries'][0]
        self.assertEqual('matios-data', panel['id'])
        self.assertEqual(entries, panel['libs'][0]['data'])
        for entry in entries:
            model = decode(entry)
            self.assertGreater(check_graph(model), 0)
            semantic = [c for c in model.iter('mxCell') if c.get('dataKind') in shapes.SHAPES or c.get('edge') == '1']
            self.assertEqual(1, len(semantic), entry['id'])
            self.assertFalse(list(model.iter('image')))
            for cell in model.iter('mxCell'):
                self.assertNotIn('securityKind', cell.attrib)
                self.assertNotIn('umlKind', cell.attrib)
                self.assertNotIn('aiKind', cell.attrib)
                self.assertNotIn('cloudKind', cell.attrib)
                self.assertNotIn('image=', cell.get('style', ''))
            for cell in model.iter('object'):
                self.assertEqual(cell.get('label_en'), cell.get('label'))
                self.assertTrue(all(cell.get(k) for k in ('label_es', 'label_pt', 'label_pt-br')))

    def test_full_matrix_and_palette_coverage_with_valid_endpoints(self):
        manifest = json.loads((data.MODULE / 'manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(96, len(manifest['examples']))
        self.assertEqual({(s,l,t) for s in data.TITLES for l in data.LANGUAGES for t in data.THEMES},
                         {(i['type'],i['language'],i['theme']) for i in manifest['examples']})
        used_shapes, used_edges = set(), set()
        for item in manifest['examples']:
            path = data.MODULE / item['path']
            self.assertEqual(path.read_bytes(), path.with_suffix('.xml').read_bytes())
            self.assertEqual(ROOT / 'samples' / item['language'] / 'data' / item['type'] /
                             item['theme'] / 'architecture.drawio', path.resolve())
            model = ET.parse(path).find('diagram/mxGraphModel'); check_graph(model)
            cells = nodes(model)
            for cell in cells.values():
                kind = cell.get('dataKind')
                if kind in shapes.SHAPES: used_shapes.add(kind)
                if cell.get('edge') == '1':
                    used_edges.add(kind)
                    self.assertIn(kind, shapes.EDGES)
                    for key in ('source', 'target'):
                        self.assertIn(cells[cell.get(key)].get('dataKind'), shapes.SHAPES)
                if kind in ('label', 'decoration'):
                    self.assertEqual('0', cell.get('connectable'))
                if cell.get('vertex') == '1' and cell.get('parent') != '1':
                    parent = cells[cell.get('parent')].find('mxGeometry')
                    geometry = cell.find('mxGeometry')
                    for pos, extent in (('x','width'),('y','height')):
                        self.assertGreaterEqual(float(geometry.get(pos, 0)), 0)
                        self.assertLessEqual(float(geometry.get(pos, 0)) + float(geometry.get(extent, 0)),
                                             float(parent.get(extent)), (item['type'], cell.get('id')))
        self.assertEqual(set(shapes.SHAPES), used_shapes)
        self.assertEqual(set(shapes.EDGES), used_edges)

    def test_relational_cardinalities_keys_and_star_grain(self):
        for language in data.LANGUAGES:
            cells=nodes(graph('relational-orders',language))
            expected={'customer-orders':('customer','order','one-zero-many'),
                      'order-lines':('order','line','one-many'),
                      'product-lines':('product','line','one-zero-many'),
                      'order-receipt':('order','receipt','one-zero-one')}
            for ident,contract in expected.items():
                self.assertEqual(contract,tuple(cells[ident].get(k) for k in ('source','target','dataKind')))
                self.assertIn('startArrow=ERmandOne;',cells[ident].get('style'))
            self.assertIn('endArrow=ERzeroToOne;',cells['order-receipt'].get('style'))
            self.assertIn('UNIQUE NOT NULL',cells['receipt-field-1'].get('value'))
            self.assertIn('PK (order_id, line_no)',cells['line-field-0'].get('value'))
            star=nodes(graph('dimensional-sales',language))
            for ident in ('date','product','customer','sales'):
                self.assertEqual('sales-domain',star[ident].get('parent'))
            for ident in ('date','product','customer'):
                edge=star[ident+'-sales'];self.assertEqual(ident,edge.get('source'));self.assertEqual('sales',edge.get('target'))
        self.assertIn('one posted sale line',nodes(graph('dimensional-sales'))['review-body'].get('value'))
        self.assertIn('business rule',nodes(graph('relational-orders'))['review-body'].get('value'))

    def test_etl_elt_cdc_and_streaming_contracts(self):
        def endpoints(slug):
            return {(c.get('source'),c.get('target'),c.get('dataKind')) for c in nodes(graph(slug)).values() if c.get('edge')=='1'}
        self.assertIn(('transform','quality','transform'),endpoints('batch-etl'))
        self.assertIn(('quality','load','approved'),endpoints('batch-etl'))
        self.assertIn(('load','raw','batch'),endpoints('warehouse-elt'))
        self.assertIn(('raw','transform','transform'),endpoints('warehouse-elt'))
        cdc=nodes(graph('change-data-capture'))
        self.assertEqual('checkpoint',cdc['offset'].get('dataKind'))
        self.assertIn('propagate deletes',cdc['writer-detail'].get('value'))
        self.assertIn('Snapshot then log',cdc['capture-name'].get('value'))
        stream=nodes(graph('streaming-windows'))
        self.assertIn(('watermark','window','control'),endpoints('streaming-windows'))
        self.assertIn(('window','late','rejected'),endpoints('streaming-windows'))
        self.assertIn('sink and recovery',stream['review-body'].get('value'))

    def test_governance_publication_and_replay_boundaries(self):
        quality=nodes(graph('quality-gates'));edges=[c for c in quality.values() if c.get('edge')=='1']
        inbound=[c for c in edges if c.get('target')=='accepted']
        self.assertEqual(1,len(inbound));self.assertEqual('check',inbound[0].get('source'))
        self.assertEqual('approved',inbound[0].get('dataKind'))
        self.assertFalse(any(c.get('source')=='reject' and c.get('target')=='accepted' for c in edges))
        lineage=nodes(graph('lineage-impact'))
        for ident,kind in [('job','lineage-job'),('run','lineage-run'),('input','lineage-dataset'),('output','lineage-dataset')]:self.assertEqual(kind,lineage[ident].get('dataKind'))
        recovery=nodes(graph('replay-recovery'))
        checkpoint=[c for c in recovery.values() if c.get('edge')=='1' and c.get('target')=='checkpoint']
        self.assertEqual(1,len(checkpoint));self.assertEqual('commit',checkpoint[0].get('source'))
        self.assertIn('No checkpoint advance',recovery['reject-detail'].get('value'))
        lake=nodes(graph('lakehouse-zones'))
        self.assertEqual('raw-scope',lake['raw'].get('parent'))
        self.assertEqual('curated-scope',lake['snapshot'].get('parent'))
        self.assertEqual('serving-scope',lake['engine'].get('parent'))
        self.assertIn('not a separate backup',lake['review-body'].get('value'))

    def test_generated_sources_are_reproducible(self):
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary); data.generate(destination)
            for path in destination.rglob('*'):
                if path.is_file():
                    self.assertEqual(path.read_bytes(), (ROOT / path.relative_to(destination)).read_bytes(), str(path))

    def test_previews_preserve_vector_labels_and_high_density(self):
        paths = list(ROOT.glob('samples/*/data/*/*/architecture.drawio'))
        self.assertEqual(96, len(paths))
        normalize = lambda text: ' '.join(text.split())
        for path in paths:
            with self.subTest(path=str(path)):
                width,_ = export_drawio.check_image(path.with_suffix('.png'), 'png')
                self.assertGreaterEqual(width, 3000)
                data.validate_signature_output(path, path.with_suffix('.png'), 'png')
                export_drawio.check_image(path.with_suffix('.svg'), 'svg')
                svg = ET.parse(path.with_suffix('.svg')).getroot()
                self.assertLessEqual(float(svg.get('viewBox').split()[2]), 1050)
                model = ET.parse(path).find('diagram/mxGraphModel')
                self.assertEqual(model.get('background'), svg.find("{http://www.w3.org/2000/svg}rect[@id='matios-background']").get('fill'))
                rendered = {e.get('data-cell-id'): normalize(' '.join(t.text or '' for t in e.iter('{http://www.w3.org/2000/svg}text'))) for e in svg.iter() if e.get('data-cell-id')}
                for cell in model.iter('mxCell'):
                    if cell.get('value'):
                        self.assertIn(normalize(cell.get('value')), rendered.get(cell.get('id'),''), cell.get('id'))
                self.assertGreaterEqual(min(float(e.get('font-size').removesuffix('px')) for e in svg.iter() if e.get('font-size')), 18)

    def test_gallery_matrix_and_local_links(self):
        paths = [*data.MODULE.rglob('*.md'), data.MODULE/'gallery.html',
                 *ROOT.glob('samples/*/data/README.md'), ROOT/'docs/modules/data-coverage.md', ROOT/'docs/modules/data-validation.md']
        for path in paths:
            for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"', path.read_text(encoding='utf-8')):
                link = next(s for s in pair if s).split('#')[0]
                if link and not link.startswith(('http:','https:','mailto:')):
                    self.assertTrue((path.parent/link).exists(), (path,link))
        html = (data.MODULE/'gallery.html').read_text(encoding='utf-8')
        self.assertEqual(96, html.count('<article '))
        for view in set(data.VIEWS.values()):
            self.assertEqual(24, html.count(f'data-view="{view}"'))

    def test_package_integrity_reproducibility_and_missing_asset_guard(self):
        shipped = ROOT/'dist/MATIOS_Data_preview.zip'
        self.assertEqual(hashlib.sha256(shipped.read_bytes()).hexdigest(), shipped.with_suffix('.zip.sha256').read_text().split()[0])
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            a = package_data.package(temp/'a.zip'); b = package_data.package(temp/'b.zip')
            self.assertEqual(a.read_bytes(), b.read_bytes()); self.assertEqual(a.read_bytes(), shipped.read_bytes())
            with zipfile.ZipFile(shipped) as archive:
                self.assertIsNone(archive.testzip())
                for name in archive.namelist():
                    self.assertNotIn('..',Path(name).parts); self.assertFalse(Path(name).is_absolute())
                    self.assertEqual(package_data.archive_bytes(ROOT/name), archive.read(name))
            missing = temp/'incomplete'; missing.mkdir()
            (missing/'manifest.json').write_bytes((data.MODULE/'manifest.json').read_bytes())
            a.write_bytes(b'preserve-existing-package')
            with self.assertRaisesRegex(RuntimeError,'Missing Data delivery asset'):
                package_data.package(a,module=missing)
            self.assertEqual(b'preserve-existing-package',a.read_bytes())


if __name__ == '__main__': unittest.main()
