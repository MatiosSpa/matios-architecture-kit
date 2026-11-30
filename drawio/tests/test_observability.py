"""Observability palette, topology, rendering and independent delivery regressions."""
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
import build_observability as observability
import observability_shapes as shapes
import export_drawio
import package_observability
from validate import library, decode, check_graph


def nodes(graph):
    return {node.get("id"): node for node in graph.iter("mxCell") if node.get("id")}


def graph(slug, language="en", theme="light"):
    return ET.fromstring(observability.sample(slug, language, theme)).find("diagram/mxGraphModel")


class ObservabilityTests(unittest.TestCase):
    def test_palette_translation_geometry_and_configuration(self):
        entries = library(observability.MODULE / "MATIOS_Observability.xml")
        self.assertEqual(162, len(entries))
        self.assertEqual(162, len({entry['id'] for entry in entries}))
        config = json.loads((observability.MODULE / 'MATIOS_Observability_Configuration.json').read_text(encoding='utf-8'))
        panel = config['libraries'][0]['entries'][0]
        self.assertEqual('matios-observability', panel['id'])
        self.assertEqual(entries, panel['libs'][0]['data'])
        for entry in entries:
            model = decode(entry)
            self.assertGreater(check_graph(model), 0)
            semantic = [c for c in model.iter('mxCell') if c.get('observabilityKind') in shapes.SHAPES or c.get('edge') == '1']
            self.assertEqual(1, len(semantic), entry['id'])
            self.assertFalse(list(model.iter('image')))
            for cell in model.iter('mxCell'):
                self.assertNotIn('securityKind', cell.attrib)
                self.assertNotIn('dataKind', cell.attrib)
                self.assertNotIn('aiKind', cell.attrib)
                self.assertNotIn('umlKind', cell.attrib)
                self.assertNotIn('devopsKind', cell.attrib)
                self.assertNotIn('integrationKind', cell.attrib)
                self.assertNotIn('image=', cell.get('style', ''))
            for cell in model.iter('object'):
                self.assertEqual(cell.get('label_en'), cell.get('label'))
                self.assertTrue(all(cell.get(k) for k in ('label_es', 'label_pt', 'label_pt-br')))

    def test_full_matrix_and_palette_coverage_with_valid_endpoints(self):
        manifest = json.loads((observability.MODULE / 'manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(96, len(manifest['examples']))
        self.assertEqual({(s,l,t) for s in observability.TITLES for l in observability.LANGUAGES for t in observability.THEMES},
                         {(i['type'],i['language'],i['theme']) for i in manifest['examples']})
        used_shapes, used_edges = set(), set()
        for item in manifest['examples']:
            path = observability.MODULE / item['path']
            self.assertEqual(path.read_bytes(), path.with_suffix('.xml').read_bytes())
            self.assertEqual(ROOT / 'samples' / item['language'] / 'observability' / item['type'] /
                             item['theme'] / 'architecture.drawio', path.resolve())
            model = ET.parse(path).find('diagram/mxGraphModel'); check_graph(model)
            self.assertEqual('none',model.get('adaptiveColors'))
            cells = nodes(model)
            for cell in cells.values():
                kind = cell.get('observabilityKind')
                if kind in shapes.SHAPES: used_shapes.add(kind)
                if cell.get('edge') == '1':
                    used_edges.add(kind)
                    self.assertIn(kind, shapes.EDGES)
                    for key in ('source', 'target'):
                        self.assertIn(cells[cell.get(key)].get('observabilityKind'), shapes.SHAPES)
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

    def test_instrumentation_preserves_population_and_correlation_boundaries(self):
        cells=nodes(graph('trace-context'))
        self.assertIn('not authorization',cells['context-detail'].get('value'))
        self.assertEqual('boundary',cells['context'].get('parent'))
        cells=nodes(graph('metric-histograms'))
        self.assertIn('Never average',cells['rule-detail'].get('value'))
        self.assertIn('no user IDs',cells['labels-detail'].get('value'))
        cells=nodes(graph('synthetic-probes'))
        self.assertIn('separate',cells['view-detail'].get('value'))
        self.assertIn('not a success',cells['heartbeat-detail'].get('value'))

    def test_pipeline_minimization_precedes_persistence_and_identity_controls_routing(self):
        def routes(slug):
            return {(c.get('source'),c.get('target')) for c in nodes(graph(slug)).values() if c.get('edge')=='1'}
        self.assertTrue({('receiver','redact'),('redact','process'),('process','exporter')} <= routes('collector-pipeline'))
        self.assertNotIn(('receiver','store'),routes('collector-pipeline'))
        self.assertTrue({('identity','authorize'),('authorize','quota'),('quota','router'),('router','store')} <= routes('tenant-isolation'))
        cells=nodes(graph('tenant-isolation'))
        self.assertEqual('tenant',cells['store'].get('parent'))
        self.assertEqual('tenant',cells['query'].get('parent'))
        self.assertIn('not body labels',cells['identity-detail'].get('value'))
        cells=nodes(graph('structured-logs'))
        self.assertIn('before durable storage',cells['redact-detail'].get('value'))

    def test_sampling_and_retry_expose_loss_and_bias(self):
        cells=nodes(graph('tail-sampling'))
        routes={(c.get('source'),c.get('target'),c.get('observabilityKind')) for c in cells.values() if c.get('edge')=='1'}
        self.assertIn(('router','buffer','process'),routes)
        self.assertIn(('buffer','loss','reject'),routes)
        self.assertIn(('sampler','loss','reject'),routes)
        self.assertIn('one decision owner',cells['router-detail'].get('value'))
        self.assertIn('Not an unbiased SLI',cells['store-detail'].get('value'))
        cells=nodes(graph('resilient-export'))
        self.assertIn('Loss remains possible',cells['loss-detail'].get('value'))
        self.assertIn('Duplicates may',cells['view-detail'].get('value'))
        self.assertIn('maximum elapsed',cells['retry-detail'].get('value'))

    def test_slo_denominators_and_burn_window_logic(self):
        cells=nodes(graph('availability-slo'))
        self.assertIn('Zero denominator is undefined',cells['sli-detail'].get('value'))
        self.assertIn('Never synthesize',cells['missing-detail'].get('value'))
        self.assertEqual('population',cells['sli'].get('parent'))
        cells=nodes(graph('latency-slo'))
        self.assertIn('includes equality',cells['rule-detail'].get('value'))
        self.assertIn('p95 is not',cells['view-detail'].get('value'))
        cells=nodes(graph('burn-rate-alerts'))
        self.assertIn('0.001',cells['slo-detail'].get('value'))
        for ident,threshold in [('fast','14.4x'),('slow','6x')]:
            self.assertIn(threshold,cells[ident+'-name'].get('value'))
            self.assertIn('AND within',cells[ident+'-detail'].get('value'))
        self.assertIn('OR across pairs',cells['router-detail'].get('value'))
        self.assertIn('not zero errors',cells['missing-detail'].get('value'))

    def test_alerts_do_not_authorize_actions_or_prove_recovery(self):
        cells=nodes(graph('alert-routing'))
        self.assertIn('expiry',cells['silence-detail'].get('value'))
        self.assertIn('does not resolve',cells['audit-detail'].get('value'))
        self.assertIn('not resolved',cells['incident-detail'].get('value'))
        cells=nodes(graph('incident-response'))
        routes={(c.get('source'),c.get('target')) for c in cells.values() if c.get('edge')=='1'}
        self.assertIn(('approval','mitigation'),routes)
        self.assertNotIn(('oncall','mitigation'),routes)
        self.assertIn(('mitigation','verify'),routes)
        self.assertIn(('verify','timeline'),routes)
        self.assertEqual('response',cells['mitigation'].get('parent'))
        cells=nodes(graph('telemetry-health'))
        self.assertIn('independent',cells['probe-name'].get('value'))
        self.assertIn('Do not infer service health',cells['alert-detail'].get('value'))

    def test_recovery_and_expiry_require_evidence(self):
        cells=nodes(graph('recovery-verification'))
        self.assertEqual('isolated',cells['restore'].get('parent'))
        self.assertEqual('isolated',cells['fence'].get('parent'))
        self.assertIn('not measured results',cells['targets-detail'].get('value'))
        self.assertIn('Compare actual',cells['measure-detail'].get('value'))
        self.assertIn('does not authorize live failover',cells['review-body'].get('value'))
        cells=nodes(graph('retention-governance'))
        routes={(c.get('source'),c.get('target')) for c in cells.values() if c.get('edge')=='1'}
        self.assertIn(('hold','expire'),routes)
        self.assertIn(('expire','audit'),routes)
        self.assertIn('not guaranteed anonymity',cells['minimize-detail'].get('value'))
        self.assertIn('does not prove physical deletion',cells['review-body'].get('value'))

    def test_generated_sources_are_reproducible(self):
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary); observability.generate(destination)
            for path in destination.rglob('*'):
                if path.is_file():
                    self.assertEqual(path.read_bytes(), (ROOT / path.relative_to(destination)).read_bytes(), str(path))

    def test_previews_preserve_vector_labels_and_high_density(self):
        paths = list(ROOT.glob('samples/*/observability/*/*/architecture.drawio'))
        self.assertEqual(96, len(paths))
        normalize = lambda text: ' '.join(text.split())
        for path in paths:
            with self.subTest(path=str(path)):
                width,_ = export_drawio.check_image(path.with_suffix('.png'), 'png')
                self.assertGreaterEqual(width, 3000)
                observability.validate_signature_output(path, path.with_suffix('.png'), 'png')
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
        paths = [*observability.MODULE.rglob('*.md'), observability.MODULE/'gallery.html',
                 *ROOT.glob('samples/*/observability/README.md'), ROOT/'docs/modules/observability-coverage.md', ROOT/'docs/modules/observability-validation.md']
        for path in paths:
            for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"', path.read_text(encoding='utf-8')):
                link = next(s for s in pair if s).split('#')[0]
                if link and not link.startswith(('http:','https:','mailto:')):
                    self.assertTrue((path.parent/link).exists(), (path,link))
        html = (observability.MODULE/'gallery.html').read_text(encoding='utf-8')
        self.assertEqual(96, html.count('<article '))
        for view in set(observability.VIEWS.values()):
            self.assertEqual(24, html.count(f'data-view="{view}"'))

    def test_package_integrity_reproducibility_and_missing_asset_guard(self):
        shipped = ROOT/'dist/MATIOS_Observability_preview.zip'
        self.assertEqual(hashlib.sha256(shipped.read_bytes()).hexdigest(), shipped.with_suffix('.zip.sha256').read_text().split()[0])
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            a = package_observability.package(temp/'a.zip'); b = package_observability.package(temp/'b.zip')
            self.assertEqual(a.read_bytes(), b.read_bytes()); self.assertEqual(a.read_bytes(), shipped.read_bytes())
            with zipfile.ZipFile(shipped) as archive:
                self.assertIsNone(archive.testzip())
                for name in archive.namelist():
                    self.assertNotIn('..',Path(name).parts); self.assertFalse(Path(name).is_absolute())
                    self.assertEqual(package_observability.archive_bytes(ROOT/name), archive.read(name))
            missing = temp/'incomplete'; missing.mkdir()
            (missing/'manifest.json').write_bytes((observability.MODULE/'manifest.json').read_bytes())
            a.write_bytes(b'preserve-existing-package')
            with self.assertRaisesRegex(RuntimeError,'Missing Observability delivery asset'):
                package_observability.package(a,module=missing)
            self.assertEqual(b'preserve-existing-package',a.read_bytes())


if __name__ == '__main__': unittest.main()
