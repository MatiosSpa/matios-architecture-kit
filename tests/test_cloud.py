"""Cloud palette, topology, rendering and independent delivery regressions."""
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
import build_cloud as cloud
import cloud_shapes as shapes
import export_drawio
import package_cloud
from validate import library, decode, check_graph


def nodes(graph):
    return {node.get("id"): node for node in graph.iter("mxCell") if node.get("id")}


def graph(slug, language="en", theme="light"):
    return ET.fromstring(cloud.sample(slug, language, theme)).find("diagram/mxGraphModel")


class CloudTests(unittest.TestCase):
    def test_palette_translation_geometry_and_configuration(self):
        entries = library(cloud.MODULE / "MATIOS_Cloud.xml")
        self.assertEqual(126, len(entries))
        self.assertEqual(126, len({entry['id'] for entry in entries}))
        config = json.loads((cloud.MODULE / 'MATIOS_Cloud_Configuration.json').read_text(encoding='utf-8'))
        panel = config['libraries'][0]['entries'][0]
        self.assertEqual('matios-cloud', panel['id'])
        self.assertEqual(entries, panel['libs'][0]['data'])
        for entry in entries:
            model = decode(entry)
            self.assertGreater(check_graph(model), 0)
            semantic = [c for c in model.iter('mxCell') if c.get('cloudKind') in shapes.SHAPES or c.get('edge') == '1']
            self.assertEqual(1, len(semantic), entry['id'])
            self.assertFalse(list(model.iter('image')))
            for cell in model.iter('mxCell'):
                self.assertNotIn('securityKind', cell.attrib)
                self.assertNotIn('umlKind', cell.attrib)
                self.assertNotIn('image=', cell.get('style', ''))
            for cell in model.iter('object'):
                self.assertEqual(cell.get('label_en'), cell.get('label'))
                self.assertTrue(all(cell.get(k) for k in ('label_es', 'label_pt', 'label_pt-br')))

    def test_full_matrix_and_palette_coverage_with_valid_endpoints(self):
        manifest = json.loads((cloud.MODULE / 'manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(96, len(manifest['examples']))
        self.assertEqual({(s,l,t) for s in cloud.TITLES for l in cloud.LANGUAGES for t in cloud.THEMES},
                         {(i['type'],i['language'],i['theme']) for i in manifest['examples']})
        used_shapes, used_edges = set(), set()
        for item in manifest['examples']:
            path = cloud.MODULE / item['path']
            self.assertEqual(path.read_bytes(), path.with_suffix('.xml').read_bytes())
            self.assertEqual(ROOT / 'samples' / item['language'] / 'cloud' / item['type'] /
                             item['theme'] / 'architecture.drawio', path.resolve())
            model = ET.parse(path).find('diagram/mxGraphModel'); check_graph(model)
            cells = nodes(model)
            for cell in cells.values():
                kind = cell.get('cloudKind')
                if kind in shapes.SHAPES: used_shapes.add(kind)
                if cell.get('edge') == '1':
                    used_edges.add(kind)
                    self.assertIn(kind, shapes.EDGES)
                    for key in ('source', 'target'):
                        self.assertIn(cells[cell.get(key)].get('cloudKind'), shapes.SHAPES)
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

    def test_native_containment_and_single_writer_routing(self):
        for language in cloud.LANGUAGES:
            cells = nodes(graph('multi-zone-web', language))
            self.assertEqual('region-a', cells['zone-a'].get('parent'))
            self.assertEqual('region-a', cells['zone-b'].get('parent'))
            self.assertEqual('zone-a', cells['app-a'].get('parent'))
            self.assertEqual('zone-b', cells['app-b'].get('parent'))
            for edge in ('write-a','write-b'):
                self.assertEqual('db-a', cells[edge].get('target'))
            self.assertEqual(('db-a','db-b'), tuple(cells['sync'].get(k) for k in ('source','target')))
            self.assertEqual('replication', cells['sync'].get('cloudKind'))
            self.assertIsNotNone(cells['route-a'].find('mxGeometry/Array[@as="points"]'))

    def test_events_scaling_and_recovery_keep_distinct_contracts(self):
        events = nodes(graph('event-processing'))
        self.assertEqual(('queue','dlq'), tuple(events['redrive'].get(k) for k in ('source','target')))
        self.assertIn('Idempotent', events['worker-name'].get('value'))
        self.assertIn('Bounded', events['dlq-detail'].get('value'))
        scale = nodes(graph('vm-autoscale'))
        self.assertEqual('vm-a', scale['scaling-policy'].get('target'))
        self.assertEqual('vm-b', scale['scaling-b'].get('target'))
        dr = nodes(graph('multi-region-dr'))
        self.assertEqual('failover', dr['standby-route'].get('cloudKind'))
        self.assertIn('Async', dr['standby-db-detail'].get('value'))
        self.assertEqual('replication', dr['regional-replication'].get('cloudKind'))
        backup = nodes(graph('backup-restore'))
        self.assertEqual('backup', backup['flow-1'].get('cloudKind'))
        self.assertEqual('backup', backup['flow-2'].get('cloudKind'))
        self.assertIn('RPO / RTO', backup['restore-test-detail'].get('value'))

    def test_network_and_storage_constraints_are_explicit(self):
        hybrid = nodes(graph('hybrid-connectivity'))
        self.assertEqual('172.20.0.0/16', hybrid['local-router-detail'].get('value'))
        self.assertEqual('10.40.0.0/16', hybrid['cloud-router-detail'].get('value'))
        self.assertIn('not imply encrypted', hybrid['dedicated-detail'].get('value'))
        self.assertEqual('failover', hybrid['backup-cloud'].get('cloudKind'))
        private = nodes(graph('private-service'))
        self.assertEqual('Public access disabled', private['objects-detail'].get('value'))
        self.assertEqual('private-link', private['private-data'].get('cloudKind'))
        storage = nodes(graph('storage-tiers'))
        self.assertEqual('attachment', storage['storage-0'].get('cloudKind'))
        self.assertEqual('request', storage['storage-2'].get('cloudKind'))
        self.assertEqual('control', storage['lifecycle'].get('cloudKind'))

    def test_generated_sources_are_reproducible(self):
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary); cloud.generate(destination)
            for path in destination.rglob('*'):
                if path.is_file():
                    self.assertEqual(path.read_bytes(), (ROOT / path.relative_to(destination)).read_bytes(), str(path))

    def test_previews_preserve_vector_labels_and_high_density(self):
        paths = list(ROOT.glob('samples/*/cloud/*/*/architecture.drawio'))
        self.assertEqual(96, len(paths))
        normalize = lambda text: ' '.join(text.split())
        for path in paths:
            with self.subTest(path=str(path)):
                width,_ = export_drawio.check_image(path.with_suffix('.png'), 'png')
                self.assertGreaterEqual(width, 3000)
                cloud.validate_signature_output(path, path.with_suffix('.png'), 'png')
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
        paths = [*cloud.MODULE.rglob('*.md'), cloud.MODULE/'gallery.html',
                 *ROOT.glob('samples/*/cloud/README.md'), ROOT/'docs/modules/cloud-coverage.md', ROOT/'docs/modules/cloud-validation.md']
        for path in paths:
            for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"', path.read_text(encoding='utf-8')):
                link = next(s for s in pair if s).split('#')[0]
                if link and not link.startswith(('http:','https:','mailto:')):
                    self.assertTrue((path.parent/link).exists(), (path,link))
        html = (cloud.MODULE/'gallery.html').read_text(encoding='utf-8')
        self.assertEqual(96, html.count('<article '))
        for view in set(cloud.VIEWS.values()):
            self.assertEqual(24, html.count(f'data-view="{view}"'))

    def test_package_integrity_reproducibility_and_missing_asset_guard(self):
        shipped = ROOT/'dist/MATIOS_Cloud_preview.zip'
        self.assertEqual(hashlib.sha256(shipped.read_bytes()).hexdigest(), shipped.with_suffix('.zip.sha256').read_text().split()[0])
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            a = package_cloud.package(temp/'a.zip'); b = package_cloud.package(temp/'b.zip')
            self.assertEqual(a.read_bytes(), b.read_bytes()); self.assertEqual(a.read_bytes(), shipped.read_bytes())
            with zipfile.ZipFile(shipped) as archive:
                self.assertIsNone(archive.testzip())
                for name in archive.namelist():
                    self.assertNotIn('..',Path(name).parts); self.assertFalse(Path(name).is_absolute())
                    self.assertEqual(package_cloud.archive_bytes(ROOT/name), archive.read(name))
            missing = temp/'incomplete'; missing.mkdir()
            (missing/'manifest.json').write_bytes((cloud.MODULE/'manifest.json').read_bytes())
            a.write_bytes(b'preserve-existing-package')
            with self.assertRaisesRegex(RuntimeError,'Missing Cloud delivery asset'):
                package_cloud.package(a,module=missing)
            self.assertEqual(b'preserve-existing-package',a.read_bytes())


if __name__ == '__main__': unittest.main()
