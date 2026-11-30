"""Security example semantics, native editability and delivery contracts."""
import json
import hashlib
from pathlib import Path
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import build_security as security
from security_shapes import SHAPES, EDGES, SecurityGraph
from validate import library, decode, check_graph
import export_drawio
import package_security


def nodes(graph):
    return {n.get("id"): n if n.tag=="mxCell" else n.find("mxCell") for n in graph.find("root")}


def graph(slug,lang="en",theme="light"):
    return ET.fromstring(security.sample(slug,lang,theme)).find("diagram/mxGraphModel")


def trust_scope(cells,ident):
    while ident not in (None,"0","1"):
        cell=cells[ident]
        if cell.get("securityKind")=="trust-boundary": return ident
        ident=cell.get("parent")
    return None


def check_native(graph):
    check_graph(graph);cells=nodes(graph)
    for ident,cell in cells.items():
        if cell.get("securityKind") in ("label","decoration"):
            if cell.get("connectable")!="0":raise ValueError("Connectable decoration: "+ident)
        if cell.get("edge")!="1":continue
        for terminal in ("source","target"):
            if cell.get(terminal) not in cells:raise ValueError("Missing terminal: "+ident)
            if cells[cell.get(terminal)].get("connectable")=="0":raise ValueError("Decoration terminal: "+ident)
        s,t=(trust_scope(cells,cell.get(k)) for k in ("source","target"))
        if cell.get("securityKind")=="data-flow" and s!=t:
            if cell.get("trustCrossing")!=f"{s}/{t}":raise ValueError("Unmarked trust crossing: "+ident)


class SecurityTests(unittest.TestCase):
    def test_palette_configuration_and_native_shapes(self):
        for ident in ('keys','entries','values','constructor','toString'):
            with self.assertRaisesRegex(ValueError,'Unsafe native cell identifier'):
                SecurityGraph().node('service',ident,'Example',0,0)
        entries=library(security.MODULE/"MATIOS_Security.xml")
        self.assertEqual(130,len(entries));self.assertEqual(130,len({e['id'] for e in entries}))
        config=json.loads((security.MODULE/"MATIOS_Security_Configuration.json").read_text(encoding="utf-8"))
        panel=config['libraries'][0]['entries'][0]
        self.assertEqual('matios-security',panel['id']);self.assertEqual(entries,panel['libs'][0]['data'])
        self.assertTrue(config['translateDiagrams'])
        for entry in entries:
            model=decode(entry);check_graph(model)
            self.assertNotIn('image=',ET.tostring(model,encoding='unicode'))
            semantic=[c for c in model.iter('mxCell') if c.get('securityKind') in {*SHAPES,*EDGES}]
            self.assertEqual(1,len(semantic),entry['id'])
            for wrapper in model.findall('root/object'):
                for language in ('en','es','pt','pt-br'):self.assertTrue(wrapper.get('label_'+language))
            if semantic[0].get('edge')=='1':
                self.assertIsNotNone(semantic[0].find('mxGeometry/mxPoint[@as="sourcePoint"]'))
                self.assertIsNotNone(semantic[0].find('mxGeometry/mxPoint[@as="targetPoint"]'))

    def test_all_examples_have_native_terminals_and_explicit_trust_crossings(self):
        manifest=json.loads((security.MODULE/'manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(96,len(manifest['examples']))
        for item in manifest['examples']:
            p=security.MODULE/item['path'];self.assertEqual(p.read_bytes(),p.with_suffix('.xml').read_bytes())
            with self.subTest(path=item['path']):check_native(ET.parse(p).find('diagram/mxGraphModel'))
        bad=graph('threat-model');nodes(bad)['crossing'].attrib.pop('trustCrossing')
        with self.assertRaisesRegex(ValueError,'Unmarked trust crossing'):check_native(bad)
        bad=graph('threat-model');nodes(bad)['crossing'].set('source','internet-heading')
        with self.assertRaisesRegex(ValueError,'Decoration terminal'):check_native(bad)

    def test_policy_and_zero_trust_have_no_unmediated_data_path(self):
        z=nodes(graph('zero-trust'))
        data={(n.get('source'),n.get('target')) for n in z.values() if n.get('securityKind')=='data-flow'}
        self.assertEqual({('subject','pep'),('pep','resource')},data)
        self.assertEqual(('pe','pa'),(z['pe-pa'].get('source'),z['pe-pa'].get('target')))
        self.assertEqual(('pa','pep'),(z['pa-pep'].get('source'),z['pa-pep'].get('target')))
        self.assertEqual('telemetry',z['pep-feedback'].get('securityKind'))
        p=nodes(graph('access-policy'))
        self.assertEqual('Deny by default',p['decision-detail'].get('value'))
        self.assertEqual('pep',p['permit'].get('source'));self.assertEqual('allowed',p['permit'].get('target'))
        self.assertEqual('denied',p['reject'].get('target'))
        self.assertFalse(any(c.get('source')=='denied' for c in p.values() if c.get('edge')=='1'))
        self.assertEqual(('decision','pep'),(p['decision-return'].get('source'),p['decision-return'].get('target')))

    def test_protocol_exchange_and_attack_tree_semantics(self):
        for lang in security.LANGUAGES:
            p=nodes(graph('authorization-code',lang))
            labels=[(k,c.get('value','')) for k,c in p.items() if k.startswith('message-label-')]
            self.assertEqual(['message-label-3'],[k for k,v in labels if 'code_verifier' in v])
            self.assertIn('S256',p['message-label-1'].get('value'))
            self.assertEqual('as-lifeline',p['message-3'].get('target'))
            self.assertEqual('api-lifeline',p['message-5'].get('target'))
            self.assertIn('Authorization',p['message-label-5'].get('value'))
            self.assertEqual('response',p['message-4'].get('securityKind'))
        p=nodes(graph('passkey-authentication'))
        self.assertIn('Require user verification',p['message-label-1'].get('value'))
        self.assertIn('Private key not sent',p['message-label-4'].get('value'))
        self.assertEqual('rp-lifeline',p['message-4'].get('target'))
        tree=nodes(graph('attack-tree'))
        for gate,kind in [('any-path','or-gate'),('all-conditions','and-gate')]:
            self.assertEqual(kind,tree[gate].get('securityKind'))
            self.assertEqual(2,sum(c.get('source')==gate for c in tree.values() if c.get('edge')=='1'))

    def test_lifecycle_and_operations_have_explicit_review_safeguards(self):
        checks=[('identity-lifecycle','leaver-detail','Sessions, tokens, grants'),
                ('secret-rotation','use-detail','Never log secret values'),
                ('secret-rotation','revoke-name','Revoke old credential'),
                ('detection-pipeline','collector-name','Redact + normalize'),
                ('incident-response','contain-detail','Owner + operational impact'),
                ('recovery-assurance','measure-name','Measure actual recovery'),
                ('software-supply-chain','deploy-name','Verify before deployment')]
        for slug,ident,value in checks:self.assertEqual(value,nodes(graph(slug))[ident].get('value'))
        p=nodes(graph('secret-rotation'))
        self.assertEqual(('switch','revoke'),(p['flow-5'].get('source'),p['flow-5'].get('target')))

    def test_sources_are_reproducible(self):
        with tempfile.TemporaryDirectory() as temp:
            output=Path(temp);security.generate(output)
            for source in output.rglob('*'):
                if source.is_file():self.assertEqual(source.read_bytes(),(security.MODULE/source.relative_to(output)).read_bytes())

    def test_previews_preserve_text_vector_content_and_scale(self):
        normalize=lambda value:' '.join(value.split())
        for path in security.MODULE.glob('samples/*/*/architecture.drawio'):
            with self.subTest(path=str(path)):
                width,height=export_drawio.check_image(path.with_suffix('.png'),'png')
                security.validate_signature_output(path,path.with_suffix('.png'),'png')
                self.assertGreaterEqual(width,3000)
                export_drawio.check_image(path.with_suffix('.svg'),'svg')
                svg=ET.parse(path.with_suffix('.svg')).getroot()
                self.assertLessEqual(float(svg.get('viewBox').split()[2]),1050)
                model=ET.parse(path).find('diagram/mxGraphModel')
                self.assertEqual(model.get('background'),svg.find("{http://www.w3.org/2000/svg}rect[@id='matios-background']").get('fill'))
                rendered={e.get('data-cell-id'):normalize(' '.join(t.text or '' for t in e.iter('{http://www.w3.org/2000/svg}text'))) for e in svg.iter() if e.get('data-cell-id')}
                for cell in model.iter('mxCell'):
                    if cell.get('value'):self.assertIn(normalize(cell.get('value')),rendered.get(cell.get('id'),''),cell.get('id'))
                self.assertGreaterEqual(min(float(e.get('font-size').removesuffix('px')) for e in svg.iter() if e.get('font-size')),18)

    def test_documentation_links_and_gallery_matrix(self):
        for path in [*security.MODULE.rglob('*.md'),security.MODULE/'gallery.html',ROOT/'docs/modules/security-coverage.md',ROOT/'docs/modules/security-validation.md']:
            for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"',path.read_text(encoding='utf-8')):
                link=next(s for s in pair if s).split('#')[0]
                if link and not link.startswith(('http:','https:','mailto:')):self.assertTrue((path.parent/link).exists(),(path,link))
        html=(security.MODULE/'gallery.html').read_text(encoding='utf-8')
        self.assertEqual(96,html.count('<article '))
        for view in ('threats','identity','zero-trust','operations'):self.assertEqual(24,html.count(f'data-view="{view}"'))

    def test_package_integrity_reproducibility_and_missing_asset_guard(self):
        shipped=ROOT/'dist/MATIOS_Security_preview.zip'
        self.assertEqual(hashlib.sha256(shipped.read_bytes()).hexdigest(),shipped.with_suffix('.zip.sha256').read_text().split()[0])
        with tempfile.TemporaryDirectory() as temp:
            temp=Path(temp)
            a=package_security.package(temp/'a.zip');b=package_security.package(temp/'b.zip')
            self.assertEqual(a.read_bytes(),b.read_bytes());self.assertEqual(a.read_bytes(),shipped.read_bytes())
            with zipfile.ZipFile(shipped) as archive:
                self.assertIsNone(archive.testzip())
                for name in archive.namelist():
                    self.assertFalse(Path(name).is_absolute());self.assertNotIn('..',Path(name).parts)
                    self.assertEqual(package_security.archive_bytes(ROOT/name),archive.read(name))
            missing=temp/'incomplete';missing.mkdir()
            (missing/'manifest.json').write_bytes((security.MODULE/'manifest.json').read_bytes())
            a.write_bytes(b'preserve-existing-package')
            with self.assertRaisesRegex(RuntimeError,'Missing Security delivery asset'):
                package_security.package(a,module=missing)
            self.assertEqual(b'preserve-existing-package',a.read_bytes())


if __name__=='__main__':unittest.main()
