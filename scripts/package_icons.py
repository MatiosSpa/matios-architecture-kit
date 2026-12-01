"""Package the standalone Icons preview with source notices and deterministic bytes."""
import hashlib
import json
from pathlib import Path
import zipfile
from import_icons import ROOT, MODULE
from package_uml import archive_bytes

def package(destination=None):
    destination=destination or ROOT/'dist/MATIOS_Icons_preview.zip'
    manifest=json.loads((MODULE/'manifest.json').read_text(encoding='utf-8'))
    files=[p for p in MODULE.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
    for lang in ('en','es','pt'):
        files.extend(p for p in (ROOT/f'samples/{lang}/icons').rglob('*') if p.is_file())
    files.extend(ROOT/p for p in ('docs/modules/icons-coverage.md','docs/modules/icons-validation.md','LICENSE'))
    for example in manifest['examples']:
        for ext in ('.drawio','.xml','.svg','.png'):
            assert (ROOT/example['path']).with_suffix(ext).is_file()
    # Provenance snapshots and notices must retain upstream bytes, including CRLF.
    payload=[(p.relative_to(ROOT).as_posix(),p.read_bytes() if p.is_relative_to(MODULE/'sources') or p.is_relative_to(MODULE/'licenses') else archive_bytes(p)) for p in sorted(files)]
    destination.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(destination,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for name,data in payload:
            info=zipfile.ZipInfo(name,date_time=(2026,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
            archive.writestr(info,data,compresslevel=9)
    digest=hashlib.sha256(destination.read_bytes()).hexdigest()
    destination.with_suffix('.zip.sha256').write_text(f'{digest}  {destination.name}\n',encoding='utf-8',newline='\n')
    print(f'Packaged {len(payload)} Icons files; SHA256 {digest}')
    return destination

if __name__=='__main__':package()
