"""Check sample navigation and export isolation after directory reorganization."""
from pathlib import Path
import json
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_sample_index
import export_drawio
from sample_catalog import LANGUAGES, sample_paths


class SampleCatalogTests(unittest.TestCase):
    def test_all_groups_are_real_folders_and_match_module_manifests(self):
        expected = set(sample_paths())
        for language in LANGUAGES:
            base = ROOT / "samples" / language
            self.assertEqual({"base", "uml2", "bpmn", "security", "cloud", "ai", "data", "devops", "integration", "observability", "icons", "blocks", "network"},
                             {p.name for p in base.iterdir() if p.is_dir()})
            self.assertEqual(360, len(list(base.rglob("architecture.drawio"))))
            for group in ("base", "uml2", "bpmn", "security", "cloud", "ai", "data", "devops", "integration", "observability"):
                self.assertFalse((base / group).is_symlink())
                self.assertTrue((base / group / "README.md").is_file())
        for module, group in (("UML2", "uml2"), ("BPMN", "bpmn"), ("Security", "security"), ("Cloud", "cloud"), ("AI", "ai"), ("Data", "data"), ("DevOps", "devops"), ("Integration", "integration"), ("Observability", "observability")):
            directory = ROOT / "src" / ("Matios.Architecture.Kit." + module)
            manifest = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(96, len(manifest["examples"]))
            self.assertFalse(list(directory.rglob("architecture.drawio")))
            for item in manifest["examples"]:
                path = (directory / item["path"]).resolve()
                self.assertEqual(ROOT / "samples" / item["language"] / group /
                                 item["type"] / item["theme"] / "architecture.drawio", path)
                expected.add(path)
                for extension in ("drawio", "xml", "svg", "png"):
                    self.assertTrue(path.with_suffix("." + extension).is_file())
        icon_manifest = json.loads((ROOT / "src/Matios.Architecture.Kit.Icons/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(42, len(icon_manifest["examples"]))
        for item in icon_manifest["examples"]:
            expected.add(ROOT / item["path"])
        block_manifest = json.loads((ROOT / "src/Matios.Architecture.Kit.Blocks/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(48, len(block_manifest["examples"]))
        expected.update(ROOT / item["path"] for item in block_manifest["examples"])
        network_manifest = json.loads((ROOT / "src/Matios.Architecture.Kit.Network/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(60, len(network_manifest["examples"]))
        expected.update(ROOT / item["path"] for item in network_manifest["examples"])
        self.assertEqual(1080, len(expected))
        self.assertEqual(expected, set((ROOT / "samples").rglob("architecture.drawio")))

    def test_standalone_archives_contain_all_gallery_and_documentation_links(self):
        for module in ("UML2", "BPMN", "Security", "Cloud", "AI", "Data", "DevOps", "Integration", "Observability"):
            with zipfile.ZipFile(ROOT / "dist" / f"MATIOS_{module}_preview.zip") as archive:
                names = set(archive.namelist())
                self.assertEqual(96, sum(n.endswith("/architecture.drawio") for n in names))
                for name in names:
                    if not name.endswith((".md", ".html")):
                        continue
                    for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"',
                                           archive.read(name).decode("utf-8")):
                        link = next(s for s in pair if s).split("#")[0]
                        if link and not link.startswith(("http:", "https:", "mailto:")):
                            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), link))
                            self.assertIn(target, names, (module, name, link))

    def test_inventory_selection_and_generated_navigation(self):
        self.assertEqual(set((ROOT / "samples").glob("*/base/*/*/*/architecture.drawio")), set(sample_paths()))
        self.assertEqual(66, len(sample_paths()))
        self.assertEqual(21, len(sample_paths(family="core")))
        self.assertEqual(42, len(sample_paths(family="c4")))
        self.assertEqual(3, len(sample_paths(family="connectors")))
        expected = [ROOT / "samples/es/base/c4/c1-system-context/dark/architecture.drawio"]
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
