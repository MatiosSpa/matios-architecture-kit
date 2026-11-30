"""AI palette, topology, rendering and independent delivery regressions."""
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
import build_ai as ai
import ai_shapes as shapes
import export_drawio
import package_ai
from validate import library, decode, check_graph


def nodes(graph):
    return {node.get("id"): node for node in graph.iter("mxCell") if node.get("id")}


def graph(slug, language="en", theme="light"):
    return ET.fromstring(ai.sample(slug, language, theme)).find("diagram/mxGraphModel")


class AITests(unittest.TestCase):
    def test_palette_translation_geometry_and_configuration(self):
        entries = library(ai.MODULE / "MATIOS_AI.xml")
        self.assertEqual(142, len(entries))
        self.assertEqual(142, len({entry['id'] for entry in entries}))
        config = json.loads((ai.MODULE / 'MATIOS_AI_Configuration.json').read_text(encoding='utf-8'))
        panel = config['libraries'][0]['entries'][0]
        self.assertEqual('matios-ai', panel['id'])
        self.assertEqual(entries, panel['libs'][0]['data'])
        for entry in entries:
            model = decode(entry)
            self.assertGreater(check_graph(model), 0)
            semantic = [c for c in model.iter('mxCell') if c.get('aiKind') in shapes.SHAPES or c.get('edge') == '1']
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
        manifest = json.loads((ai.MODULE / 'manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(96, len(manifest['examples']))
        self.assertEqual({(s,l,t) for s in ai.TITLES for l in ai.LANGUAGES for t in ai.THEMES},
                         {(i['type'],i['language'],i['theme']) for i in manifest['examples']})
        used_shapes, used_edges = set(), set()
        for item in manifest['examples']:
            path = ai.MODULE / item['path']
            self.assertEqual(path.read_bytes(), path.with_suffix('.xml').read_bytes())
            self.assertEqual(ROOT / 'samples' / item['language'] / 'ai' / item['type'] /
                             item['theme'] / 'architecture.drawio', path.resolve())
            model = ET.parse(path).find('diagram/mxGraphModel'); check_graph(model)
            cells = nodes(model)
            for cell in cells.values():
                kind = cell.get('aiKind')
                if kind in shapes.SHAPES: used_shapes.add(kind)
                if cell.get('edge') == '1':
                    used_edges.add(kind)
                    self.assertIn(kind, shapes.EDGES)
                    for key in ('source', 'target'):
                        self.assertIn(cells[cell.get(key)].get('aiKind'), shapes.SHAPES)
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

    def test_rag_scopes_and_ingestion_are_distinct(self):
        for language in ai.LANGUAGES:
            ingestion=nodes(graph('document-ingestion',language))
            self.assertFalse(any(c.get('aiKind')=='language-model' for c in ingestion.values()))
            self.assertEqual('embedding',ingestion['embed'].get('aiKind'))
            tenant=nodes(graph('tenant-rag',language))
            self.assertEqual('tenant-a',tenant['index'].get('parent'))
            self.assertEqual('tenant-a',tenant['retrieve'].get('parent'))
            edges=[c for c in tenant.values() if c.get('edge')=='1']
            self.assertTrue(any(c.get('source')=='acl' and c.get('target')=='retrieve' and c.get('aiKind')=='control' for c in edges))
            self.assertTrue(any(c.get('source')=='retrieve' and c.get('target')=='context' for c in edges))
            hybrid=nodes(graph('hybrid-rag',language))
            self.assertEqual('retrieved-scope',hybrid['vectors'].get('parent'))
            self.assertEqual('retrieved-scope',hybrid['keywords'].get('parent'))
        self.assertIn('not proof',nodes(graph('hybrid-rag'))['review-body'].get('value'))

    def test_action_authority_and_bounded_agent_contracts(self):
        for slug in ('tool-calling','supervised-agent','prompt-security'):
            cells=nodes(graph(slug)); edges=[c for c in cells.values() if c.get('edge')=='1']
            calls=[c for c in edges if c.get('target')=='executor' and c.get('aiKind')=='authorized-call']
            self.assertEqual(1,len(calls),slug)
            self.assertEqual('approval' if slug=='supervised-agent' else 'policy',calls[0].get('source'))
            self.assertFalse(any(c.get('source') in ('model','agent','planner') and c.get('target')=='executor' for c in edges))
        agent=nodes(graph('supervised-agent'))
        self.assertEqual('step-budget',agent['budget'].get('aiKind'))
        self.assertEqual('stop-condition',agent['stop'].get('aiKind'))
        self.assertIn('Maximum 5',agent['budget-name'].get('value'))
        team=nodes(graph('multi-agent'))
        self.assertEqual('team',team['research'].get('parent'))
        self.assertEqual('team',team['critic'].get('parent'))
        feedback=nodes(graph('production-feedback'))
        self.assertFalse(any(c.get('aiKind')=='training-job' for c in feedback.values()))
        lifecycle=nodes(graph('model-lifecycle'))
        self.assertEqual('document',lifecycle['dataset'].get('aiKind'))
        self.assertIn('Separate held-out',lifecycle['dataset-detail'].get('value'))

    def test_mcp_host_containment_and_primitive_contracts(self):
        for language in ai.LANGUAGES:
            cells=nodes(graph('mcp-integration',language))
            for ident in ('policy','client','context'):
                self.assertEqual('host',cells[ident].get('parent'))
            self.assertEqual('1',cells['server'].get('parent'))
            self.assertEqual(('client','server'),tuple(cells['mcp-request'].get(k) for k in ('source','target')))
            self.assertEqual(('server','client'),tuple(cells['mcp-response'].get(k) for k in ('source','target')))
            for ident in ('tool','resource','prompt'):
                self.assertEqual('mcp-'+ident,cells[ident].get('aiKind'))
            self.assertIn('2025-11-25',cells['review-body'].get('value'))
        cells=nodes(graph('mcp-integration'))
        self.assertIn('Application selects',cells['resource-detail'].get('value'))
        self.assertIn('User-selected',cells['prompt-detail'].get('value'))
        self.assertIn('Untrusted',cells['result-detail'].get('value'))

    def test_generated_sources_are_reproducible(self):
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary); ai.generate(destination)
            for path in destination.rglob('*'):
                if path.is_file():
                    self.assertEqual(path.read_bytes(), (ROOT / path.relative_to(destination)).read_bytes(), str(path))

    def test_previews_preserve_vector_labels_and_high_density(self):
        paths = list(ROOT.glob('samples/*/ai/*/*/architecture.drawio'))
        self.assertEqual(96, len(paths))
        normalize = lambda text: ' '.join(text.split())
        for path in paths:
            with self.subTest(path=str(path)):
                width,_ = export_drawio.check_image(path.with_suffix('.png'), 'png')
                self.assertGreaterEqual(width, 3000)
                ai.validate_signature_output(path, path.with_suffix('.png'), 'png')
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
        paths = [*ai.MODULE.rglob('*.md'), ai.MODULE/'gallery.html',
                 *ROOT.glob('samples/*/ai/README.md'), ROOT/'docs/modules/ai-coverage.md', ROOT/'docs/modules/ai-validation.md']
        for path in paths:
            for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"', path.read_text(encoding='utf-8')):
                link = next(s for s in pair if s).split('#')[0]
                if link and not link.startswith(('http:','https:','mailto:')):
                    self.assertTrue((path.parent/link).exists(), (path,link))
        html = (ai.MODULE/'gallery.html').read_text(encoding='utf-8')
        self.assertEqual(96, html.count('<article '))
        for view in set(ai.VIEWS.values()):
            self.assertEqual(24, html.count(f'data-view="{view}"'))

    def test_package_integrity_reproducibility_and_missing_asset_guard(self):
        shipped = ROOT/'dist/MATIOS_AI_preview.zip'
        self.assertEqual(hashlib.sha256(shipped.read_bytes()).hexdigest(), shipped.with_suffix('.zip.sha256').read_text().split()[0])
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            a = package_ai.package(temp/'a.zip'); b = package_ai.package(temp/'b.zip')
            self.assertEqual(a.read_bytes(), b.read_bytes()); self.assertEqual(a.read_bytes(), shipped.read_bytes())
            with zipfile.ZipFile(shipped) as archive:
                self.assertIsNone(archive.testzip())
                for name in archive.namelist():
                    self.assertNotIn('..',Path(name).parts); self.assertFalse(Path(name).is_absolute())
                    self.assertEqual(package_ai.archive_bytes(ROOT/name), archive.read(name))
            missing = temp/'incomplete'; missing.mkdir()
            (missing/'manifest.json').write_bytes((ai.MODULE/'manifest.json').read_bytes())
            a.write_bytes(b'preserve-existing-package')
            with self.assertRaisesRegex(RuntimeError,'Missing AI delivery asset'):
                package_ai.package(a,module=missing)
            self.assertEqual(b'preserve-existing-package',a.read_bytes())


if __name__ == '__main__': unittest.main()
