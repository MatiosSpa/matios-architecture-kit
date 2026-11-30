"""Package the standalone Observability preview with deterministic text and ZIP metadata."""
import hashlib
import json
from pathlib import Path
import zipfile

from build_observability import ROOT, MODULE
from package_uml import archive_bytes


def package(destination=None, module=MODULE):
    destination=destination or ROOT/"dist/MATIOS_Observability_preview.zip"
    manifest=json.loads((module/"manifest.json").read_text(encoding="utf-8"))
    if len(manifest['examples'])!=96:
        raise RuntimeError("Observability manifest must contain the full example matrix")
    for example in manifest['examples']:
        native=module/example['path']
        for suffix in ('.drawio','.xml','.svg','.png'):
            if not native.with_suffix(suffix).is_file():
                raise RuntimeError(f"Missing Observability delivery asset: {native.with_suffix(suffix)}")
    files=sorted([p for p in module.rglob('*') if p.is_file()] +
                 [p for base in (module.parent.parent/'samples').glob('*/observability') for p in base.rglob('*') if p.is_file()])
    files += [ROOT/'docs/modules/observability-coverage.md',ROOT/'docs/modules/observability-validation.md',ROOT/'LICENSE']
    # Preflight every read before touching a previous package.
    payload=[(p.relative_to(ROOT).as_posix(),archive_bytes(p)) for p in files]
    destination.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(destination,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for name,observability in payload:
            info=zipfile.ZipInfo(name,date_time=(2026,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
            archive.writestr(info,observability,compresslevel=9)
    digest=hashlib.sha256(destination.read_bytes()).hexdigest()
    destination.with_suffix('.zip.sha256').write_text(f'{digest}  {destination.name}\n',encoding='utf-8')
    print(f'Packaged {len(files)} Observability files; SHA256 {digest}')
    return destination


if __name__=='__main__':package()
