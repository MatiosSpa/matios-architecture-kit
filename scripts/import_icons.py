"""Import pinned, curated SVG sources from already downloaded npm package folders.

No network access or package installation. Run with --upstream-dir containing
devicon/ and lucide-static/. Full package notices accompany the selected sources.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import xml.etree.ElementTree as ET
from icons_catalog import BRANDS, CATEGORIES, CONCEPTS, FILES, tr

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / 'src/Matios.Architecture.Kit.Icons'
VERSIONS = {'devicon': '2.18.0', 'lucide-static': '1.84.0'}

def safe_svg(data):
    root = ET.fromstring(data)
    assert root.tag == '{http://www.w3.org/2000/svg}svg'
    assert root.get('viewBox')
    for node in root.iter():
        assert node.tag.rsplit('}', 1)[-1] not in ('script','foreignObject','image','iframe','animate','set')
        for key,value in node.attrib.items():
            assert not key.lower().startswith('on')
            if key.rsplit('}',1)[-1] == 'href':
                assert value.startswith('#'), value
            assert 'url(http' not in value and '@import' not in value
    return root

def import_sources(upstream, destination=MODULE):
    for provider,version in VERSIONS.items():
        assert json.loads((upstream/provider/'package.json').read_text())['version'] == version
    known = {x['name']:x for x in json.loads((upstream/'devicon/devicon.json').read_text())}
    icons=[]; copies=[]
    for category,rows in BRANDS.items():
        for row in rows.split('|'):
            slug,label=row.split('=')
            data=known[slug]
            variants=data['versions']['svg']
            variant=next((v for v in ('original','plain','original-wordmark','plain-wordmark','line') if v in variants),variants[0])
            source=Path('icons')/slug/f'{slug}-{variant}.svg'
            content=(upstream/'devicon'/source).read_bytes();safe_svg(content)
            target=f'sources/devicon/{slug}.svg';copies.append((target,content))
            icons.append(dict(id='brand-'+slug,kind='brand',category=category,labels=tr(label,label,label),keywords=[slug,*data.get('altnames',[]),*data.get('tags',[])],provider='devicon',version=VERSIONS['devicon'],source=target,sourceUrl=f'https://cdn.jsdelivr.net/npm/devicon@{VERSIONS["devicon"]}/{source.as_posix()}',sourceSha256=hashlib.sha256(content).hexdigest(),license='MIT; third-party marks remain with their owners',variant=variant))
    for icon in icons:
        icon['contrastPlate'] = '#18263A' if icon['id'] in ('brand-railway','brand-linear','brand-icinga') else '#F8FAFC'
    for row in CONCEPTS.strip().splitlines():
        category,slug,en,es,pt=row.split('|')
        content=(upstream/'lucide-static/icons'/f'{slug}.svg').read_bytes();safe_svg(content)
        target=f'sources/lucide/{slug}.svg';copies.append((target,content))
        icons.append(dict(id='concept-'+slug,kind='concept',category=category,labels=tr(en,es,pt),keywords=[slug],provider='lucide-static',version=VERSIONS['lucide-static'],source=target,sourceUrl=f'https://cdn.jsdelivr.net/npm/lucide-static@{VERSIONS["lucide-static"]}/icons/{slug}.svg',sourceSha256=hashlib.sha256(content).hexdigest(),license='ISC and retained Feather MIT notice'))
    for group,extensions in FILES.items():
        for extension in extensions.split():
            icons.append(dict(id='file-'+extension.lower(),kind='file',category='files',labels=tr(extension+' file','Archivo '+extension,'Arquivo '+extension),keywords=[extension,'.'+extension.lower(),group],provider='MatiosSpa',source=None,license='MIT',extension=extension,fileGroup=group))
    assert len({i['id'] for i in icons})==len(icons)
    for target,content in copies:
        p=destination/target;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(content)
    (destination/'licenses').mkdir(exist_ok=True)
    for provider in VERSIONS:
        shutil.copyfile(upstream/provider/'LICENSE',destination/'licenses'/f'{provider}-LICENSE.txt')
    metadata={'providers':VERSIONS,'categories':{key:{'labels':labels,'light':light,'dark':dark} for key,(labels,light,dark) in CATEGORIES.items()},'icons':icons}
    (destination/'catalog.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(f'Imported {len(icons)} distinct icons: {sum(i["kind"]=="brand" for i in icons)} brands, {sum(i["kind"]=="concept" for i in icons)} concepts, {sum(i["kind"]=="file" for i in icons)} files.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--upstream-dir',required=True,type=Path)
    args=parser.parse_args();import_sources(args.upstream_dir)
