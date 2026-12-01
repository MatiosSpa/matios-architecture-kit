"""The combined configuration preserves every palette and enables it exactly once."""
import hashlib
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_all_modules_config as combined


class AllModulesConfigurationTests(unittest.TestCase):
    def test_preserves_source_palettes_and_base_file(self):
        base = ROOT / "MATIOS_DrawIO_Configuration.json"
        before = hashlib.sha256(base.read_bytes()).digest()
        expected = json.loads(base.read_text(encoding="utf-8"))["libraries"][0]["entries"]
        for module in combined.MODULES:
            path = ROOT / f"src/Matios.Architecture.Kit.{module}/MATIOS_{module}_Configuration.json"
            for section in json.loads(path.read_text(encoding="utf-8"))["libraries"]:
                expected.extend(section["entries"])
        actual = combined.compose()["libraries"][0]["entries"]
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), 12)
        self.assertEqual(sum(len(lib["data"]) for entry in actual for lib in entry["libs"]), 3715)
        self.assertEqual(hashlib.sha256(base.read_bytes()).digest(), before)

    def test_all_palettes_are_enabled_once_with_translations(self):
        config = combined.compose()
        entries = config["libraries"][0]["entries"]
        ids = [entry["id"] for entry in entries]
        defaults = config["defaultLibraries"].split(";")
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(defaults), len(set(defaults)))
        self.assertEqual({x for x in defaults if x.startswith("matios-")}, set(ids))
        self.assertTrue(config["translateDiagrams"])

    def test_distributed_configuration_matches_current_sources(self):
        self.assertEqual(combined.OUTPUT.read_text(encoding="utf-8"), combined.render())
        self.assertEqual(combined.render(), combined.render())
