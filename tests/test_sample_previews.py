"""Regression checks for readable, genuinely vector sample previews."""
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import export_drawio
import layout_samples


def semantics(path):
    result = []
    for graph in ET.parse(path).getroot().iter("mxGraphModel"):
        for node in graph.find("root"):
            cell = node if node.tag == "mxCell" else node.find("mxCell")
            result.append((node.get("id") or cell.get("id"), cell.get("parent"),
                           cell.get("source"), cell.get("target"), cell.get("edge"),
                           cell.get("vertex"), cell.get("value"),
                           {k: v for k, v in node.attrib.items() if k.startswith("label")}))
    return result


class PreviewTests(unittest.TestCase):
    def test_all_exports_are_vector_and_high_density(self):
        paths = sorted((ROOT / "samples").glob("*/*/architecture.drawio"))
        self.assertEqual(66, len(paths))
        for path in paths:
            with self.subTest(sample=str(path.relative_to(ROOT))):
                export_drawio.check_image(path.with_suffix(".png"), "png")
                export_drawio.check_image(path.with_suffix(".svg"), "svg")
                svg = ET.parse(path.with_suffix(".svg")).getroot()
                width = float(svg.get("viewBox").split()[2])
                self.assertLessEqual(width, 1100, "Wide layouts make README labels too small")
                sizes = [float(e.get("font-size").removesuffix("px"))
                         for e in svg.iter() if "font-size" in e.attrib]
                self.assertTrue(sizes)
                self.assertGreaterEqual(min(sizes), 16.5)
                for element in svg.iter():
                    if "font-family" in element.attrib:
                        self.assertIn("sans-serif", element.get("font-family"))
                background = svg.find("{http://www.w3.org/2000/svg}rect[@id='matios-background']")
                self.assertIsNotNone(background, "An opaque background preserves dark/light contrast")
                expected = ET.parse(path).find("./diagram/mxGraphModel").get("background", "#FFFFFF")
                self.assertEqual(expected, background.get("fill"))
                self.assertEqual(path.read_bytes(), path.with_suffix(".xml").read_bytes())

    def test_exports_preserve_every_sample_label(self):
        normalize = lambda value: " ".join(value.split())
        for path in sorted((ROOT / "samples").glob("*/*/architecture.drawio")):
            svg = ET.parse(path.with_suffix(".svg"))
            rendered = {element.get("data-cell-id"): normalize(" ".join(
                text.text or "" for text in element.iter("{http://www.w3.org/2000/svg}text")))
                for element in svg.iter() if element.get("data-cell-id")}
            for graph in ET.parse(path).getroot().iter("mxGraphModel"):
                for node in graph.find("root"):
                    cell = node if node.tag == "mxCell" else node.find("mxCell")
                    label = node.get("label", cell.get("value", ""))
                    if not label:
                        continue
                    cell_id = node.get("id") or cell.get("id")
                    with self.subTest(sample=str(path.relative_to(ROOT)), cell=cell_id):
                        self.assertIn(normalize(export_drawio.plain_label(label)), rendered.get(cell_id, ""))

    def test_layout_is_repeatable_and_preserves_semantics(self):
        with tempfile.TemporaryDirectory() as temporary:
            for path in sorted((ROOT / "samples").glob("*/*/architecture.drawio")):
                with self.subTest(sample=str(path.relative_to(ROOT))):
                    target = Path(temporary) / path.parent.parent.name / path.parent.name / path.name
                    target.parent.mkdir(parents=True)
                    shutil.copyfile(path, target)
                    before = semantics(target)
                    digest = hashlib.sha256(target.read_bytes()).digest()
                    layout_samples.layout(target)
                    self.assertEqual(before, semantics(target))
                    self.assertEqual(digest, hashlib.sha256(target.read_bytes()).digest())

    def test_plain_svg_label_preserves_text_and_line_breaks(self):
        self.assertEqual("«interface»\nCertificateService & API",
                         export_drawio.plain_label("«interface»<br>CertificateService &amp; API"))

    def test_dark_labels_have_readable_contrast(self):
        def luminance(color):
            channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
            channels = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in channels]
            return sum(v * weight for v, weight in zip(channels, (.2126, .7152, .0722)))
        background = luminance("#26374A")
        for path in (ROOT / "samples").glob("*/*-dark/architecture.drawio"):
            for cell in ET.parse(path).iter("mxCell"):
                if not cell.get("value"):
                    continue
                color = layout_samples.style(cell).get("fontColor")
                if color:
                    with self.subTest(sample=str(path.relative_to(ROOT)), cell=cell.get("id")):
                        self.assertGreaterEqual((luminance(color) + .05) / (background + .05), 4.5)
            for element in ET.parse(path.with_suffix(".svg")).iter():
                if element.get("font-size") and element.get("fill", "").startswith("#"):
                    self.assertGreaterEqual((luminance(element.get("fill")) + .05) / (background + .05), 4.5)

    def test_failed_export_preserves_existing_images(self):
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "en" / "example" / "architecture.drawio"
            source.parent.mkdir(parents=True)
            source.write_text("<mxfile/>", encoding="utf-8")
            for extension in ("png", "svg"):
                source.with_suffix("." + extension).write_bytes(b"existing image")
            failure = subprocess.CompletedProcess([], 1, "", "export failed")
            with mock.patch.object(export_drawio, "prepare_source", side_effect=shutil.copyfile), \
                 mock.patch.object(export_drawio.subprocess, "run", return_value=failure):
                with self.assertRaisesRegex(RuntimeError, "export failed"):
                    export_drawio.export("drawio", [source])
            for extension in ("png", "svg"):
                self.assertEqual(b"existing image", source.with_suffix("." + extension).read_bytes())


if __name__ == "__main__":
    unittest.main()
