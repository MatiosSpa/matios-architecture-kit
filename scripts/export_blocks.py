"""Export Blocks with the official Draw.io CLI and embedded vector artwork."""
import argparse
import base64
import json
import urllib.parse
import xml.etree.ElementTree as ET
import export_drawio
from build_blocks import MODULE, ROOT
from import_icons import safe_svg

BASE_CHECK = export_drawio.check_image

def check_image(path, fmt):
    if fmt == 'png':
        return BASE_CHECK(path, fmt)
    root = ET.parse(path).getroot()
    assert root.tag == '{http://www.w3.org/2000/svg}svg'
    count = 0
    for node in root.iter():
        tag = node.tag.rsplit('}', 1)[-1]
        assert tag not in ('foreignObject', 'script', 'iframe')
        if tag == 'image':
            href = node.get('href') or node.get('{http://www.w3.org/1999/xlink}href')
            assert href and href.startswith('data:image/svg+xml')
            header, payload = href.split(',', 1)
            safe_svg(base64.b64decode(payload) if ';base64' in header else urllib.parse.unquote(payload).encode())
            count += 1
    assert count >= 1

def export(exe, paths):
    previous = export_drawio.check_image
    try:
        export_drawio.check_image = check_image
        export_drawio.export(exe, paths, png_scale=3)
    finally:
        export_drawio.check_image = previous

if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--exe',default='drawio');p.add_argument('--language');p.add_argument('--theme');p.add_argument('--scenario');a=p.parse_args()
    manifest=json.loads((MODULE/'manifest.json').read_text(encoding='utf-8'))
    paths=[ROOT/e['path'] for e in manifest['examples'] if all(not getattr(a,k) or e[k]==getattr(a,k) for k in ('language','theme','scenario'))]
    if not paths:p.error('No matching examples')
    export(a.exe,paths)
