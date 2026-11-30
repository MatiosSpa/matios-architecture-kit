"""Validate the delivered Mermaid matrix, source provenance and preview integrity."""
import hashlib
import json
from pathlib import Path
import re
import struct
import xml.etree.ElementTree as ET

from build import ROOT, PALETTES, SCENARIOS, source
from catalog import GROUPS, LANGUAGES, tr


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate(root=ROOT):
    manifest = json.loads((root/'manifest.json').read_text(encoding='utf-8'))
    report = json.loads((root/'render-report.json').read_text(encoding='utf-8'))
    examples = manifest['examples']
    assert len(examples) == len(SCENARIOS)*len(LANGUAGES)*len(PALETTES) == 138
    assert len({e['id'] for e in examples}) == len(examples)
    assert set(e['group'] for e in examples) == set(GROUPS)
    assert set(e['kind'] for e in examples) == {'flowchart','sequenceDiagram','classDiagram','stateDiagram-v2','erDiagram'}
    assert set(e['path'] for e in examples) == {p.relative_to(root).as_posix() for p in (root/'samples').rglob('*.mmd')}
    renders = {entry['id']: entry for entry in report['examples']}
    assert len(renders) == len(examples) and set(renders) == {e['id'] for e in examples}
    scenarios = {(s['group'], s['slug']):s for s in SCENARIOS}
    compact = lambda text: re.sub(r'\s+', '', text)
    image_bytes = 0
    for entry in examples:
        native = root/entry['path']
        assert native.resolve().is_relative_to((root/'samples').resolve())
        item = scenarios[entry['group'], entry['scenario']]
        content = native.read_text(encoding='utf-8')
        assert content == source(item, entry['language'], entry['theme']), entry['id']
        assert digest(native) == entry['sha256'] == renders[entry['id']]['source_sha256']
        assert 'securityLevel' not in content and 'click ' not in content
        svg = native.with_suffix('.svg'); png = native.with_suffix('.png')
        image_bytes += svg.stat().st_size + png.stat().st_size
        assert digest(svg) == renders[entry['id']]['svg_sha256'], svg
        assert digest(png) == renders[entry['id']]['png_sha256'], png
        graph = ET.parse(svg).getroot()
        assert graph.tag == '{http://www.w3.org/2000/svg}svg'
        assert not any(n.tag.rsplit('}',1)[-1] in {'foreignObject','script','image'} for n in graph.iter()), svg
        assert not any(n.get('href','').startswith(('http:', 'https:')) for n in graph.iter()), svg
        texts = ''.join(''.join(n.itertext()) for n in graph.iter('{http://www.w3.org/2000/svg}text'))
        assert compact(entry['title']) in compact(texts), svg
        assert compact(entry['note']) in compact(texts), svg
        if item['kind'] == 'flowchart':
            for node in item['nodes']:
                assert compact(tr(node['label'],entry['language'])) in compact(texts), (entry['id'],node['id'])
                assert compact(tr(node['detail'],entry['language'])) in compact(texts), (entry['id'],node['id'])
            for edge in item['edges']:
                assert compact(tr(edge['label'],entry['language'])) in compact(texts), (entry['id'],edge)
        first_rect = graph.find('{http://www.w3.org/2000/svg}rect')
        assert first_rect.get('fill') == PALETTES[entry['theme']]['background']
        png_header = png.read_bytes()[:24]
        assert png_header[:8] == b'\x89PNG\r\n\x1a\n' and png_header[12:16] == b'IHDR', png
        width,height = struct.unpack('>II',png_header[16:24])
        assert width == int(graph.get('width'))*3 and height == int(graph.get('height'))*3, png
        assert width >= 3000 and height > 0
        assert renders[entry['id']]['width'] == int(graph.get('width'))
        assert renders[entry['id']]['height'] == int(graph.get('height'))
    links = 0
    for path in [*root.glob('*.md'), *root.glob('*.html'), *(root/'docs').rglob('*.md'), *(root/'samples').rglob('*.md')]:
        for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"',path.read_text(encoding='utf-8')):
            target=next(value for value in pair if value).split('#')[0]
            if target and not re.match(r'^[a-zA-Z][\w+.-]*:', target):
                assert (path.parent/target).exists(), (path,target)
                links+=1
    return {'examples':len(examples),'scenarios':len(SCENARIOS),'groups':len(GROUPS),
            'local_links':links,'preview_bytes':image_bytes,'svg':len(examples),'png_3x':len(examples)}


if __name__ == '__main__':
    print(json.dumps(validate(),indent=2))
