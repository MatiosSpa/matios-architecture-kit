"""Package the standalone BPMN preview deterministically, preserving the base kit."""
import hashlib
from pathlib import Path
import zipfile

from build_bpmn import ROOT, MODULE
from package_uml import archive_bytes


def package(destination=None):
    destination=destination or ROOT/"dist/MATIOS_BPMN_preview.zip"
    destination.parent.mkdir(parents=True,exist_ok=True)
    files=sorted([p for p in MODULE.rglob("*") if p.is_file()] +
                 [p for base in (ROOT/"samples").glob("*/bpmn") for p in base.rglob("*") if p.is_file()])
    if not (ROOT/"samples/en/bpmn/order-process/light/architecture.svg").is_file():
        raise RuntimeError("Generate and export BPMN before packaging")
    files += [ROOT/"docs/modules/bpmn-coverage.md",ROOT/"docs/modules/bpmn-validation.md",ROOT/"LICENSE"]
    with zipfile.ZipFile(destination,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for source in files:
            info=zipfile.ZipInfo(source.relative_to(ROOT).as_posix(),date_time=(2026,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED; info.external_attr=0o100644<<16
            archive.writestr(info,archive_bytes(source),compresslevel=9)
    digest=hashlib.sha256(destination.read_bytes()).hexdigest()
    destination.with_suffix(".zip.sha256").write_text(f"{digest}  {destination.name}\n",encoding="utf-8")
    print(f"Packaged {len(files)} BPMN files; SHA256 {digest}")
    return destination


if __name__=="__main__":
    package()
