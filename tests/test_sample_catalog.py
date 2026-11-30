"""Check sample navigation and export isolation after directory reorganization."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_sample_index
import export_drawio
from sample_catalog import LANGUAGES, sample_paths


class SampleCatalogTests(unittest.TestCase):
    def test_inventory_selection_and_generated_navigation(self):
        self.assertEqual(set((ROOT / "samples").rglob("architecture.drawio")), set(sample_paths()))
        self.assertEqual(66, len(sample_paths()))
        self.assertEqual(21, len(sample_paths(family="core")))
        self.assertEqual(42, len(sample_paths(family="c4")))
        self.assertEqual(3, len(sample_paths(family="connectors")))
        expected = [ROOT / "samples/es/c4/c1-system-context/dark/architecture.drawio"]
        self.assertEqual(expected, sample_paths("es", "c1-system-context-dark"))
        self.assertEqual(expected, sample_paths("es", "c1-system-context", "c4", "dark"))
        self.assertEqual(2, len(sample_paths("es", "c1-system-context")))
        self.assertEqual([], sample_paths(family="core", theme="dark"))
        for language in LANGUAGES:
            self.assertEqual(build_sample_index.gallery(language),
                             (ROOT / "samples" / language / "README.md").read_text(encoding="utf-8"))

    def test_export_preserves_distinct_languages_with_identical_folder_names(self):
        with tempfile.TemporaryDirectory() as temporary:
            paths = []
            for language in LANGUAGES:
                path = Path(temporary) / language / "c4" / "context" / "light" / "architecture.drawio"
                path.parent.mkdir(parents=True)
                path.write_text(language, encoding="utf-8")
                paths.append(path)

            def fake_export(command, **kwargs):
                fmt = command[command.index("--format") + 1]
                offset = command.index("--output")
                destination, source = map(Path, command[offset + 1:offset + 3])
                staged = list(source.glob("*.drawio"))
                self.assertEqual(3, len(staged), "Export staging must not overwrite another language")
                for path in staged:
                    (destination / (path.stem + "." + fmt)).write_bytes(path.read_bytes())
                return subprocess.CompletedProcess(command, 0, "", "")

            with mock.patch.object(export_drawio, "prepare_source", side_effect=shutil.copyfile), \
                 mock.patch.object(export_drawio.subprocess, "run", side_effect=fake_export), \
                 mock.patch.object(export_drawio, "preserve_svg_background"), \
                 mock.patch.object(export_drawio, "check_image"):
                export_drawio.export("drawio", paths)
            for path, language in zip(paths, LANGUAGES):
                for extension in ("svg", "png"):
                    self.assertEqual(language.encode(), path.with_suffix("." + extension).read_bytes())


if __name__ == "__main__":
    unittest.main()
