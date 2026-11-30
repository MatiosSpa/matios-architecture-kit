"""Offline structural checks; no third-party packages required."""
from pathlib import Path
from sample_catalog import sample_paths, catalog
import base64, json, re, urllib.parse, xml.etree.ElementTree as ET, zipfile, zlib
ROOT=Path(__file__).resolve().parents[1]
def library(p):
    root=ET.parse(p).getroot(); assert root.tag=='mxlibrary',p
    return json.loads(root.text)
def decode(entry):
    return ET.fromstring(urllib.parse.unquote(zlib.decompress(base64.b64decode(entry['xml']),-15).decode()))
def check_graph(graph):
    root=graph.find('root'); assert root is not None
    ids={}; labels=0
    for node in root:
        cell=node if node.tag=='mxCell' else node.find('mxCell')
        assert cell is not None, node.tag
        id=node.get('id') or cell.get('id'); assert id and id not in ids,id
        ids[id]=cell
        if node.tag!='mxCell' and 'label_en' in node.attrib:
            assert node.get('label')==node.get('label_en'),id
            assert all(k in node.attrib for k in ('label_es','label_pt','label_pt-br')),id
            labels+=1
    for id,cell in ids.items():
        for key in ('parent','source','target'):
            ref=cell.get(key)
            if ref is not None: assert ref in ids,(id,key,ref)
    return labels

def main():
    core,c4,complete=[library(ROOT/f'MATIOS_{name}.xml') for name in ('Core','C4','Complete')]
    assert (len(core),len(c4),len(complete))==(111,74,185)
    # Complete may retain its historical ordering (original 103, C4, new 8).
    assert sorted(e['xml'] for e in complete)==sorted(e['xml'] for e in core+c4)
    cfg=json.loads((ROOT/'MATIOS_DrawIO_Configuration.json').read_text()); entries=cfg['libraries'][0]['entries']
    assert [e['id'] for e in entries]==['matios-core','matios-c4']
    assert cfg['translateDiagrams'] is True
    assert entries[0]['libs'][0]['data']==core and entries[1]['libs'][0]['data']==c4
    labels=sum(check_graph(decode(e)) for e in complete)
    assert labels==315,labels
    for e in core[-8:]:
        g=decode(e); edges=[c for c in g.iter('mxCell') if c.get('edge')=='1'];assert len(edges)==1,e['title']
        assert edges[0].find('mxGeometry/Array[@as="points"]') is not None,e['title']
    files=sample_paths(); assert len(files)==66,len(files)
    assert set(files)==set((ROOT/'samples').glob('*/base/*/*/*/architecture.drawio')), 'Sample inventory differs from catalog'
    index=catalog();assert len(index)==22
    for lang in ('en','es','pt'):
        for sample in index:
            p=ROOT/'samples'/lang/sample['path']
            assert p.is_file()
            assert p.read_bytes()==p.with_suffix('.xml').read_bytes(),p
            for graph in ET.parse(p).getroot().iter('mxGraphModel'):check_graph(graph)
            assert p.with_suffix('.png').read_bytes().startswith(b'\x89PNG\r\n\x1a\n'),p
            ET.parse(p.with_suffix('.svg'))
    for p in [ROOT/'README.md',ROOT/'README.es.md',ROOT/'README.pt.md',*(ROOT/'samples').rglob('README.md')]:
        for link in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"',p.read_text()):
            s=next(x for x in link if x);s=s.split('#')[0]
            if s and not s.startswith(('http://','https://','mailto:')):assert (p.parent/s).exists(),(p,s)
    with zipfile.ZipFile(ROOT/'dist/MATIOS_Architecture_Kit_v1.0.zip') as z:
        assert z.testzip() is None
        for n in ('MATIOS_Core.xml','MATIOS_C4.xml','MATIOS_Complete.xml','MATIOS_DrawIO_Configuration.json'):
            assert z.read(n)==(ROOT/n).read_bytes(),n
    print(f'PASS: 185 entries; 315 localized objects; 8 bendable native edges; 66 editable samples with matching XML/PNG/SVG; README links; installer integrity and root consistency.')
if __name__=='__main__':main()
