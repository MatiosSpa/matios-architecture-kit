"""Create a deterministic standalone Mermaid preview, excluding development dependencies."""
import hashlib
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def package(destination=None):
    destination = destination or ROOT/'dist/MATIOS_Mermaid_preview.zip'
    names = ['README.md','README.es.md','README.pt.md','LICENSE','package.json','package-lock.json',
             'manifest.json','render-report.json','gallery.html']
    files = [ROOT/name for name in names]
    for directory in ('samples','themes','docs','scripts','tests'):
        files.extend(p for p in (ROOT/directory).rglob('*') if p.is_file() and '__pycache__' not in p.parts)
    payload = []
    for p in sorted(files):
        data = p.read_bytes()
        if p.suffix != '.png':
            data = data.replace(b'\r\n',b'\n')
        payload.append((p.relative_to(ROOT).as_posix(),data))
    destination.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(destination,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for name,data in payload:
            info=zipfile.ZipInfo(name,date_time=(2026,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o100644 << 16
            archive.writestr(info,data,compresslevel=9)
    digest=hashlib.sha256(destination.read_bytes()).hexdigest()
    destination.with_suffix('.zip.sha256').write_text(f'{digest}  {destination.name}\n',encoding='utf-8',newline='\n')
    print(f'Packaged {len(payload)} files; SHA256 {digest}')
    return destination


if __name__ == '__main__':
    package()
