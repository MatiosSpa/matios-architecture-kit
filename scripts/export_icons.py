"""Official Draw.io export for icon samples, permitting embedded vector SVG glyphs."""
import argparse
import base64
import json
from pathlib import Path
import urllib.parse
import xml.etree.ElementTree as ET
import export_drawio
from import_icons import ROOT, MODULE, safe_svg

BASE_CHECK=export_drawio.check_image

def check_image(path,fmt):
    if fmt=='png':return BASE_CHECK(path,fmt)
    root=ET.parse(path).getroot()
    assert root.tag=='{http://www.w3.org/2000/svg}svg'
    count=0
    for node in root.iter():
        tag=node.tag.rsplit('}',1)[-1]
        assert tag not in ('script','foreignObject','iframe')
        if tag=='image':
            href=node.get('href') or node.get('{http://www.w3.org/1999/xlink}href')
            assert href and href.startswith('data:image/svg+xml'),href
            header,payload=href.split(',',1)
            data=base64.b64decode(payload) if ';base64' in header else urllib.parse.unquote(payload).encode()
            safe_svg(data);count+=1
    assert count>=6,(path,count)
    return root.get('width'),root.get('height')

def export(exe, paths):
    previous=export_drawio.check_image
    try:
        export_drawio.check_image=check_image
        export_drawio.export(exe,paths,png_scale=3)
    finally:
        export_drawio.check_image=previous

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--exe',default='drawio');parser.add_argument('--scenario');parser.add_argument('--language');parser.add_argument('--theme')
    a=parser.parse_args();manifest=json.loads((MODULE/'manifest.json').read_text(encoding='utf-8'))
    paths=[ROOT/e['path'] for e in manifest['examples'] if all(not getattr(a,k) or e[k]==getattr(a,k) for k in ('scenario','language','theme'))]
    if not paths:parser.error('No matching samples')
    export(a.exe,paths)
