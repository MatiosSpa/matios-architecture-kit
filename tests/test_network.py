"""Native networking ports, rack occupancy and reproducible delivery contracts."""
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
import build_network as network
import package_network
from export_drawio import check_image
from validate import check_graph,decode,library
MODULE=network.MODULE

def cells(graph):
    return {n.get('id'):n if n.tag=='mxCell' else n.find('mxCell') for n in graph.find('root')}

class NetworkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries=library(MODULE/'MATIOS_Network.xml')
        cls.manifest=json.loads((MODULE/'manifest.json').read_text(encoding='utf-8'))

    def test_complete_native_library_and_configuration(self):
        self.assertEqual((30,6,72),(len(network.DEVICES),len(network.LINKS),len(self.entries)))
        expected={f'network-{kind}-{theme}' for kind in network.DEVICES for theme in network.THEMES}
        expected|={f'network-link-{kind}-{theme}' for kind in network.LINKS for theme in network.THEMES}
        self.assertEqual(expected,{e['id'] for e in self.entries})
        for entry in self.entries:
            graph=decode(entry);self.assertGreater(check_graph(graph),0)
            self.assertEqual('none',graph.get('adaptiveColors'))
            self.assertNotIn('image=',ET.tostring(graph,encoding='unicode'))
            for node in graph.iter('object'):
                if node.get('label_en'):
                    self.assertTrue(all(node.get('label_'+l) for l in network.LANGUAGES))
                    self.assertEqual(node.get('label_pt'),node.get('label_pt-br'))
        config=json.loads((MODULE/'MATIOS_Network_Configuration.json').read_text(encoding='utf-8'))
        panel=config['libraries'][0]['entries'][0]
        self.assertEqual('matios-network',panel['id']);self.assertEqual(4,len(panel['libs']))
        self.assertEqual(self.entries,[entry for section in panel['libs'] for entry in section['data']])

    def test_exact_connectable_ports_and_unique_identities(self):
        for kind,spec in network.DEVICES.items():
            g=network.NetworkGraph('dark');g.device(kind,'device',0,0)
            ports=[n for n in g.root if n.get('networkRole')=='port']
            if spec['category']=='topology' or 'units' in spec or spec.get('face') in ('manager','blank'):
                self.assertEqual([],ports);continue
            expected=24 if spec['face']=='fiber' else 9 if spec['face']=='pdu' else spec['ports']+spec.get('uplinks',0)
            self.assertEqual(expected,len(ports),kind)
            self.assertEqual(len(ports),len({n.get('portNumber') for n in ports}),kind)
            for n in ports:
                c=n.find('mxCell');self.assertEqual('1',c.get('connectable'))
                self.assertEqual('device',c.get('parent'))
            if spec['face'] in ('switch','patch','router','firewall'):
                copper={n.get('portNumber') for n in ports if n.get('portKind')=='copper'}
                self.assertEqual({f'{n:02}' for n in range(1,spec['ports']+1)},copper)
            if spec.get('uplinks'):
                self.assertEqual({'S1','S2','S3','S4'},{n.get('portNumber') for n in ports if n.get('portKind')=='fiber'})

    def test_child_bounds_and_nonconnectable_decorations(self):
        for entry in self.entries:
            graph=decode(entry);nodes=cells(graph)
            for id,c in nodes.items():
                geo=c.find('mxGeometry');parent=nodes.get(c.get('parent'));style=c.get('style','')
                wrapper=graph.find(f"root/object[@id='{id}']")
                role=wrapper.get('networkRole') if wrapper is not None else None
                if c.get('vertex')=='1' and role not in ('device','port'):
                    self.assertEqual('0',c.get('connectable'),(entry['id'],id))
                if c.get('edge')=='1' or geo is None or parent is None or parent.find('mxGeometry') is None:continue
                pg=parent.find('mxGeometry')
                for axis,dimension,extra in [('x','width',4),('y','height',5)]:
                    self.assertGreaterEqual(float(geo.get(axis,'0')),0)
                    self.assertLessEqual(float(geo.get(axis,'0'))+float(geo.get(dimension,'0')),float(pg.get(dimension))+extra,(entry['id'],id))

    def test_rack_units_parentage_and_rejected_collisions(self):
        for units,layout in network.RACK_LAYOUTS.items():
            g=network.NetworkGraph('light');g.device('rack'+str(units),'rack',0,0)
            nodes=cells(g.model);self.assertIn('container=1',nodes['rack'].get('style'))
            self.assertLess(float(nodes[f'rack-unit-{units}'].find('mxGeometry').get('y')),float(nodes['rack-unit-1'].find('mxGeometry').get('y')))
            for index,(kind,bottom) in enumerate(layout):
                id='item-'+str(index);g.mount('rack',kind,id,bottom);c=cells(g.model)[id]
                self.assertEqual('rack',c.get('parent'))
                h=network.DEVICES[kind]['rackUnits']
                self.assertEqual(84+(units-bottom-h+1)*network.UNIT,float(c.find('mxGeometry').get('y')))
            with self.assertRaisesRegex(ValueError,'overlaps'):g.mount('rack','ups2u','collision',1)
            with self.assertRaisesRegex(ValueError,'capacity'):g.mount('rack','ups2u','outside',units)
            with self.assertRaisesRegex(ValueError,'capacity'):g.mount('rack','blank1u','zero',0)

    def test_connections_use_real_ports_and_native_waypoints(self):
        graph=ET.fromstring(network.sample('port-to-port','es','dark')).find('./diagram/mxGraphModel');nodes=cells(graph)
        for n in (1,6,12,18,24):
            edge=nodes['patch-cable-'+str(n)]
            self.assertEqual((f'patch-port-{n:02}',f'switch-port-{n:02}'),(edge.get('source'),edge.get('target')))
        self.assertEqual('switch-uplink-3',nodes['uplink'].get('source'))
        for node in graph.findall("root/object[@networkRole='link']"):
            edge=node.find('mxCell');self.assertIn('endArrow=none',edge.get('style'))
            self.assertIn('orthogonalEdgeStyle',edge.get('style'));self.assertIsNotNone(edge.find('mxGeometry/Array/mxPoint'))
        for entry in self.entries:
            if not entry['id'].startswith('network-link-'):continue
            node=decode(entry).find("root/object[@networkRole='link']");style=node.find('mxCell').get('style')
            self.assertEqual(node.get('linkKind') in ('wireless','management','trunk'),'dashed=1' in style)

    def test_full_example_matrix_coverage_and_vector_exports(self):
        examples=self.manifest['examples'];self.assertEqual(60,len(examples))
        self.assertEqual({(s,l,t) for s in network.SCENARIOS for l in network.LANGUAGES for t in network.THEMES},{(e['scenario'],e['language'],e['theme']) for e in examples})
        devices=set();links=set()
        for e in examples:
            path=ROOT/e['path'];self.assertEqual(path.read_bytes(),path.with_suffix('.xml').read_bytes())
            graph=ET.parse(path).find('./diagram/mxGraphModel');check_graph(graph)
            devices.update(n.get('networkKind') for n in graph.findall("root/object[@networkRole='device']"))
            links.update(n.get('linkKind') for n in graph.findall("root/object[@networkRole='link']"))
            for ext in ('svg','png'):check_image(path.with_suffix('.'+ext),ext)
        self.assertEqual(set(network.DEVICES),devices);self.assertEqual(set(network.LINKS),links)

    def test_labels_fit_at_authored_sizes(self):
        from PIL import ImageFont
        fonts={}
        for example in self.manifest['examples']:
            for node in ET.parse(ROOT/example['path']).find('./diagram/mxGraphModel/root'):
                c=node if node.tag=='mxCell' else node.find('mxCell')
                value=node.get('label') if node.tag=='object' else c.get('value')
                geo=c.find('mxGeometry')
                if not value or geo is None or c.get('edge')=='1':continue
                style=dict(p.split('=',1) for p in c.get('style','').split(';') if '=' in p)
                key=(int(style.get('fontSize','12')),style.get('fontStyle')=='1')
                if key not in fonts:
                    for name in (('arialbd.ttf','DejaVuSans-Bold.ttf') if key[1] else ('arial.ttf','DejaVuSans.ttf')):
                        try:fonts[key]=ImageFont.truetype(name,size=key[0]*4);break
                        except OSError:pass
                    self.assertIn(key,fonts)
                width=float(geo.get('width'))-4
                for word in value.split():self.assertLessEqual(fonts[key].getlength(word)/4,width,(example['path'],node.get('id'),word))

    def test_deterministic_regeneration(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);network.generate(root)
            for path in root.rglob('*'):
                if path.is_file():self.assertEqual(path.read_bytes(),(ROOT/path.relative_to(root)).read_bytes(),str(path))

    def test_reproducible_package_and_closed_links(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/'a.zip';q=Path(temp)/'b.zip';package_network.package(p);package_network.package(q)
            self.assertEqual(p.read_bytes(),q.read_bytes());self.assertEqual(p.read_bytes(),(ROOT/'dist/MATIOS_Network_preview.zip').read_bytes())
            with zipfile.ZipFile(p) as archive:
                names=set(archive.namelist());self.assertEqual(60,sum(n.endswith('/architecture.drawio') for n in names))
                for name in names:
                    if not name.endswith(('.md','.html')):continue
                    for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"',archive.read(name).decode('utf-8')):
                        link=next(s for s in pair if s).split('#')[0]
                        if link and not link.startswith(('https:','http:','mailto:')):
                            self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(name),link)),names,(name,link))

if __name__=='__main__':unittest.main()
