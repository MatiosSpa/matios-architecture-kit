"""Build the optional UML 2.x library and fictional, editable sample diagrams.

This generator owns only src/Matios.Architecture.Kit.UML2. It never rewrites
Core/C4, root configuration or the historical installer. Standard library only.
"""
import argparse
import base64
import copy
import html
import json
from pathlib import Path
import urllib.parse
import xml.etree.ElementTree as ET
import zlib
import uml_extended

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "src/Matios.Architecture.Kit.UML2"
LANGUAGES = ("en", "es", "pt")
THEMES = ("light", "dark")


def tr(en, es=None, pt=None):
    return dict(zip(LANGUAGES, (en, es or en, pt or en)))


TITLES = {
    "class": tr("Class diagram", "Diagrama de clases", "Diagrama de classes"),
    "sequence": tr("Sequence diagram", "Diagrama de secuencia", "Diagrama de sequência"),
    "use-case": tr("Use case diagram", "Casos de uso", "Casos de uso"),
    "state": tr("State machine", "Máquina de estados", "Máquina de estados"),
    "activity": tr("Activity diagram", "Diagrama de actividades", "Diagrama de atividades"),
    "component": tr("Component diagram", "Diagrama de componentes", "Diagrama de componentes"),
    "package": tr("Package diagram", "Diagrama de paquetes", "Diagrama de pacotes"),
    "deployment": tr("Deployment diagram", "Diagrama de despliegue", "Diagrama de implantação"),
}

# UML semantics live in these native edge styles, not in decorative images.
EDGES = {
    "association": "endArrow=none;",
    "directed-association": "endArrow=open;endFill=0;",
    "generalization": "endArrow=block;endFill=0;",
    "realization": "endArrow=block;endFill=0;dashed=1;",
    "dependency": "endArrow=open;endFill=0;dashed=1;",
    "aggregation": "startArrow=diamond;startFill=0;endArrow=none;",
    "composition": "startArrow=diamond;startFill=1;endArrow=none;",
    "include": "endArrow=open;endFill=0;dashed=1;",
    "extend": "endArrow=open;endFill=0;dashed=1;",
    "sync-message": "endArrow=block;endFill=1;",
    "async-message": "endArrow=open;endFill=0;",
    "return-message": "endArrow=open;endFill=0;dashed=1;",
    "control-flow": "endArrow=open;endFill=0;",
    "transition": "endArrow=open;endFill=0;",
    "communication-path": "endArrow=none;",
}
EDGE_NAMES = {
    "association": tr("Association", "Asociación", "Associação"),
    "directed-association": tr("Navigable association", "Asociación navegable", "Associação navegável"),
    "generalization": tr("Generalization", "Generalización", "Generalização"),
    "realization": tr("Realization", "Realización", "Realização"),
    "dependency": tr("Dependency", "Dependencia", "Dependência"),
    "aggregation": tr("Shared aggregation", "Agregación compartida", "Agregação compartilhada"),
    "composition": tr("Composition", "Composición", "Composição"),
    "include": tr("Include", "Inclusión", "Inclusão"),
    "extend": tr("Extend", "Extensión", "Extensão"),
    "sync-message": tr("Synchronous call", "Llamada síncrona", "Chamada síncrona"),
    "async-message": tr("Asynchronous message", "Mensaje asíncrono", "Mensagem assíncrona"),
    "return-message": tr("Reply", "Respuesta", "Resposta"),
    "control-flow": tr("Control flow", "Flujo de control", "Fluxo de controle"),
    "transition": tr("Transition", "Transición", "Transição"),
    "communication-path": tr("Communication path", "Ruta de comunicación", "Caminho de comunicação"),
}
SHAPES = {
    "class": (tr("Class", "Clase", "Classe"), 340, 240),
    "abstract-class": (tr("Abstract class", "Clase abstracta", "Classe abstrata"), 340, 240),
    "interface": (tr("Interface", "Interfaz", "Interface"), 340, 240),
    "enumeration": (tr("Enumeration", "Enumeración", "Enumeração"), 340, 240),
    "actor": (tr("Actor", "Actor", "Ator"), 90, 130),
    "use-case": (tr("Use case", "Caso de uso", "Caso de uso"), 240, 100),
    "boundary": (tr("System boundary", "Límite del sistema", "Limite do sistema"), 360, 280),
    "lifeline": (tr("participant : Type", "participante : Tipo", "participante : Tipo"), 180, 460),
    "activation": (tr("Execution", "Ejecución", "Execução"), 24, 140),
    "fragment": (tr("Combined fragment", "Fragmento combinado", "Fragmento combinado"), 380, 240),
    "state": (tr("State", "Estado", "Estado"), 250, 100),
    "initial": (tr("Initial", "Inicial", "Inicial"), 32, 32),
    "final": (tr("Final", "Final", "Final"), 38, 38),
    "choice": (tr("Choice", "Elección", "Escolha"), 72, 72),
    "action": (tr("Action", "Acción", "Ação"), 250, 90),
    "decision": (tr("Decision / merge", "Decisión / fusión", "Decisão / mesclagem"), 80, 80),
    "fork-join": (tr("Fork / join", "Bifurcación / unión", "Bifurcação / junção"), 300, 12),
    "partition": (tr("Partition", "Partición", "Partição"), 360, 480),
    "component": (tr("Component", "Componente", "Componente"), 280, 140),
    "port": (tr("Port", "Puerto", "Porta"), 24, 24),
    "provided-interface": (tr("Provided interface", "Interfaz provista", "Interface fornecida"), 40, 40),
    "package": (tr("Package", "Paquete", "Pacote"), 300, 180),
    "node": (tr("Node", "Nodo", "Nó"), 320, 200),
    "artifact": (tr("Artifact", "Artefacto", "Artefato"), 250, 110),
    "note": (tr("Comment", "Comentario", "Comentário"), 300, 130),
}

# Accent, light tint, dark tint and readable dark-theme accent.
SIGNATURE = {
    "system": ("#2563EB", "#E8EFFD", "#203457", "#9DC4FF"),
    "service": ("#7951C6", "#EEE8FA", "#2C2947", "#C3AFF1"),
    "data": ("#008C77", "#E1F3ED", "#193C3C", "#5AD9C1"),
    "infrastructure": ("#007FA5", "#E2F2F7", "#1B3549", "#81D7EC"),
    "exception": ("#CD4C54", "#FBEAED", "#482A38", "#FFADB5"),
    "note": ("#C17B18", "#FFF3D9", "#403525", "#F5CE83"),
}


class Graph:
    def __init__(self, lang="en", theme="light", localized=False):
        self.lang, self.theme, self.localized = lang, theme, localized
        self.bg = "#151F2F" if theme == "dark" else "#FFFFFF"
        self.fill = "#202D40" if theme == "dark" else "#FFFFFF"
        self.ink = "#F1F5F9" if theme == "dark" else "#182A42"
        self.accent = "#7DC8FF" if theme == "dark" else "#2563EB"
        self.line = "#40516A" if theme == "dark" else "#DCE3ED"
        self.muted = "#B6C6D9" if theme == "dark" else "#52647A"
        self.model = ET.Element("mxGraphModel", background=self.bg, page="0", grid="1",
                                gridSize="10", connect="1", arrows="1", math="0", shadow="0")
        self.root = ET.SubElement(self.model, "root")
        ET.SubElement(self.root, "mxCell", id="0")
        ET.SubElement(self.root, "mxCell", id="1", parent="0")

    def cell(self, ident, label, style, parent="1", **flags):
        # mxCodec lookups can collide with inherited JavaScript array members.
        if ident in {"join", "length", "constructor", "__proto__", "map", "filter", "push", "pop", "toString"}:
            raise ValueError(f"Unsafe native cell identifier: {ident}")
        attrs = {"id": ident, "parent": parent, "style": style, **{k: str(v) for k, v in flags.items()}}
        if isinstance(label, dict):
            if self.localized:
                attrs.pop("id")
                wrapper = ET.SubElement(self.root, "object", id=ident, label=label[self.lang],
                                        label_en=label["en"], label_es=label["es"], label_pt=label["pt"],
                                        **{"label_pt-br": label["pt"]})
                return ET.SubElement(wrapper, "mxCell", attrs)
            label = label[self.lang]
        return ET.SubElement(self.root, "mxCell", {**attrs, "value": label})

    def vertex(self, ident, label, x, y, w, h, style="", parent="1", kind="label"):
        base = (f"html=0;whiteSpace=wrap;fontFamily=Arial;fontSize=20;fontColor={self.ink};"
                f"fillColor={self.fill};strokeColor={self.accent};strokeWidth=2;spacing=8;")
        cell = self.cell(ident, label, base + style, parent, vertex="1", umlKind=kind)
        if kind in ("label", "decoration"):
            cell.set("connectable", "0")
        ET.SubElement(cell, "mxGeometry", x=str(x), y=str(y), width=str(w), height=str(h), **{"as": "geometry"})
        return ident

    def text(self, ident, label, x, y, w, h=36, size=20, parent="1", extra=""):
        return self.vertex(ident, label, x, y, w, h,
                           f"text;fillColor=none;strokeColor=none;fontSize={size};align=left;spacing=0;{extra}", parent)

    def ornament(self, ident, x, y, w, h, fill, parent, extra=""):
        return self.vertex(ident, "", x, y, w, h,
                           f"fillColor={fill};strokeColor=none;connectable=0;{extra}", parent, "decoration")

    def badge(self, ident, parent, x, y, size, role, symbol="class"):
        accent, pale, _, _ = SIGNATURE[role]
        self.ornament(ident+"-depth", x+1, y+4, size, size, accent, parent, "rounded=1;arcSize=22;opacity=40;")
        self.ornament(ident+"-rim", x, y, size, size, "#FFFFFF", parent,
                      f"rounded=1;arcSize=22;strokeColor={accent};strokeWidth=2;")
        self.ornament(ident+"-inset", x+4, y+4, size-8, size-8, pale, parent, "rounded=1;arcSize=18;")
        left, top, width = x+size*.25, y+size*.28, size*.5
        shape = {"node": "shape=cube;size=5;", "artifact": "shape=note;size=5;",
                 "package": "shape=folder;tabWidth=9;tabHeight=5;", "action": "rounded=1;arcSize=25;",
                 "state": "rounded=1;arcSize=25;", "use-case": "ellipse;", "component": ""}.get(symbol, "")
        self.ornament(ident+"-symbol", left, top, width, size*.44, "none", parent,
                      f"{shape}strokeColor={accent};strokeWidth=1.8;")
        if symbol in ("class", "interface", "enumeration", "abstract-class", "lifeline"):
            for n, (dy, length) in enumerate(((.39, .5), (.50, .26), (.60, .34))):
                self.ornament(ident+f"-detail-{n}", left, y+size*dy, size*length, 1.5, accent, parent)
        elif symbol == "component":
            for n, dy in enumerate((.36, .55)):
                self.ornament(ident+f"-detail-{n}", left-3, y+size*dy, 8, 5, pale, parent,
                              f"strokeColor={accent};strokeWidth=1.5;")

    def node(self, kind, ident, label, x, y, w=None, h=None, parent="1", body=None, operations=None, role=None):
        _, dw, dh = SHAPES[kind]
        w, h = w or dw, h or dh
        role = role or {"actor": "system", "use-case": "system", "boundary": "system",
                        "state": "system", "node": "infrastructure", "artifact": "infrastructure",
                        "note": "note", "partition": "infrastructure"}.get(kind, "service")
        accent, pale, dark, bright = SIGNATURE[role]
        if kind in uml_extended.SHAPES:
            return uml_extended.node(self, kind, ident, label, x, y, w, h, parent, body, role, SIGNATURE[role])
        tint, readable = (dark, bright) if self.theme == "dark" else (pale, accent)
        if kind in ("class", "abstract-class", "interface", "enumeration"):
            self.vertex(ident, "", x, y, w, h, "group;", parent, kind)
            self.ornament(ident+"-shadow", 4, 5, w, h, "#070F1C" if self.theme == "dark" else "#CAD3E2", ident, "opacity=40;")
            self.ornament(ident+"-frame", 0, 0, w, h, self.fill, ident, f"strokeColor={self.line};strokeWidth=1.5;")
            self.ornament(ident+"-header", 0, 0, w, 90, tint, ident)
            self.ornament(ident+"-rail", 0, 0, 5, h, accent, ident)
            self.badge(ident+"-badge", ident, 16, 20, 48, role, kind)
            stereotype = {"interface": "«interface»", "enumeration": "«enumeration»", "abstract-class": "abstract"}.get(kind, "class")
            self.text(ident+"-type", stereotype, 80, 12, w-94, 26, 18, ident, f"fontColor={readable};")
            self.text(ident+"-name", label, 80, 38, w-94, 46, 20, ident,
                      "fontStyle=" + ("3;" if kind == "abstract-class" else "1;"))
            self.ornament(ident+"-rule", 5, 90, w-5, 1, self.line, ident)
            if kind == "enumeration":
                self.text(ident+"-literals", body or tr("PENDING\nCONFIRMED\nCANCELLED"),
                          18, 104, w-36, h-116, 18, ident, "fontFamily=Consolas;")
                return ident
            self.text(ident+"-attributes", body if body is not None else tr("" if kind == "interface" else "- id: UUID"),
                      18, 100, w-36, 54, 18, ident, f"fontFamily=Consolas;fontColor={self.muted};")
            self.ornament(ident+"-rule-operations", 5, 164, w-5, 1, self.line, ident)
            self.text(ident+"-operations", operations or tr("+ execute(): void"), 18, 177, w-36, h-187,
                      18, ident, "fontFamily=Consolas;")
            return ident
        if kind == "fragment":
            self.vertex(ident, "", x, y, w, h, f"shape=umlFrame;fillColor={tint};strokeColor={accent};", parent, kind)
            self.text(ident+"-operator", tr("alt"), 8, 3, 65, 24, 18, ident, f"fontStyle=1;fontColor={readable};")
            self.text(ident+"-guard", tr("[condition]", "[condición]", "[condição]"), 20, 50, w-40, 36, 18, ident)
            self.edge(ident+"-divider", None, None, "association", "", [(0, h/2), (w, h/2)], parent=ident, extra="dashed=1;")
            self.text(ident+"-else", tr("[else]"), 20, h/2+20, w-40, 36, 18, ident)
            return ident
        if kind == "lifeline":
            self.vertex(ident, "", x, y, w, h, "group;", parent, kind)
            self.ornament(ident+"-shadow", 3, 4, w, 100, "#070F1C" if self.theme == "dark" else "#CAD3E2", ident, "opacity=40;")
            self.ornament(ident+"-head", 0, 0, w, 100, tint, ident, f"strokeColor={self.line};")
            self.ornament(ident+"-rail", 0, 0, 4, 100, accent, ident)
            self.badge(ident+"-badge", ident, 12, 27, 36, role, kind)
            self.text(ident+"-name", label, 60, 12, w-70, 76, 18, ident, "fontStyle=1;")
            self.edge(ident+"-axis", None, None, "association", "", [(w/2, 100), (w/2, h)],
                      parent=ident, extra="dashed=1;strokeColor="+self.muted+";")
            return ident
        if kind == "final":
            self.vertex(ident, "", x, y, w, h, "ellipse;fillColor="+self.bg+";strokeColor="+self.ink+";", parent, kind)
            self.vertex(ident+"-dot", "", 9, 9, w-18, h-18,
                        f"ellipse;fillColor={self.ink};strokeColor={self.ink};", ident)
            return ident
        styles = {
            "actor": "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;",
            "use-case": "ellipse;",
            "boundary": "fillColor=none;verticalAlign=top;align=left;fontStyle=1;spacingTop=12;",
            "activation": "",
            "fragment": "shape=umlFrame;fillColor=none;align=left;verticalAlign=top;spacingTop=4;",
            "state": "rounded=1;arcSize=18;",
            "initial": f"ellipse;fillColor={self.ink};strokeColor={self.ink};",
            "choice": "rhombus;",
            "action": "rounded=1;arcSize=30;",
            "decision": "rhombus;",
            "fork-join": f"fillColor={self.ink};strokeColor={self.ink};",
            "partition": "swimlane;startSize=50;horizontal=1;fillColor=none;",
            "component": "",
            "port": f"fillColor={self.bg};",
            "provided-interface": f"ellipse;fillColor={self.bg};",
            "package": "shape=folder;tabWidth=90;tabHeight=30;",
            "node": "shape=cube;size=18;verticalAlign=top;spacingTop=30;",
            "artifact": "shape=note;size=18;",
            "note": "shape=note;size=18;align=left;fontSize=18;",
        }
        base = f"fillColor={tint};strokeColor={accent};strokeWidth=2;"
        if kind in ("component", "package", "node", "artifact", "state", "action", "use-case"):
            # Keep the UML outline as the connectable parent; decoration is native children.
            self.vertex(ident, "", x, y, w, h, base + styles[kind] + "shadow=1;", parent, kind)
            if kind in ("component", "artifact"):
                prefix = "«"+kind+"»\n"
                label = {l: prefix+label[l] for l in LANGUAGES} if isinstance(label, dict) else prefix+label
            size = 44 if kind in ("component", "node", "package") else 36
            bx = 30 if kind == "node" else 18 if kind != "use-case" else 30
            by = 38 if kind == "node" else 58 if kind == "package" else (h-size)/2
            self.badge(ident+"-badge", ident, bx, by, size, role, kind)
            if kind == "component":
                self.ornament(ident+"-rail", 0, 0, 5, h, accent, ident)
            tx = bx+size+14
            ty, th = (32, 72) if kind == "node" else (48, 86) if kind == "package" else (12, h-24)
            self.text(ident+"-name", label, tx, ty, w-tx-20, th, 20, ident, "fontStyle=1;")
            return ident
        if kind == "actor":
            base += "strokeWidth=2.5;"
        if kind in ("boundary", "partition"):
            base += f"fontColor={readable};"
        hidden_labels = ("initial", "decision", "choice", "activation", "fork-join", "port", "provided-interface")
        return self.vertex(ident, "" if kind in hidden_labels else label, x, y, w, h, base+styles[kind], parent, kind)

    def edge(self, ident, source, target, kind="dependency", label="", points=None, parent="1", extra=""):
        style = (f"html=0;edgeStyle=none;rounded=0;fontFamily=Arial;fontSize=18;fontColor={self.ink};"
                 f"strokeColor={self.muted};strokeWidth=2;labelBackgroundColor={self.bg};"
                 f"startArrow=none;endSize=14;startSize=14;{EDGES[kind]}{extra}")
        attrs = {"edge": "1", "umlKind": kind}
        if source:
            attrs["source"] = source
        if target:
            attrs["target"] = target
        cell = self.cell(ident, label, style, parent, **attrs)
        geom = ET.SubElement(cell, "mxGeometry", relative="1", **{"as": "geometry"})
        if points:
            if not source and not target:
                for name, point in zip(("sourcePoint", "targetPoint"), (points[0], points[-1])):
                    ET.SubElement(geom, "mxPoint", x=str(point[0]), y=str(point[1]), **{"as": name})
                points = points[1:-1]
            if points:
                array = ET.SubElement(geom, "Array", **{"as": "points"})
                for x, y in points:
                    ET.SubElement(array, "mxPoint", x=str(x), y=str(y))
        return ident

    def endpoint_label(self, edge, ident, value, at, dy=-18):
        cell = self.cell(ident, value, f"html=0;fontFamily=Arial;fontSize=18;fontColor={self.ink};"
                         f"labelBackgroundColor={self.bg};resizable=0;", edge, vertex="1", connectable="0")
        geom = ET.SubElement(cell, "mxGeometry", x=str(at), y=str(dy), relative="1", **{"as": "geometry"})
        ET.SubElement(geom, "mxPoint", x="0", y="0", **{"as": "offset"})


def encode(graph):
    raw = urllib.parse.quote(ET.tostring(graph, encoding="unicode"), safe="~()*!.'").encode()
    compressor = zlib.compressobj(level=9, wbits=-15)
    return base64.b64encode(compressor.compress(raw)+compressor.flush()).decode()


def library_entries():
    entries = []
    for theme in THEMES:
        for kind, (labels, w, h) in SHAPES.items():
            graph = Graph(theme=theme, localized=True)
            graph.node(kind, "uml2-"+kind, labels, 0, 0)
            entries.append({"id": f"uml2-{kind}-{theme}", "title": " / ".join(dict.fromkeys(labels.values()))+f" [{theme}]",
                            "w": w+6, "h": h + (40 if kind == "actor" else 6), "xml": encode(graph.model)})
        for kind, labels in EDGE_NAMES.items():
            graph = Graph(theme=theme, localized=True)
            label = {"include": tr("«include»"), "extend": tr("«extend»"),
                     "profile-application": tr("«apply»"),
                     "duration-constraint": tr("{duration}", "{duración}", "{duração}")}.get(kind, "")
            points = [(20, 55), (120, 55), (120, 15), (260, 15)] if kind == "timing-trace" else [(20, 35), (260, 35)]
            graph.edge("uml2-"+kind, None, None, kind, label, points)
            entries.append({"id": f"uml2-{kind}-{theme}", "title": " / ".join(dict.fromkeys(labels.values()))+f" [{theme}]",
                            "w": 280, "h": 70, "xml": encode(graph.model)})
    return entries


def sample_class(g):
    g.node("class", "order", tr("Order", "Pedido", "Pedido"), 40, 190, body=tr("- id: UUID\n- total: Decimal"), operations=tr("+ confirm(): void"))
    g.node("class", "line", tr("OrderLine", "LíneaPedido", "ItemPedido"), 510, 190, body=tr("- quantity: Integer"), operations=tr("+ subtotal(): Decimal"))
    g.node("interface", "repo", tr("OrderRepository", "RepositorioPedidos", "RepositorioPedidos"), 40, 530, body=tr(""), operations=tr("+ save(order): void"), role="data")
    g.node("class", "sqlrepo", tr("SqlOrderRepository", "RepositorioSQL", "RepositorioSQL"), 510, 530, body=tr("- connection: Connection"), operations=tr("+ save(order): void"), role="data")
    g.edge("owns", "order", "line", "composition")
    g.endpoint_label("owns", "whole-count", "1", -.7)
    g.endpoint_label("owns", "part-count", "1..*", .7)
    g.edge("implements", "sqlrepo", "repo", "realization")
    g.edge("persists", "repo", "order", "dependency", tr("persists", "persiste", "persiste"))
    g.text("legend", tr("Filled diamond: whole end • Hollow triangle: interface end",
                         "Rombo relleno: extremo del todo • Triángulo vacío: interfaz",
                         "Losango preenchido: todo • Triângulo vazio: interface"), 40, 790, 770, 70, 18)


def sample_sequence(g):
    for ident, label, x in (("client", tr("ui : Client", "ui : Cliente", "ui : Cliente"), 40),
                            ("service", tr("svc : Orders", "svc : Pedidos", "svc : Pedidos"), 335),
                            ("storage", tr("repo : Storage", "repo : Almacén", "repo : Armazém"), 630)):
        g.node("lifeline", ident, label, x, 150, h=650, role={"client": "system", "service": "service", "storage": "data"}[ident])
    g.node("activation", "service-execution", "", 413, 280, h=330)
    g.node("activation", "storage-execution", "", 708, 390, h=110, role="data")
    def msg(ident, source, target, y, kind, label):
        fraction = (y-150)/650
        g.edge(ident, source, target, kind, label, extra=f"exitX=0.5;exitY={fraction};entryX=0.5;entryY={fraction};exitPerimeter=0;entryPerimeter=0;verticalAlign=bottom;")
    msg("request", "client", "service", 280, "sync-message", "1: createOrder()")
    msg("save", "service", "storage", 390, "sync-message", "2: save(order)")
    msg("saved", "storage", "service", 500, "return-message", "3: orderId")
    msg("response", "service", "client", 610, "return-message", "4: orderId")
    msg("event", "service", "storage", 720, "async-message", "5: orderCreated")
    g.text("legend", tr("Time flows downward. Solid filled arrow: call; dashed arrow: reply.",
                         "El tiempo avanza hacia abajo. Flecha llena: llamada; discontinua: respuesta.",
                         "O tempo avança para baixo. Seta preenchida: chamada; tracejada: resposta."), 40, 850, 770, 80, 18)


def sample_use_case(g):
    g.node("boundary", "system", tr("Order portal", "Portal de pedidos", "Portal de pedidos"), 270, 180, 540, 620)
    g.node("actor", "customer", tr("Customer", "Cliente", "Cliente"), 65, 290)
    g.node("use-case", "checkout", tr("Place order", "Realizar pedido", "Fazer pedido"), 90, 80, 300, parent="system")
    g.node("use-case", "validate", tr("Validate cart", "Validar carrito", "Validar carrinho"), 90, 260, 300, parent="system")
    g.node("use-case", "discount", tr("Apply coupon", "Aplicar cupón", "Aplicar cupom"), 90, 450, 300, parent="system")
    g.edge("actor-goal", "customer", "checkout", "association")
    g.edge("required", "checkout", "validate", "include", "«include»")
    g.edge("optional", "discount", "checkout", "extend", "«extend»\n[coupon]", [(750, 680), (780, 680), (780, 310)], extra="exitX=1;exitY=0.5;entryX=1;entryY=0.5;")
    g.text("legend", tr("Include points to required behavior. Extend points to the base use case.",
                         "Include apunta al comportamiento requerido. Extend apunta al caso base.",
                         "Include aponta ao comportamento obrigatório. Extend aponta ao caso base."), 40, 850, 770, 80, 18)


def sample_state(g):
    g.node("initial", "initial", "", 409, 170)
    g.node("state", "draft", tr("Draft", "Borrador", "Rascunho"), 300, 270)
    g.node("state", "paid", tr("Paid", "Pagado", "Pago"), 300, 480)
    g.node("state", "shipped", tr("Shipped", "Enviado", "Enviado"), 300, 690)
    g.node("state", "cancelled", tr("Cancelled", "Cancelado", "Cancelado"), 35, 480, 210, role="exception")
    g.node("final", "final", "", 406, 900)
    g.edge("begin", "initial", "draft", "transition")
    g.edge("payment", "draft", "paid", "transition", "pay [approved] / receipt()")
    g.edge("ship", "paid", "shipped", "transition", "dispatch / notify()")
    g.edge("finish", "shipped", "final", "transition", "delivered")
    g.edge("cancel", "draft", "cancelled", "transition", "cancel", [(140, 320)], extra="exitX=0;exitY=0.5;entryX=0.5;entryY=0;")
    g.edge("cancel-end", "cancelled", "final", "transition", "", [(140, 919)], extra="exitX=0.5;exitY=1;entryX=0;entryY=0.5;")
    g.text("legend", tr("Transition: trigger [guard] / effect. Final state ends this region.",
                         "Transición: evento [guarda] / efecto. El estado final termina esta región.",
                         "Transição: evento [guarda] / efeito. O estado final termina esta região."), 40, 990, 770, 80, 18)


def sample_activity(g):
    g.node("initial", "initial", "", 409, 150)
    g.node("action", "receive", tr("Receive order", "Recibir pedido", "Receber pedido"), 300, 240)
    g.node("decision", "decision", "", 385, 410)
    g.node("action", "reject", tr("Reject order", "Rechazar pedido", "Rejeitar pedido"), 40, 405, 240, role="exception")
    g.node("fork-join", "fork", "", 245, 600, 360)
    g.node("action", "reserve", tr("Reserve stock", "Reservar inventario", "Reservar estoque"), 90, 700)
    g.node("action", "charge", tr("Charge payment", "Cobrar pago", "Cobrar pagamento"), 510, 700)
    g.node("fork-join", "synchronize", "", 245, 890, 360)
    g.node("final", "final", "", 406, 1010)
    g.edge("start", "initial", "receive", "control-flow")
    g.edge("check", "receive", "decision", "control-flow")
    g.edge("invalid", "decision", "reject", "control-flow", "[invalid]")
    g.edge("valid", "decision", "fork", "control-flow", "[valid]")
    g.edge("fork-stock", "fork", "reserve", "control-flow", "", [(215, 606)], extra="exitX=0;exitY=0.5;entryX=0.5;entryY=0;")
    g.edge("fork-payment", "fork", "charge", "control-flow", "", [(635, 606)], extra="exitX=1;exitY=0.5;entryX=0.5;entryY=0;")
    g.edge("stock-join", "reserve", "synchronize", "control-flow", "", [(215, 896)], extra="exitX=0.5;exitY=1;entryX=0;entryY=0.5;")
    g.edge("payment-join", "charge", "synchronize", "control-flow", "", [(635, 896)], extra="exitX=0.5;exitY=1;entryX=1;entryY=0.5;")
    g.edge("done", "synchronize", "final", "control-flow")
    g.edge("rejected", "reject", "final", "control-flow", "", [(25, 450), (25, 1029)], extra="exitX=0;exitY=0.5;entryX=0;entryY=0.5;")
    g.text("legend", tr("Diamond: exclusive choice. Bars: parallel fork and synchronization.",
                         "Rombo: decisión exclusiva. Barras: bifurcación paralela y sincronización.",
                         "Losango: decisão exclusiva. Barras: bifurcação paralela e sincronização."), 40, 1100, 770, 80, 18)


def sample_component(g):
    g.node("component", "portal", tr("Web portal", "Portal web", "Portal web"), 40, 200, 280, role="system")
    g.node("component", "orders", tr("Orders API", "API de pedidos", "API de pedidos"), 530, 200, 280)
    g.node("component", "storage", tr("Order storage", "Almacén de pedidos", "Armazenamento"), 530, 570, 280, role="data")
    g.node("port", "api-port", "", -12, 58, parent="orders")
    g.node("provided-interface", "contract", "", 405, 250)
    g.edge("provides", "api-port", "contract", "association")
    g.edge("uses", "portal", "contract", "dependency", "uses")
    g.text("contract-name", "IOrders", 350, 305, 150, 40, 18, extra="align=center;")
    g.edge("persistence", "orders", "storage", "dependency", "IOrderRepository")
    g.text("legend", tr("Circle: provided interface. Small square: port. Dashed arrow: dependency.",
                         "Círculo: interfaz provista. Cuadrado pequeño: puerto. Flecha discontinua: dependencia.",
                         "Círculo: interface fornecida. Quadrado pequeno: porta. Seta tracejada: dependência."), 40, 790, 770, 90, 18)


def sample_package(g):
    g.node("package", "presentation", tr("Presentation", "Presentación", "Apresentação"), 40, 200, role="system")
    g.node("package", "application", tr("Application", "Aplicación", "Aplicação"), 510, 200)
    g.node("package", "infrastructure", tr("Infrastructure", "Infraestructura", "Infraestrutura"), 40, 600, role="infrastructure")
    g.node("package", "domain", tr("Domain", "Dominio", "Domínio"), 510, 600)
    g.edge("ui-app", "presentation", "application", "dependency", "«import»")
    g.edge("app-domain", "application", "domain", "dependency", "«import»")
    g.edge("infra-domain", "infrastructure", "domain", "dependency", "«import»")
    g.text("legend", tr("Arrows point from the importing package to the imported package.",
                         "Las flechas van del paquete que importa al paquete importado.",
                         "As setas vão do pacote que importa ao pacote importado."), 40, 850, 770, 70, 18)


def sample_deployment(g):
    g.node("node", "web-node", tr("«device»\nWeb host", "«device»\nServidor web", "«device»\nServidor web"), 40, 180, 770, 270)
    g.node("artifact", "web-artifact", "orders-api.jar", 220, 120, 330, 110, parent="web-node")
    g.node("node", "db-node", tr("«device»\nDatabase host", "«device»\nServidor de datos", "«device»\nServidor de dados"), 40, 660, 770, 270, role="data")
    g.node("artifact", "db-artifact", "orders-schema.sql", 220, 120, 330, 110, parent="db-node", role="data")
    g.edge("connection", "web-node", "db-node", "communication-path", "TCP / TLS")
    g.text("legend", tr("Artifacts nested in a node represent deployment. Line: communication path.",
                         "Los artefactos dentro de un nodo representan despliegue. Línea: comunicación.",
                         "Artefatos dentro de um nó representam implantação. Linha: comunicação."), 40, 1000, 770, 80, 18)


BUILDERS = dict(zip(TITLES, (sample_class, sample_sequence, sample_use_case, sample_state,
                            sample_activity, sample_component, sample_package, sample_deployment)))
FAMILIES = {slug: {"composite-state": "state", "sequence-fragments": "sequence"}.get(slug, slug)
            for slug in (*TITLES, *uml_extended.TITLES)}
TITLES.update(uml_extended.TITLES)
SHAPES.update(uml_extended.SHAPES)
EDGES.update(uml_extended.EDGES)
EDGE_NAMES.update(uml_extended.EDGE_NAMES)
BUILDERS.update(uml_extended.BUILDERS)


def sample(slug, lang, theme):
    graph = Graph(lang, theme)
    # Native canvas supplies consistent whitespace in every preview format.
    canvas = graph.ornament("signature-canvas", 0, 0, 900, 1200, graph.bg, "1")
    graph.ornament("signature-rule", 40, 12, 64, 4, "#7951C6", "1")
    graph.text("title", "MATIOS UML2 · " + TITLES[slug][lang], 40, 25, 770, 55, 26 if slug in uml_extended.TITLES else 30, extra="fontStyle=1;")
    graph.text("subtitle", tr("Order management · Editable example", "Gestión de pedidos · Ejemplo editable",
                              "Gestão de pedidos · Exemplo editável"), 40, 90, 770, 40, 20)
    BUILDERS[slug](graph)
    bottom = max(float(c.find("mxGeometry").get("y", 0)) + float(c.find("mxGeometry").get("height", 0))
                 for c in graph.root.findall("mxCell")
                 if c.get("parent") == "1" and c.get("vertex") == "1" and c.get("id") != canvas)
    graph.root.find(f"mxCell[@id='{canvas}']/mxGeometry").set("height", str(bottom+30))
    file = ET.Element("mxfile", host="app.diagrams.net", version="28.0.4", type="device")
    page = ET.SubElement(file, "diagram", id=f"uml2-{slug}-{lang}-{theme}", name=TITLES[slug][lang])
    # Keep the authored palette independent of the editor appearance.
    graph.model.set("adaptiveColors", "none")
    page.append(graph.model)
    return ET.tostring(file, encoding="utf-8", xml_declaration=True)


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))


def validate_signature_output(source, output, fmt):
    if fmt != "png":
        return
    from PIL import Image
    native = ET.parse(source)
    canvas = native.find(".//mxCell[@id='signature-canvas']/mxGeometry")
    with Image.open(output) as original:
        original.verify()
    with Image.open(output) as original:
        image = original.convert("RGB")
        # The 64-unit Signature mark is a scale reference independent of text/fonts.
        width = None
        for y in range(min(160, image.height)):
            row = image.crop((0, y, image.width, y+1)).load()
            xs = [x for x in range(image.width) if row[x, 0] == (121, 81, 198)]
            if xs:
                width = max(xs)-min(xs)+1
                break
        expected = 64 * image.width / float(canvas.get("width"))
        if width is None or abs(width-expected) > expected*.08:
            raise ValueError(f"PNG scale/crop mismatch: {output.name}; mark={width}, expected={expected:.1f}")


def generate(destination=ROOT):
    workspace = destination
    destination = workspace / "src/Matios.Architecture.Kit.UML2"
    entries = library_entries()
    library = ET.Element("mxlibrary", tags="MATIOS UML2 UML classes sequence usecase state activity component package deployment object composite communication timing interaction profile")
    library.text = json.dumps(entries, ensure_ascii=False, separators=(",", ":"))
    write(destination / "MATIOS_UML2.xml", ET.tostring(library, encoding="utf-8", xml_declaration=True))
    titles = {"main": "MATIOS UML2", **{l: "MATIOS UML2" for l in (*LANGUAGES, "pt-br")}}
    config = {"translateDiagrams": True, "defaultLibraries": "general;matios-uml2", "libraries": [{
        "title": {"main": "MATIOS Extensions", **{l: "MATIOS Extensions" for l in (*LANGUAGES, "pt-br")}},
        "entries": [{"id": "matios-uml2", "title": titles,
        "libs": [{"title": titles, "data": entries, "tags": "MATIOS UML2 UML", "expand": True}]}]}]}
    write(destination / "MATIOS_UML2_Configuration.json", json.dumps(config, ensure_ascii=False, indent=2)+"\n")
    index = []
    for lang in LANGUAGES:
        for theme in THEMES:
            for slug in TITLES:
                name = f"{slug}-{theme}"
                relative = f"../../samples/{lang}/uml2/{slug}/{theme}/architecture.drawio"
                data = sample(slug, lang, theme)
                write(destination / relative, data)
                write((destination / relative).with_suffix(".xml"), data)
                index.append({"type": slug, "family": FAMILIES[slug], "language": lang, "theme": theme, "path": relative, "title": TITLES[slug][lang]})
    manifest = {"module": "Matios.Architecture.Kit.UML2", "status": "preview", "notation": "UML 2.5.1 subset", "visualStyle": "MATIOS Signature",
                "libraryEntries": len(entries), "shapeKinds": len(SHAPES), "relationshipKinds": len(EDGES),
                "diagramFamilies": len(set(FAMILIES.values())), "scenarios": len(TITLES),
                "languages": list(LANGUAGES), "themes": list(THEMES), "examples": index}
    write(destination / "manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2)+"\n")
    for lang in LANGUAGES:
        markdown = [f"# MATIOS UML2 · {lang.upper()}", "", "[Offline gallery](../../../src/Matios.Architecture.Kit.UML2/gallery.html) · [Module guide](../../../src/Matios.Architecture.Kit.UML2/README.md)", ""]
        for item in (i for i in index if i["language"] == lang):
            prefix = item["path"].split(f"samples/{lang}/uml2/")[1].removesuffix(".drawio")
            markdown += [f"## {item['title']} · {item['theme']}", "", f"[![{item['title']}]({prefix}.svg)]({prefix}.svg)", "",
                         " · ".join(f"[{ext.upper()}]({prefix}.{ext})" for ext in ("drawio", "xml", "svg", "png")), ""]
        write(workspace / f"samples/{lang}/uml2/README.md", "\n".join(markdown))
    cards = []
    for item in index:
        prefix = item["path"].removesuffix(".drawio")
        title = html.escape(item["title"])
        cards.append(f'<article id="{item["language"]}-{item["type"]}-{item["theme"]}"><h2>{title}</h2>'
                     f'<p>{item["language"].upper()} · {item["theme"]}</p><a href="{prefix}.svg">'
                     f'<img loading="lazy" src="{prefix}.svg" alt="{title}"></a><p>'
                     + ' · '.join(f'<a href="{prefix}.{ext}">{ext.upper()}</a>' for ext in ("drawio", "xml", "svg", "png")) + '</p></article>')
    gallery = '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
    gallery += '<title>MATIOS UML2 — editable examples</title><style>body{margin:0;background:#151f2f;color:#eef6ff;font:18px Arial,sans-serif}header,main{max-width:1100px;margin:auto;padding:28px}a{color:#c3aff1}article{margin:32px 0;padding:24px;border:1px solid #40516a;border-left:5px solid #7951c6;border-radius:12px;background:#202d40;box-shadow:4px 6px 0 #0b1220}img{width:100%;height:auto;display:block}h1{font-size:38px}h2{font-size:26px}</style>'
    gallery += f'<header><p>MATIOS SIGNATURE</p><h1>MATIOS UML2</h1><p>{manifest["diagramFamilies"]} diagram families · {len(TITLES)} scenarios · EN / ES / PT · light / dark · native editable files</p><p>Open DRAWIO in diagrams.net via File → Open from → Device. Click a preview for full-size SVG. Preview module; not a semantic UML modeling engine.</p><nav>'
    gallery += ' · '.join(f'<a href="#{lang}-class-light">{lang.upper()}</a>' for lang in LANGUAGES) + '</nav></header><main>'
    gallery += ''.join(cards) + '</main></html>'
    write(destination / "gallery.html", gallery)
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT, help="Output workspace root (contains src and samples)")
    parser.add_argument("--export", metavar="DRAWIO_EXE", help="Export SVG and 3x PNG using the installed Draw.io executable")
    args = parser.parse_args()
    manifest = generate(args.output)
    if args.export:
        from export_drawio import export
        export(args.export, [args.output / "src/Matios.Architecture.Kit.UML2" / item["path"] for item in manifest["examples"]],
               png_border=0, validate_output=validate_signature_output)
    print(f"UML2: {manifest['libraryEntries']} library entries, {len(manifest['examples'])} native examples.")


if __name__ == "__main__":
    main()
