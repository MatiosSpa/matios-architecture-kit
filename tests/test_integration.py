"""Integration palette, topology, rendering and independent delivery regressions."""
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
import build_integration as integration
import integration_shapes as shapes
import export_drawio
import package_integration
from validate import library, decode, check_graph


def nodes(graph):
    return {node.get("id"): node for node in graph.iter("mxCell") if node.get("id")}


def graph(slug, language="en", theme="light"):
    return ET.fromstring(integration.sample(slug, language, theme)).find("diagram/mxGraphModel")


class IntegrationTests(unittest.TestCase):
    def test_palette_translation_geometry_and_configuration(self):
        entries = library(integration.MODULE / "MATIOS_Integration.xml")
        self.assertEqual(178, len(entries))
        self.assertEqual(178, len({entry['id'] for entry in entries}))
        config = json.loads((integration.MODULE / 'MATIOS_Integration_Configuration.json').read_text(encoding='utf-8'))
        panel = config['libraries'][0]['entries'][0]
        self.assertEqual('matios-integration', panel['id'])
        self.assertEqual(entries, panel['libs'][0]['data'])
        for entry in entries:
            model = decode(entry)
            self.assertGreater(check_graph(model), 0)
            semantic = [c for c in model.iter('mxCell') if c.get('integrationKind') in shapes.SHAPES or c.get('edge') == '1']
            self.assertEqual(1, len(semantic), entry['id'])
            self.assertFalse(list(model.iter('image')))
            for cell in model.iter('mxCell'):
                self.assertNotIn('securityKind', cell.attrib)
                self.assertNotIn('dataKind', cell.attrib)
                self.assertNotIn('aiKind', cell.attrib)
                self.assertNotIn('umlKind', cell.attrib)
                self.assertNotIn('devopsKind', cell.attrib)
                self.assertNotIn('image=', cell.get('style', ''))
            for cell in model.iter('object'):
                self.assertEqual(cell.get('label_en'), cell.get('label'))
                self.assertTrue(all(cell.get(k) for k in ('label_es', 'label_pt', 'label_pt-br')))

    def test_full_matrix_and_palette_coverage_with_valid_endpoints(self):
        manifest = json.loads((integration.MODULE / 'manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(96, len(manifest['examples']))
        self.assertEqual({(s,l,t) for s in integration.TITLES for l in integration.LANGUAGES for t in integration.THEMES},
                         {(i['type'],i['language'],i['theme']) for i in manifest['examples']})
        used_shapes, used_edges = set(), set()
        for item in manifest['examples']:
            path = integration.MODULE / item['path']
            self.assertEqual(path.read_bytes(), path.with_suffix('.xml').read_bytes())
            self.assertEqual(ROOT / 'samples' / item['language'] / 'integration' / item['type'] /
                             item['theme'] / 'architecture.drawio', path.resolve())
            model = ET.parse(path).find('diagram/mxGraphModel'); check_graph(model)
            self.assertEqual('none',model.get('adaptiveColors'))
            cells = nodes(model)
            for cell in cells.values():
                kind = cell.get('integrationKind')
                if kind in shapes.SHAPES: used_shapes.add(kind)
                if cell.get('edge') == '1':
                    used_edges.add(kind)
                    self.assertIn(kind, shapes.EDGES)
                    for key in ('source', 'target'):
                        self.assertIn(cells[cell.get(key)].get('integrationKind'), shapes.SHAPES)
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

    def test_webhook_verification_precedes_durable_acceptance(self):
        cells=nodes(graph('verified-webhook'))
        edges={(c.get('source'),c.get('target')) for c in cells.values() if c.get('edge')=='1'}
        for pair in [('edge','signature'),('signature','replay'),('replay','inbox'),
                     ('inbox','receipt'),('inbox','worker'),('worker','result')]:
            self.assertIn(pair,edges)
        self.assertNotIn(('edge','inbox'),edges)
        self.assertNotIn(('sender','worker'),edges)
        self.assertIn('not business success',cells['result-detail'].get('value'))
        self.assertEqual('verified',cells['signature'].get('parent'))
        self.assertEqual('verified',cells['replay'].get('parent'))

    def test_routing_fanout_and_competing_delivery_have_distinct_contracts(self):
        cells=nodes(graph('content-based-routing'))
        self.assertIn('exactly one',cells['router-name'].get('value'))
        routes={(c.get('source'),c.get('target'),c.get('integrationKind')) for c in cells.values() if c.get('edge')=='1'}
        self.assertIn(('router','invalid','reject'),routes)
        cells=nodes(graph('pubsub-fanout'))
        routes={(c.get('source'),c.get('target'),c.get('integrationKind')) for c in cells.values() if c.get('edge')=='1'}
        for sub,consumer in [('sub-a','consumer-a'),('sub-b','consumer-b')]:
            self.assertIn(('topic',sub,'deliver'),routes)
            self.assertIn((consumer,sub,'ack'),routes)
        self.assertNotIn(('consumer-a','sub-b','ack'),routes)
        cells=nodes(graph('competing-consumers'))
        self.assertIn('one worker',cells['queue-name'].get('value'))
        acknowledgements={(c.get('source'),c.get('target')) for c in cells.values() if c.get('integrationKind')=='ack'}
        self.assertEqual({('commit-a','queue'),('commit-b','queue')},acknowledgements)
        cells=nodes(graph('split-aggregate'))
        self.assertIn('distinct IDs',cells['complete-detail'].get('value'))
        self.assertIn('missing-item',cells['deadline-detail'].get('value'))

    def test_outbox_and_inbox_keep_atomicity_local(self):
        cells=nodes(graph('transactional-outbox'))
        self.assertEqual('atomic-write',cells['business'].get('parent'))
        self.assertEqual('atomic-write',cells['outbox'].get('parent'))
        self.assertEqual('1',cells['broker'].get('parent'))
        self.assertEqual('1',cells['relay'].get('parent'))
        routes={(c.get('source'),c.get('target'),c.get('integrationKind')) for c in cells.values() if c.get('edge')=='1'}
        self.assertIn(('broker','relay','confirm'),routes)
        self.assertIn(('relay','checkpoint','write'),routes)
        self.assertIn('only after broker confirm',cells['checkpoint-detail'].get('value'))
        self.assertIn('Duplicates remain possible',cells['consumer-detail'].get('value'))
        cells=nodes(graph('idempotent-inbox'))
        self.assertEqual('atomic-effect',cells['inbox'].get('parent'))
        self.assertEqual('atomic-effect',cells['effect'].get('parent'))
        self.assertIn('Only for a new',cells['effect-detail'].get('value'))
        self.assertIn('before commit',cells['receipt-detail'].get('value'))

    def test_retry_and_compensation_preserve_failure_outcomes(self):
        cells=nodes(graph('bounded-retry-dlq'))
        routes={(c.get('source'),c.get('target'),c.get('integrationKind')) for c in cells.values() if c.get('edge')=='1'}
        self.assertIn(('classify','retry','retry'),routes)
        self.assertIn(('classify','dead','reject'),routes)
        self.assertIn(('operator','gate','control'),routes)
        self.assertNotIn(('dead','queue','retry'),routes)
        self.assertIn('preserved identity',cells['gate-name'].get('value'))
        cells=nodes(graph('saga-orchestration'))
        routes={(c.get('source'),c.get('target'),c.get('integrationKind')) for c in cells.values() if c.get('edge')=='1'}
        for route in [('billing','coordinator','reject'),('coordinator','compensate','compensate'),
                      ('compensate','inventory','compensate'),('inventory','compensate','response'),
                      ('compensate','manual','reject')]:
            self.assertIn(route,routes)
        self.assertIn('Pending until compensation confirmed',cells['result-detail'].get('value'))
        self.assertEqual('saga-scope',cells['participants'].get('integrationKind'))

    def test_payload_access_and_circuit_probes_are_bounded(self):
        cells=nodes(graph('claim-check-retention'))
        routes={(c.get('source'),c.get('target'),c.get('integrationKind')) for c in cells.values() if c.get('edge')=='1'}
        for route in [('source','store','write'),('store','claim','reference'),
                      ('claim','broker','publish'),('consumer','policy','request'),
                      ('consumer','store','read'),('store','consumer','response'),
                      ('checkpoint','retention','event')]:
            self.assertIn(route,routes)
        self.assertIn('not an access token',cells['broker-detail'].get('value'))
        self.assertIn('holds',cells['retention-detail'].get('value'))
        cells=nodes(graph('circuit-breaker'))
        self.assertIn('Half-open permits only',cells['probe-detail'].get('value'))
        self.assertIn('Never fabricate',cells['fallback-detail'].get('value'))
        self.assertFalse(any(c.get('integrationKind')=='retry' for c in cells.values()))

    def test_generated_sources_are_reproducible(self):
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary); integration.generate(destination)
            for path in destination.rglob('*'):
                if path.is_file():
                    self.assertEqual(path.read_bytes(), (ROOT / path.relative_to(destination)).read_bytes(), str(path))

    def test_previews_preserve_vector_labels_and_high_density(self):
        paths = list(ROOT.glob('samples/*/integration/*/*/architecture.drawio'))
        self.assertEqual(96, len(paths))
        normalize = lambda text: ' '.join(text.split())
        for path in paths:
            with self.subTest(path=str(path)):
                width,_ = export_drawio.check_image(path.with_suffix('.png'), 'png')
                self.assertGreaterEqual(width, 3000)
                integration.validate_signature_output(path, path.with_suffix('.png'), 'png')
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
        paths = [*integration.MODULE.rglob('*.md'), integration.MODULE/'gallery.html',
                 *ROOT.glob('samples/*/integration/README.md'), ROOT/'docs/modules/integration-coverage.md', ROOT/'docs/modules/integration-validation.md']
        for path in paths:
            for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"', path.read_text(encoding='utf-8')):
                link = next(s for s in pair if s).split('#')[0]
                if link and not link.startswith(('http:','https:','mailto:')):
                    self.assertTrue((path.parent/link).exists(), (path,link))
        html = (integration.MODULE/'gallery.html').read_text(encoding='utf-8')
        self.assertEqual(96, html.count('<article '))
        for view in set(integration.VIEWS.values()):
            self.assertEqual(24, html.count(f'data-view="{view}"'))

    def test_package_integrity_reproducibility_and_missing_asset_guard(self):
        shipped = ROOT/'dist/MATIOS_Integration_preview.zip'
        self.assertEqual(hashlib.sha256(shipped.read_bytes()).hexdigest(), shipped.with_suffix('.zip.sha256').read_text().split()[0])
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            a = package_integration.package(temp/'a.zip'); b = package_integration.package(temp/'b.zip')
            self.assertEqual(a.read_bytes(), b.read_bytes()); self.assertEqual(a.read_bytes(), shipped.read_bytes())
            with zipfile.ZipFile(shipped) as archive:
                self.assertIsNone(archive.testzip())
                for name in archive.namelist():
                    self.assertNotIn('..',Path(name).parts); self.assertFalse(Path(name).is_absolute())
                    self.assertEqual(package_integration.archive_bytes(ROOT/name), archive.read(name))
            missing = temp/'incomplete'; missing.mkdir()
            (missing/'manifest.json').write_bytes((integration.MODULE/'manifest.json').read_bytes())
            a.write_bytes(b'preserve-existing-package')
            with self.assertRaisesRegex(RuntimeError,'Missing Integration delivery asset'):
                package_integration.package(a,module=missing)
            self.assertEqual(b'preserve-existing-package',a.read_bytes())


if __name__ == '__main__': unittest.main()
