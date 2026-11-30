"""DevOps palette, topology, rendering and independent delivery regressions."""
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
import build_devops as devops
import devops_shapes as shapes
import export_drawio
import package_devops
from validate import library, decode, check_graph


def nodes(graph):
    return {node.get("id"): node for node in graph.iter("mxCell") if node.get("id")}


def graph(slug, language="en", theme="light"):
    return ET.fromstring(devops.sample(slug, language, theme)).find("diagram/mxGraphModel")


class DevOpsTests(unittest.TestCase):
    def test_palette_translation_geometry_and_configuration(self):
        entries = library(devops.MODULE / "MATIOS_DevOps.xml")
        self.assertEqual(148, len(entries))
        self.assertEqual(148, len({entry['id'] for entry in entries}))
        config = json.loads((devops.MODULE / 'MATIOS_DevOps_Configuration.json').read_text(encoding='utf-8'))
        panel = config['libraries'][0]['entries'][0]
        self.assertEqual('matios-devops', panel['id'])
        self.assertEqual(entries, panel['libs'][0]['data'])
        for entry in entries:
            model = decode(entry)
            self.assertGreater(check_graph(model), 0)
            semantic = [c for c in model.iter('mxCell') if c.get('devopsKind') in shapes.SHAPES or c.get('edge') == '1']
            self.assertEqual(1, len(semantic), entry['id'])
            self.assertFalse(list(model.iter('image')))
            for cell in model.iter('mxCell'):
                self.assertNotIn('securityKind', cell.attrib)
                self.assertNotIn('dataKind', cell.attrib)
                self.assertNotIn('aiKind', cell.attrib)
                self.assertNotIn('umlKind', cell.attrib)
                self.assertNotIn('image=', cell.get('style', ''))
            for cell in model.iter('object'):
                self.assertEqual(cell.get('label_en'), cell.get('label'))
                self.assertTrue(all(cell.get(k) for k in ('label_es', 'label_pt', 'label_pt-br')))

    def test_full_matrix_and_palette_coverage_with_valid_endpoints(self):
        manifest = json.loads((devops.MODULE / 'manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(96, len(manifest['examples']))
        self.assertEqual({(s,l,t) for s in devops.TITLES for l in devops.LANGUAGES for t in devops.THEMES},
                         {(i['type'],i['language'],i['theme']) for i in manifest['examples']})
        used_shapes, used_edges = set(), set()
        for item in manifest['examples']:
            path = devops.MODULE / item['path']
            self.assertEqual(path.read_bytes(), path.with_suffix('.xml').read_bytes())
            self.assertEqual(ROOT / 'samples' / item['language'] / 'devops' / item['type'] /
                             item['theme'] / 'architecture.drawio', path.resolve())
            model = ET.parse(path).find('diagram/mxGraphModel'); check_graph(model)
            self.assertEqual('none',model.get('adaptiveColors'))
            cells = nodes(model)
            for cell in cells.values():
                kind = cell.get('devopsKind')
                if kind in shapes.SHAPES: used_shapes.add(kind)
                if cell.get('edge') == '1':
                    used_edges.add(kind)
                    self.assertIn(kind, shapes.EDGES)
                    for key in ('source', 'target'):
                        self.assertIn(cells[cell.get(key)].get('devopsKind'), shapes.SHAPES)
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

    def test_untrusted_ci_and_artifact_identity_have_separate_boundaries(self):
        cells = nodes(graph('untrusted-ci'))
        self.assertEqual('untrusted', cells['sandbox'].get('parent'))
        self.assertEqual('untrusted', cells['tests'].get('parent'))
        self.assertIn('No production secrets', cells['sandbox-detail'].get('value'))
        self.assertFalse(any(c.get('devopsKind') in ('credential','deployer') for c in cells.values()))
        cells = nodes(graph('artifact-attestation'))
        edges = {(c.get('source'),c.get('target'),c.get('devopsKind')) for c in cells.values() if c.get('edge')=='1'}
        self.assertIn(('artifact','verify','artifact'),edges)
        self.assertIn(('signer','verify','evidence'),edges)
        self.assertIn(('verify','registry','approved'),edges)
        self.assertIn(('verify','blocked','rejected'),edges)
        self.assertNotIn(('artifact','registry','artifact'),edges)

    def test_gitops_and_progressive_delivery_distinguish_control_and_traffic(self):
        cells = nodes(graph('gitops-reconciliation'))
        edges = {(c.get('source'),c.get('target'),c.get('devopsKind')) for c in cells.values() if c.get('edge')=='1'}
        self.assertIn(('controller','desired','read'),edges)
        self.assertIn(('controller','runtime','reconcile'),edges)
        self.assertIn(('runtime','drift','evidence'),edges)
        self.assertIn(('drift','controller','evidence'),edges)
        self.assertIn(('review','desired','commit'),edges)
        cells = nodes(graph('canary-analysis'))
        traffic = [c for c in cells.values() if c.get('devopsKind')=='traffic']
        self.assertEqual({('stable','90%'),('canary','10%')}, {(c.get('target'),c.get('value')) for c in traffic})
        self.assertEqual(100,sum(int(c.get('value').strip('%')) for c in traffic))
        self.assertIn('inconclusive', cells['rollback-detail'].get('value'))
        cells = nodes(graph('blue-green-release'))
        self.assertEqual('versions',cells['blue'].get('parent'))
        self.assertEqual('versions',cells['green'].get('parent'))
        edges = {(c.get('source'),c.get('target'),c.get('devopsKind')) for c in cells.values() if c.get('edge')=='1'}
        self.assertIn(('router','blue','traffic'),edges)
        self.assertIn(('preview','green','traffic'),edges)
        self.assertIn(('approve','router','control'),edges)
        self.assertIn(('rollback','router','rollback'),edges)

    def test_promotion_and_schema_change_preserve_approval_order(self):
        cells = nodes(graph('immutable-promotion'))
        for ident in ('registry','staging','production'):
            self.assertIn('D1',cells[ident+'-detail'].get('value'))
        cells = nodes(graph('iac-plan-apply'))
        edges = {(c.get('source'),c.get('target'),c.get('devopsKind')) for c in cells.values() if c.get('edge')=='1'}
        self.assertIn(('plan','approval','evidence'),edges)
        self.assertIn(('approval','lock','approved'),edges)
        self.assertIn(('lock','apply','control'),edges)
        self.assertIn('stale',cells['apply-detail'].get('value'))
        cells = nodes(graph('expand-contract-schema'))
        edges = {(c.get('source'),c.get('target')) for c in cells.values() if c.get('edge')=='1'}
        self.assertEqual({('expand','compatible'),('compatible','deploy'),('deploy','backfill-job'),
                          ('backfill-job','validate'),('validate','contract')},edges)

    def test_generated_sources_are_reproducible(self):
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary); devops.generate(destination)
            for path in destination.rglob('*'):
                if path.is_file():
                    self.assertEqual(path.read_bytes(), (ROOT / path.relative_to(destination)).read_bytes(), str(path))

    def test_previews_preserve_vector_labels_and_high_density(self):
        paths = list(ROOT.glob('samples/*/devops/*/*/architecture.drawio'))
        self.assertEqual(96, len(paths))
        normalize = lambda text: ' '.join(text.split())
        for path in paths:
            with self.subTest(path=str(path)):
                width,_ = export_drawio.check_image(path.with_suffix('.png'), 'png')
                self.assertGreaterEqual(width, 3000)
                devops.validate_signature_output(path, path.with_suffix('.png'), 'png')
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
        paths = [*devops.MODULE.rglob('*.md'), devops.MODULE/'gallery.html',
                 *ROOT.glob('samples/*/devops/README.md'), ROOT/'docs/modules/devops-coverage.md', ROOT/'docs/modules/devops-validation.md']
        for path in paths:
            for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"', path.read_text(encoding='utf-8')):
                link = next(s for s in pair if s).split('#')[0]
                if link and not link.startswith(('http:','https:','mailto:')):
                    self.assertTrue((path.parent/link).exists(), (path,link))
        html = (devops.MODULE/'gallery.html').read_text(encoding='utf-8')
        self.assertEqual(96, html.count('<article '))
        for view in set(devops.VIEWS.values()):
            self.assertEqual(24, html.count(f'data-view="{view}"'))

    def test_package_integrity_reproducibility_and_missing_asset_guard(self):
        shipped = ROOT/'dist/MATIOS_DevOps_preview.zip'
        self.assertEqual(hashlib.sha256(shipped.read_bytes()).hexdigest(), shipped.with_suffix('.zip.sha256').read_text().split()[0])
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            a = package_devops.package(temp/'a.zip'); b = package_devops.package(temp/'b.zip')
            self.assertEqual(a.read_bytes(), b.read_bytes()); self.assertEqual(a.read_bytes(), shipped.read_bytes())
            with zipfile.ZipFile(shipped) as archive:
                self.assertIsNone(archive.testzip())
                for name in archive.namelist():
                    self.assertNotIn('..',Path(name).parts); self.assertFalse(Path(name).is_absolute())
                    self.assertEqual(package_devops.archive_bytes(ROOT/name), archive.read(name))
            missing = temp/'incomplete'; missing.mkdir()
            (missing/'manifest.json').write_bytes((devops.MODULE/'manifest.json').read_bytes())
            a.write_bytes(b'preserve-existing-package')
            with self.assertRaisesRegex(RuntimeError,'Missing DevOps delivery asset'):
                package_devops.package(a,module=missing)
            self.assertEqual(b'preserve-existing-package',a.read_bytes())


if __name__ == '__main__': unittest.main()
