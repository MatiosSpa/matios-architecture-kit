"""Optional UML module contracts: notation, editability and reproducibility."""
import json
import hashlib
from pathlib import Path
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_uml
import export_drawio
import package_uml
from validate import decode, library, check_graph

MODULE = build_uml.MODULE


def cells(graph):
    result = {}
    for node in graph.find("root"):
        cell = node if node.tag == "mxCell" else node.find("mxCell")
        result[node.get("id") or cell.get("id")] = cell
    return result


def style(cell):
    return dict(p.split("=", 1) for p in cell.get("style", "").split(";") if "=" in p)


class UmlTests(unittest.TestCase):
    def test_signature_decoration_preserves_connection_targets(self):
        for entry in library(MODULE / "MATIOS_UML2.xml"):
            graph = decode(entry)
            nodes = cells(graph)
            decorations = {key for key, cell in nodes.items() if cell.get("umlKind") == "decoration"}
            for key in decorations:
                self.assertEqual("0", style(nodes[key]).get("connectable"), key)
                self.assertEqual("0", nodes[key].get("connectable"), key)
            for cell in nodes.values():
                if cell.get("edge") == "1":
                    self.assertNotIn(cell.get("source"), decorations)
                    self.assertNotIn(cell.get("target"), decorations)
            for cell in nodes.values():
                if cell.get("vertex") == "1":
                    geometry = cell.find("mxGeometry")
                    self.assertGreater(float(geometry.get("width", "1")), 0)
                    self.assertGreater(float(geometry.get("height", "1")), 0)
        for theme in build_uml.THEMES:
            graph = ET.fromstring(build_uml.sample("class", "es", theme))
            nodes = cells(graph.find("diagram/mxGraphModel"))
            self.assertEqual("order", nodes["order-name"].get("parent"))
            self.assertEqual("order", nodes["order-attributes"].get("parent"))
            self.assertEqual("order", nodes["order-operations"].get("parent"))
            self.assertEqual(("order", "line"), (nodes["owns"].get("source"), nodes["owns"].get("target")))

    def test_png_scale_guard_rejects_cropped_render(self):
        from PIL import Image, ImageDraw
        source = ROOT / "samples/en/uml2/class/light/architecture.drawio"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cropped.png"
            canvas = Image.new("RGB", (2700, 2700), "white")
            ImageDraw.Draw(canvas).rectangle((120, 36, 407, 47), fill="#7951C6")
            canvas.save(path)
            with self.assertRaisesRegex(ValueError, "scale/crop mismatch"):
                build_uml.validate_signature_output(source, path, "png")

    def test_reserved_codec_identifier_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unsafe native cell identifier"):
            build_uml.Graph().node("fork-join", "join", "", 0, 0)

    def test_library_and_opt_in_configuration(self):
        entries = library(MODULE / "MATIOS_UML2.xml")
        self.assertEqual(136, len(entries))
        self.assertEqual(136, len({e["id"] for e in entries}))
        kinds = set()
        for entry in entries:
            graph = decode(entry)
            check_graph(graph)
            kinds.update(c.get("umlKind") for c in graph.iter("mxCell"))
            self.assertFalse(any("image=" in c.get("style", "") for c in graph.iter("mxCell")))
            for obj in graph.findall("root/object"):
                self.assertEqual(obj.get("label_en"), obj.get("label"))
                self.assertTrue(all(obj.get("label_"+lang) is not None for lang in ("en", "es", "pt", "pt-br")))
        self.assertTrue(set(build_uml.SHAPES) <= kinds)
        self.assertTrue(set(build_uml.EDGES) <= kinds)
        cfg = json.loads((MODULE / "MATIOS_UML2_Configuration.json").read_text(encoding="utf-8"))
        self.assertEqual(["matios-uml2"], [e["id"] for e in cfg["libraries"][0]["entries"]])
        self.assertEqual(entries, cfg["libraries"][0]["entries"][0]["libs"][0]["data"])
        base = json.loads((ROOT / "MATIOS_DrawIO_Configuration.json").read_text())
        self.assertEqual(["matios-core", "matios-c4"], [e["id"] for e in base["libraries"][0]["entries"]])
        enumeration = next(e for e in entries if e["id"] == "uml2-enumeration-light")
        enum_cells = cells(decode(enumeration))
        self.assertIn("uml2-enumeration-literals", enum_cells)
        self.assertNotIn("uml2-enumeration-operations", enum_cells)

    def test_uml_arrow_semantics(self):
        entries = {e["id"]: e for e in library(MODULE / "MATIOS_UML2.xml")}
        expected = {
            "generalization": {"endArrow": "block", "endFill": "0"},
            "realization": {"endArrow": "block", "endFill": "0", "dashed": "1"},
            "composition": {"startArrow": "diamond", "startFill": "1", "endArrow": "none"},
            "aggregation": {"startArrow": "diamond", "startFill": "0"},
            "dependency": {"endArrow": "open", "dashed": "1"},
            "sync-message": {"endArrow": "block", "endFill": "1"},
            "async-message": {"endArrow": "open", "endFill": "0"},
            "return-message": {"endArrow": "open", "dashed": "1"},
            "extension": {"endArrow": "block", "endFill": "1"},
            "connector": {"endArrow": "none"},
            "link": {"endArrow": "none"},
            "profile-application": {"endArrow": "open", "dashed": "1"},
            "duration-constraint": {"startArrow": "open", "endArrow": "open"},
        }
        for theme in build_uml.THEMES:
            for kind, properties in expected.items():
                graph = decode(entries[f"uml2-{kind}-{theme}"])
                edge = next(c for c in graph.iter("mxCell") if c.get("edge") == "1")
                for key, value in properties.items():
                    self.assertEqual(value, style(edge).get(key), (theme, kind, key))

    def test_sample_topology_and_localization(self):
        manifest = json.loads((MODULE / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(96, len(manifest["examples"]))
        self.assertEqual(14, manifest["diagramFamilies"])
        self.assertEqual(16, manifest["scenarios"])
        self.assertEqual(set(build_uml.FAMILIES.values()), {i["family"] for i in manifest["examples"]})
        for item in manifest["examples"]:
            path = MODULE / item["path"]
            self.assertEqual(path.read_bytes(), path.with_suffix(".xml").read_bytes())
            graph = ET.parse(path).find("diagram/mxGraphModel")
            check_graph(graph)
            nodes = cells(graph)
            self.assertIn(build_uml.TITLES[item["type"]][item["language"]], nodes["title"].get("value"))
            for cell in nodes.values():
                if cell.get("edge") == "1":
                    free = cell.get("id", "").endswith("-axis") or cell.get("umlKind") in ("timing-trace", "duration-constraint")
                    if free:
                        for endpoint in ("sourcePoint", "targetPoint"):
                            self.assertIsNotNone(cell.find(f"mxGeometry/mxPoint[@as='{endpoint}']"))
                    else:
                        self.assertIn(cell.get("source"), nodes)
                        self.assertIn(cell.get("target"), nodes)
            if item["type"] == "class":
                self.assertEqual(("order", "line"), (nodes["owns"].get("source"), nodes["owns"].get("target")))
                self.assertEqual(("sqlrepo", "repo"), (nodes["implements"].get("source"), nodes["implements"].get("target")))
                self.assertEqual("1..*", nodes["part-count"].get("value"))
            if item["type"] == "use-case":
                self.assertEqual(("checkout", "validate"), (nodes["required"].get("source"), nodes["required"].get("target")))
                self.assertEqual(("discount", "checkout"), (nodes["optional"].get("source"), nodes["optional"].get("target")))
            if item["type"] == "deployment":
                self.assertEqual("web-node", nodes["web-artifact"].get("parent"))
            if item["type"] == "activity":
                edges = [c for c in nodes.values() if c.get("edge") == "1"]
                self.assertEqual(2, sum(c.get("source") == "fork" for c in edges))
                self.assertEqual(2, sum(c.get("target") == "synchronize" for c in edges))

    def test_generated_sources_are_reproducible(self):
        with tempfile.TemporaryDirectory() as tmp:
            destination = Path(tmp)
            build_uml.generate(destination)
            for path in destination.rglob("*"):
                if path.is_file():
                    self.assertEqual(path.read_bytes(), (ROOT / path.relative_to(destination)).read_bytes(), str(path))

    def test_extended_family_notation(self):
        for lang in build_uml.LANGUAGES:
            for theme in build_uml.THEMES:
                def sample(slug):
                    return cells(ET.fromstring(build_uml.sample(slug, lang, theme)).find("diagram/mxGraphModel"))
                objects = sample("object")
                self.assertEqual("4", style(objects["order-instance-name"])["fontStyle"])
                self.assertIn("total = 120.00", objects["order-instance-slots"].get("value"))
                self.assertNotIn("order-instance-operations", objects)
                structure = sample("composite-structure")
                for ident in ("controller-part", "store-part", "public-port"):
                    self.assertEqual("checkout-structure", structure[ident].get("parent"))
                self.assertEqual("controller-part", structure["controller-in"].get("parent"))
                self.assertEqual(("public-port", "controller-in"), tuple(structure["delegation"].get(k) for k in ("source", "target")))
                communication = sample("communication")
                self.assertEqual(["1", "1.1", "1.2"], [communication[k].get("value").split(":")[0] for k in ("message-one", "message-save", "message-reply")])
                profile = sample("profile")
                self.assertEqual(("service-stereotype", "component-metaclass"), tuple(profile["extends-metaclass"].get(k) for k in ("source", "target")))
                self.assertEqual(("orders-model", "service-profile"), tuple(profile["apply-profile"].get(k) for k in ("source", "target")))
                self.assertIn("«Service»", profile["tagged-service-name"].get("value"))
                overview = sample("interaction-overview")
                self.assertEqual("ref", overview["validate-ref-operator"].get("value"))
                self.assertEqual("[else]", overview["overview-invalid"].get("value"))
                state = sample("composite-state")
                self.assertEqual("fulfillment", state["fulfillment-region"].get("parent"))
                self.assertEqual("fulfillment-region", state["packing"].get("parent"))
                self.assertEqual("H", state["resume-history"].get("value"))
                self.assertEqual("", state["complete-composite"].get("value"))
                sequence = sample("sequence-fragments")
                self.assertEqual("retry-loop", sequence["result-alt"].get("parent"))
                self.assertEqual("alt", sequence["result-alt-operator"].get("value"))
                self.assertEqual("[else]", sequence["result-alt-operand"].get("value"))
                timing = sample("timing")
                transitions = []
                for ident in ("payment-timing-trace", "stock-timing-trace"):
                    geom = timing[ident].find("mxGeometry")
                    points = [geom.find("mxPoint[@as='sourcePoint']"), *geom.findall("Array/mxPoint"), geom.find("mxPoint[@as='targetPoint']")]
                    xs = [float(p.get("x")) for p in points]
                    self.assertEqual(xs, sorted(xs))
                    self.assertEqual(xs[1], xs[2])
                    transitions.append(xs[1])
                self.assertEqual(180, transitions[1]-transitions[0])
                self.assertEqual("{180 ms}", timing["duration"].get("value"))

    def test_preview_quality_and_label_preservation(self):
        normalize = lambda text: " ".join(text.split())
        for path in ROOT.glob("samples/*/uml2/*/*/architecture.drawio"):
            with self.subTest(path=str(path)):
                export_drawio.check_image(path.with_suffix(".png"), "png")
                build_uml.validate_signature_output(path, path.with_suffix(".png"), "png")
                export_drawio.check_image(path.with_suffix(".svg"), "svg")
                graph = ET.parse(path).find("diagram/mxGraphModel")
                svg = ET.parse(path.with_suffix(".svg")).getroot()
                self.assertLessEqual(float(svg.get("viewBox").split()[2]), 1000)
                self.assertEqual(graph.get("background"), svg.find("{http://www.w3.org/2000/svg}rect[@id='matios-background']").get("fill"))
                rendered = {e.get("data-cell-id"): normalize(" ".join(t.text or "" for t in e.iter("{http://www.w3.org/2000/svg}text")))
                            for e in svg.iter() if e.get("data-cell-id")}
                for cell in graph.iter("mxCell"):
                    if cell.get("value"):
                        self.assertIn(normalize(cell.get("value")), rendered.get(cell.get("id"), ""), cell.get("id"))
                self.assertGreaterEqual(min(float(e.get("font-size").removesuffix("px")) for e in svg.iter() if e.get("font-size")), 18)

    def test_documentation_and_gallery_links(self):
        files = list(MODULE.rglob("*.md")) + [MODULE / "gallery.html"]
        for path in files:
            for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"', path.read_text(encoding="utf-8")):
                link = next(s for s in pair if s).split("#")[0]
                if link and not link.startswith(("http:", "https:", "mailto:")):
                    self.assertTrue((path.parent / link).exists(), (path, link))

    def test_preview_package_integrity_and_reproducibility(self):
        shipped = ROOT / "dist/MATIOS_UML2_preview.zip"
        self.assertEqual(hashlib.sha256(shipped.read_bytes()).hexdigest(), shipped.with_suffix(".zip.sha256").read_text().split()[0])
        with tempfile.TemporaryDirectory() as tmp:
            a = package_uml.package(Path(tmp) / "a.zip")
            b = package_uml.package(Path(tmp) / "b.zip")
            self.assertEqual(a.read_bytes(), b.read_bytes())
            with zipfile.ZipFile(a) as generated, zipfile.ZipFile(shipped) as existing:
                self.assertIsNone(existing.testzip())
                self.assertEqual(generated.namelist(), existing.namelist())
                for name in existing.namelist():
                    self.assertNotIn("..", Path(name).parts)
                    self.assertFalse(Path(name).is_absolute())
                    source = (ROOT / name).read_bytes()
                    expected = source if name.endswith(".png") else source.replace(b"\r\n", b"\n")
                    self.assertEqual(expected, existing.read(name), name)
                self.assertNotIn(b"\r\n", existing.read("LICENSE"))


if __name__ == "__main__":
    unittest.main()
