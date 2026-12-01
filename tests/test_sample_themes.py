"""Authored sample palettes must survive editor appearance changes."""
from pathlib import Path
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import export_drawio


class SampleThemeTests(unittest.TestCase):
    def test_every_native_page_preserves_its_authored_palette(self):
        paths = sorted((ROOT / "samples").rglob("*.drawio"))
        self.assertEqual(1080, len(paths))
        self.assertEqual({"base", "uml2", "bpmn", "security", "cloud", "ai", "data", "devops", "integration", "observability", "icons", "blocks", "network"},
                         {p.relative_to(ROOT / "samples").parts[1] for p in paths})
        for path in paths:
            with self.subTest(path=str(path.relative_to(ROOT))):
                self.assertEqual(path.read_bytes(), path.with_suffix(".xml").read_bytes())
                models = ET.parse(path).findall("./diagram/mxGraphModel")
                self.assertTrue(models)
                for model in models:
                    self.assertEqual("none", model.get("adaptiveColors"))
                    # Legacy light pages use Draw.io's default white background.
                    background = model.get("background", "#FFFFFF")
                    self.assertRegex(background, r"^#[0-9A-Fa-f]{6}$")
                    channels = [int(background[i:i + 2], 16) for i in (1, 3, 5)]
                    if path.parent.name == "dark":
                        self.assertLess(max(channels), 80)
                    else:
                        self.assertGreater(min(channels), 200)

    def test_export_preparation_retains_native_theme_policy(self):
        with tempfile.TemporaryDirectory() as temporary:
            for group in ("base", "uml2", "bpmn", "security", "cloud", "ai", "data", "devops", "integration", "observability", "icons", "blocks", "network"):
                for theme in ("light", "dark"):
                    path = next((ROOT / "samples/es" / group).rglob(f"{theme}/architecture.drawio"))
                    target = Path(temporary) / f"{group}-{theme}.drawio"
                    export_drawio.prepare_source(path, target)
                    original = ET.parse(path).find("./diagram/mxGraphModel")
                    prepared = ET.parse(target).find("./diagram/mxGraphModel")
                    self.assertEqual("none", prepared.get("adaptiveColors"))
                    self.assertEqual(original.get("background"), prepared.get("background"))


if __name__ == "__main__":
    unittest.main()
