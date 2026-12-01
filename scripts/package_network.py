"""Create a reproducible standalone MATIOS Network distribution."""
import hashlib
import json
import zipfile
from build_network import MODULE, ROOT
from package_uml import archive_bytes

def package(destination=None):
    destination=destination or ROOT/'dist/MATIOS_Network_preview.zip'
    manifest=json.loads((MODULE/'manifest.json').read_text(encoding='utf-8'))
    for example in manifest['examples']:
        for extension in ('.drawio','.xml','.svg','.png'):
            path=(ROOT/example['path']).with_suffix(extension)
            if not path.is_file():raise FileNotFoundError(path)
    files=[p for p in MODULE.rglob('*') if p.is_file()]
    for lang in ('en','es','pt'):
        files.extend(p for p in (ROOT/f'samples/{lang}/network').rglob('*') if p.is_file())
    files.extend(ROOT/name for name in ('LICENSE','docs/modules/network-coverage.md','docs/modules/network-validation.md'))
    destination.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(destination,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for path in sorted(files):
            info=zipfile.ZipInfo(path.relative_to(ROOT).as_posix(),(2026,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
            archive.writestr(info,archive_bytes(path),compresslevel=9)
    digest=hashlib.sha256(destination.read_bytes()).hexdigest()
    destination.with_suffix('.zip.sha256').write_text(f'{digest}  {destination.name}\n',encoding='utf-8',newline='\n')
    print(f'Packaged {len(files)} Network files; SHA256 {digest}')
    return destination

if __name__=='__main__':package()
