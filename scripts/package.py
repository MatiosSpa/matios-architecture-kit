"""Create a reproducible repository archive from a committed Git tree."""
import argparse
import hashlib
import io
from pathlib import Path
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def package(output, ref="HEAD", root=ROOT):
    """Archive committed content only; never replace an existing destination."""
    output = Path(output).resolve()
    checksum = output.with_suffix(output.suffix + ".sha256")
    if output.exists() or checksum.exists():
        raise FileExistsError("Choose a new archive and checksum destination")
    commit = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", ref + "^{commit}"],
        cwd=root, text=True, stderr=subprocess.PIPE,
    ).strip()
    payload = subprocess.check_output(
        ["git", "-c", "core.autocrlf=false", "-c", "core.eol=lf", "archive",
         "--format=zip", "--prefix=matios-architecture-kit/", commit],
        cwd=root, stderr=subprocess.PIPE,
    )
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        if archive.testzip() is not None:
            raise ValueError("Repository archive integrity check failed")
        count = len([entry for entry in archive.infolist() if not entry.is_dir()])
    digest = hashlib.sha256(payload).hexdigest()
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as target:
        target.write(payload)
    with checksum.open("x", encoding="utf-8", newline="\n") as target:
        target.write(f"{digest}  {output.name}\n")
    return {"commit": commit, "files": count, "sha256": digest, "output": str(output)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--ref", default="HEAD", help="Committed revision (default: HEAD)")
    args = parser.parse_args()
    result = package(args.output, args.ref)
    print(f"Packaged {result['files']} committed files from {result['commit']}")
    print(f"SHA256 {result['sha256']}\n{result['output']}")
