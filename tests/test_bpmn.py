"""BPMN notation, scope, native editability, export and delivery contracts."""
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import build_bpmn as bpmn
import bpmn_shapes
import export_drawio
import package_bpmn
from validate import library, decode, check_graph


def cells(graph):
    return {(n.get("id") or n.find("mxCell").get("id")): n if n.tag=="mxCell" else n.find("mxCell") for n in graph.find("root")}


def style(cell):
    return dict(p.split("=",1) for p in cell.get("style","").split(";") if "=" in p)


def scope(nodes, ident):
    node=nodes[ident]
    parent=node.get("parent")
    # A boundary event belongs to the scope surrounding its attached activity.
    if node.get("bpmnKind","").startswith("boundary-"):
        parent=nodes[parent].get("parent")
    while parent not in (None,"0","1"):
        current=nodes[parent]
        if current.get("bpmnKind") in ("pool","expanded-subprocess","event-subprocess","transaction","ad-hoc-subprocess"):
            return parent
        parent=current.get("parent")
    return "1"


def participant(nodes, ident):
    while ident not in (None,"0","1"):
        node=nodes[ident]
        if node.get("bpmnKind") in ("pool","black-box-pool"):
            return ident
        ident=node.get("parent")
    return None


def validate_scopes(graph):
    nodes=cells(graph)
    for ident,edge in nodes.items():
        if edge.get("edge")!="1" or edge.get("bpmnKind")=="decoration":
            continue
        source,target=edge.get("source"),edge.get("target")
        if source not in nodes or target not in nodes:
            raise ValueError(f"Missing native terminal: {ident}")
        kind=edge.get("bpmnKind")
        sk,tk=nodes[source].get("bpmnKind",""),nodes[target].get("bpmnKind","")
        if kind in ("sequence-flow","default-flow","conditional-flow"):
            if scope(nodes,source)!=scope(nodes,target):
                raise ValueError(f"Sequence crosses process scope: {ident}")
            if sk.startswith("end-") or tk.startswith(("start-","event-start-","boundary-")):
                raise ValueError(f"Invalid event direction: {ident}")
            if "event-subprocess" in (sk,tk) or "compensation-task" in (sk,tk):
                raise ValueError(f"Handler on normal sequence: {ident}")
            if sk=="gateway-event-based" and (kind!="sequence-flow" or edge.get("value") or not (tk.startswith("catch-") or tk=="receive-task")):
                raise ValueError(f"Invalid event race route: {ident}")
        if kind=="message-flow":
            a,c=participant(nodes,source),participant(nodes,target)
            if not a or not c or a==c:
                raise ValueError(f"Message must cross participants: {ident}")
        if kind=="conversation-link":
            if sum("conversation" in k for k in (sk,tk))!=1 or not any(k in ("pool","black-box-pool") for k in (sk,tk)):
                raise ValueError(f"Invalid conversation link: {ident}")
    return nodes


class BpmnTests(unittest.TestCase):
    def test_library_inventory_and_optional_configuration(self):
        entries=library(bpmn.MODULE/"MATIOS_BPMN.xml")
        self.assertEqual(222,len(entries));self.assertEqual(222,len({e['id'] for e in entries}))
        self.assertEqual((103,62,8),(len(bpmn_shapes.SHAPES),len(bpmn_shapes.EVENTS),len(bpmn_shapes.EDGES)))
        cfg=json.loads((bpmn.MODULE/"MATIOS_BPMN_Configuration.json").read_text(encoding="utf-8"))
        self.assertEqual(["matios-bpmn"],[e["id"] for e in cfg["libraries"][0]["entries"]])
        self.assertEqual(entries,cfg["libraries"][0]["entries"][0]["libs"][0]["data"])
        for entry in entries:
            graph=decode(entry);check_graph(graph)
            for node in graph.iter("mxCell"):
                self.assertNotIn("image=",node.get("style",""))
                self.assertNotIn("shape=mxgraph.",node.get("style",""))
                self.assertIsNone(node.get("umlKind"))
                if node.get("bpmnKind") in ("decoration","label"):
                    self.assertEqual("0",node.get("connectable"))
                if node.get("vertex")=="1":
                    geom=node.find("mxGeometry")
                    self.assertGreater(float(geom.get("width","1")),0)
                    self.assertGreater(float(geom.get("height","1")),0)

    def test_event_contexts_rings_and_filled_markers(self):
        entries={e['id']:e for e in library(bpmn.MODULE/"MATIOS_BPMN.xml")}
        for theme in bpmn.THEMES:
            for kind,(context,trigger,_) in bpmn_shapes.EVENTS.items():
                nodes=cells(decode(entries[f"bpmn-{kind}-{theme}"]))
                ident="bpmn-"+kind; outer=nodes[ident]; settings=style(outer)
                self.assertEqual(trigger,outer.get("eventTrigger"))
                self.assertEqual("throw" if context in ("throw","end") else "catch",outer.get("eventDirection"))
                self.assertEqual("1" if "noninterrupt" in context else None,settings.get("dashed"))
                self.assertEqual(context in ("catch","throw","boundary","boundary-noninterrupt"),ident+"-inner" in nodes)
                self.assertEqual(4.5 if context=="end" else 1.8,float(settings["strokeWidth"]))
                if trigger=="message":
                    self.assertEqual(context not in ("throw","end"),style(nodes[ident+"-marker-box"])["fillColor"]=="none")
            for invalid in ("boundary-noninterrupt-error","boundary-noninterrupt-cancel","catch-error","catch-cancel","start-error","end-timer"):
                self.assertNotIn(f"bpmn-{invalid}-{theme}",entries)

    def test_flow_marker_semantics(self):
        expected={"sequence-flow":{"endArrow":"block","endFill":"1"},
                  "message-flow":{"startArrow":"oval","startFill":"0","endArrow":"block","endFill":"0","dashed":"1"},
                  "conditional-flow":{"startArrow":"diamond","startFill":"0"},"default-flow":{"startArrow":"dash"},
                  "data-association":{"endArrow":"open","dashed":"1","dashPattern":"1 4"},
                  "conversation-link":{"shape":"link","endArrow":"none","width":"4"}}
        entries={e['id']:e for e in library(bpmn.MODULE/"MATIOS_BPMN.xml")}
        for theme in bpmn.THEMES:
            for kind,properties in expected.items():
                nodes=cells(decode(entries[f"bpmn-{kind}-{theme}"]))
                for key,value in properties.items():
                    self.assertEqual(value,style(nodes["bpmn-"+kind]).get(key))

    def test_samples_scopes_and_special_handlers(self):
        manifest=json.loads((bpmn.MODULE/"manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(96,len(manifest["examples"]))
        self.assertEqual({"process","collaboration","choreography","conversation"},set(manifest["views"]))
        for item in manifest["examples"]:
            source=bpmn.MODULE/item["path"]
            self.assertEqual(source.read_bytes(),source.with_suffix(".xml").read_bytes())
            graph=ET.parse(source).find("diagram/mxGraphModel");check_graph(graph)
            nodes=validate_scopes(graph)
            self.assertIn(bpmn.TITLES[item["type"]][item["language"]],nodes["title"].get("value"))
            for node in nodes.values():
                kind=node.get("bpmnKind","")
                if kind.startswith("boundary-"):
                    self.assertIn(nodes[node.get("parent")].get("bpmnKind"),bpmn_shapes.ACTIVITIES)
                if kind=="boundary-cancel":
                    self.assertEqual("transaction",nodes[node.get("parent")].get("bpmnKind"))
                if kind=="end-cancel":
                    self.assertEqual("transaction",nodes[scope(nodes,node.get("id"))].get("bpmnKind"))
            if item["type"]=="compensation":
                self.assertEqual("charge",nodes["trigger-refund"].get("activityRef"))
                self.assertEqual(("charge-compensation","refund"),tuple(nodes["compensation-handler"].get(k) for k in ("source","target")))
            if item["type"]=="boundary-timeout":
                self.assertEqual("false",nodes["reminder"].get("interrupting"))
                self.assertEqual("true",nodes["deadline"].get("interrupting"))
            if item["type"]=="event-subprocess":
                self.assertEqual("audit-handler",nodes["audit-signal"].get("parent"))
                self.assertEqual("false",nodes["audit-signal"].get("interrupting"))

    def test_scope_guard_rejects_invalid_process_and_message_routes(self):
        graph=ET.fromstring(bpmn.sample("collaboration","en","light")).find("diagram/mxGraphModel")
        nodes=cells(graph)
        nodes["order-message"].set("bpmnKind","sequence-flow")
        with self.assertRaisesRegex(ValueError,"Sequence crosses process scope"):
            validate_scopes(graph)
        nodes["order-message"].set("bpmnKind","message-flow")
        nodes["order-message"].set("target","receive-confirmation")
        with self.assertRaisesRegex(ValueError,"Message must cross participants"):
            validate_scopes(graph)

    def test_sources_are_reproducible(self):
        with tempfile.TemporaryDirectory() as temp:
            output=Path(temp);bpmn.generate(output)
            for source in output.rglob("*"):
                if source.is_file():
                    self.assertEqual(source.read_bytes(),(bpmn.MODULE/source.relative_to(output)).read_bytes())

    def test_previews_keep_vector_text_and_raster_scale(self):
        normalize=lambda value:" ".join(value.split())
        for path in bpmn.MODULE.glob("samples/*/*/architecture.drawio"):
            with self.subTest(path=str(path)):
                export_drawio.check_image(path.with_suffix(".png"),"png")
                bpmn.validate_signature_output(path,path.with_suffix(".png"),"png")
                export_drawio.check_image(path.with_suffix(".svg"),"svg")
                svg=ET.parse(path.with_suffix(".svg")).getroot()
                graph=ET.parse(path).find("diagram/mxGraphModel")
                self.assertLessEqual(float(svg.get("viewBox").split()[2]),1100)
                self.assertEqual(graph.get("background"),svg.find("{http://www.w3.org/2000/svg}rect[@id='matios-background']").get("fill"))
                rendered={e.get("data-cell-id"):normalize(" ".join(t.text or "" for t in e.iter("{http://www.w3.org/2000/svg}text"))) for e in svg.iter() if e.get("data-cell-id")}
                for cell in graph.iter("mxCell"):
                    if cell.get("value"):
                        self.assertIn(normalize(cell.get("value")),rendered.get(cell.get("id"),""),cell.get("id"))
                self.assertGreaterEqual(min(float(e.get("font-size").removesuffix("px")) for e in svg.iter() if e.get("font-size")),18)

    def test_documentation_and_gallery_links(self):
        for path in [*bpmn.MODULE.rglob("*.md"),bpmn.MODULE/"gallery.html"]:
            for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"',path.read_text(encoding="utf-8")):
                link=next(s for s in pair if s).split("#")[0]
                if link and not link.startswith(("http:","https:","mailto:")):
                    self.assertTrue((path.parent/link).exists(),(path,link))

    def test_package_integrity_and_reproducibility(self):
        shipped=ROOT/"dist/MATIOS_BPMN_preview.zip"
        self.assertEqual(hashlib.sha256(shipped.read_bytes()).hexdigest(),shipped.with_suffix(".zip.sha256").read_text().split()[0])
        with tempfile.TemporaryDirectory() as temp:
            a=package_bpmn.package(Path(temp)/"a.zip");c=package_bpmn.package(Path(temp)/"b.zip")
            self.assertEqual(a.read_bytes(),c.read_bytes());self.assertEqual(a.read_bytes(),shipped.read_bytes())
            with zipfile.ZipFile(shipped) as archive:
                self.assertIsNone(archive.testzip())
                for name in archive.namelist():
                    self.assertFalse(Path(name).is_absolute());self.assertNotIn("..",Path(name).parts)
                    self.assertEqual(package_bpmn.archive_bytes(ROOT/name),archive.read(name))


if __name__=="__main__":
    unittest.main()
