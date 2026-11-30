"""Create a deterministic, standalone UML2 preview archive; never the base ZIP."""
import hashlib
from pathlib import Path
import zipfile

from build_uml import MODULE, ROOT


def archive_bytes(path):
    data = path.read_bytes()
    # The inherited license may use CRLF in a Windows checkout.
    return data if path.suffix.lower() == ".png" else data.replace(b"\r\n", b"\n")


def package(destination=None):
    destination = destination or ROOT / "dist/MATIOS_UML2_preview.zip"
    destination.parent.mkdir(parents=True, exist_ok=True)
    files = sorted([p for p in MODULE.rglob("*") if p.is_file()] +
                   [p for base in (ROOT / "samples").glob("*/uml2") for p in base.rglob("*") if p.is_file()])
    if not files or not (ROOT / "samples/en/uml2/class/light/architecture.svg").is_file():
        raise RuntimeError("Generate and export UML2 before packaging")
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            name = path.relative_to(ROOT).as_posix()
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, archive_bytes(path), compresslevel=9)
        for relative in ("docs/modules/uml2-validation.md", "docs/modules/uml2-coverage.md", "LICENSE"):
            info = zipfile.ZipInfo(relative, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, archive_bytes(ROOT / relative), compresslevel=9)
    digest = hashlib.sha256(destination.read_bytes()).hexdigest()
    destination.with_suffix(".zip.sha256").write_text(f"{digest}  {destination.name}\n", encoding="utf-8")
    print(f"Packaged {len(files)} module files: {destination.name}; SHA256 {digest}")
    return destination


if __name__ == "__main__":
    package()
