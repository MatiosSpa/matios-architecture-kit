"""Repository archives exclude local work and preserve committed bytes."""
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from package import package


class RepositoryPackageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repo"
        self.root.mkdir()
        self.git("init", "-q")
        (self.root / "README.md").write_bytes(b"Committed documentation\n")
        (self.root / "asset.png").write_bytes(b"\x89PNG\r\n\x1a\n")
        self.git("add", "README.md", "asset.png")
        self.git("-c", "user.name=Package Test", "-c", "user.email=test@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "-qm", "Add fixture")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, stderr=subprocess.PIPE)

    def test_reproducible_archive_excludes_uncommitted_and_untracked_files(self):
        (self.root / "README.md").write_text("Uncommitted edit", encoding="utf-8")
        (self.root / "private-note.txt").write_text("Local only", encoding="utf-8")
        (self.root / "staged.txt").write_text("Not committed", encoding="utf-8")
        self.git("add", "staged.txt")
        first = self.root.parent / "first.zip"
        second = self.root.parent / "second.zip"
        result = package(first, root=self.root)
        self.git("config", "core.autocrlf", "true")
        self.git("config", "core.eol", "crlf")
        package(second, root=self.root)
        self.assertEqual(first.read_bytes(), second.read_bytes())
        self.assertEqual(result["files"], 2)
        self.assertEqual(result["sha256"], hashlib.sha256(first.read_bytes()).hexdigest())
        with zipfile.ZipFile(first) as archive:
            self.assertEqual(archive.read("matios-architecture-kit/README.md"), b"Committed documentation\n")
            self.assertEqual(archive.read("matios-architecture-kit/asset.png"), b"\x89PNG\r\n\x1a\n")
            self.assertFalse(any("private-note" in n or "staged.txt" in n or "/.git/" in n for n in archive.namelist()))

    def test_existing_output_or_checksum_is_preserved(self):
        output = self.root.parent / "existing.zip"
        output.write_bytes(b"Keep this archive")
        with self.assertRaises(FileExistsError):
            package(output, root=self.root)
        self.assertEqual(output.read_bytes(), b"Keep this archive")
        other = self.root.parent / "other.zip"
        other.with_suffix(".zip.sha256").write_text("Keep checksum", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            package(other, root=self.root)
        self.assertFalse(other.exists())

    def test_invalid_revision_creates_no_output(self):
        output = self.root.parent / "invalid.zip"
        with self.assertRaises(subprocess.CalledProcessError):
            package(output, ref="missing-revision", root=self.root)
        self.assertFalse(output.exists())
        self.assertFalse(output.with_suffix(".zip.sha256").exists())
