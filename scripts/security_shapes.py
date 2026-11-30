"""Vendor-neutral security drawing vocabulary with native Signature geometry."""
import xml.etree.ElementTree as ET

from build_uml import Graph, SIGNATURE, encode, tr

# Stable identifier, translated caption, visual role, vector glyph.
DEFINITIONS = [
    ("person", tr("Person", "Persona", "Pessoa"), "system", "person"),
    ("administrator", tr("Administrator", "Administrador", "Administrador"), "system", "person"),
    ("group", tr("Group", "Grupo", "Grupo"), "system", "group"),
    ("workload", tr("Workload identity", "Identidad de carga", "Identidade de carga"), "service", "service"),
    ("device", tr("Device", "Dispositivo", "Dispositivo"), "infrastructure", "device"),
    ("identity-provider", tr("Identity provider", "Proveedor de identidad", "Provedor de identidade"), "service", "shield"),
    ("authenticator", tr("Authenticator", "Autenticador", "Autenticador"), "service", "key"),
    ("mfa", tr("Multiple factors", "Múltiples factores", "Múltiplos fatores"), "service", "lock"),
    ("session", tr("Session", "Sesión", "Sessão"), "service", "clock"),
    ("token", tr("Token", "Token", "Token"), "service", "token"),
    ("role", tr("Role", "Rol", "Papel"), "system", "group"),
    ("permission", tr("Permission", "Permiso", "Permissão"), "data", "check"),
    ("policy-engine", tr("Policy engine · PE", "Motor de políticas · PE", "Motor de políticas · PE"), "service", "policy"),
    ("policy-admin", tr("Policy admin · PA", "Admin. de políticas · PA", "Admin. de políticas · PA"), "service", "policy"),
    ("policy-enforcement", tr("Enforcement · PEP", "Aplicación · PEP", "Aplicação · PEP"), "data", "shield"),
    ("policy-input", tr("Policy input", "Señal de política", "Sinal de política"), "note", "radar"),
    ("application", tr("Application", "Aplicación", "Aplicação"), "system", "app"),
    ("service", tr("Service", "Servicio", "Serviço"), "service", "service"),
    ("api-gateway", tr("API gateway", "Puerta de enlace API", "Gateway de API"), "infrastructure", "gateway"),
    ("waf", tr("Web application firewall", "Firewall de aplicaciones", "Firewall de aplicações"), "infrastructure", "wall"),
    ("firewall", tr("Network firewall", "Firewall de red", "Firewall de rede"), "infrastructure", "wall"),
    ("resource", tr("Protected resource", "Recurso protegido", "Recurso protegido"), "data", "lock"),
    ("database", tr("Database", "Base de datos", "Banco de dados"), "data", "database"),
    ("secret-vault", tr("Secret vault", "Bóveda de secretos", "Cofre de segredos"), "data", "vault"),
    ("kms", tr("Key management", "Gestión de claves", "Gestão de chaves"), "data", "key"),
    ("key", tr("Cryptographic key", "Clave criptográfica", "Chave criptográfica"), "data", "key"),
    ("certificate", tr("Certificate", "Certificado", "Certificado"), "data", "certificate"),
    ("certificate-authority", tr("Certificate authority", "Autoridad certificadora", "Autoridade certificadora"), "data", "certificate"),
    ("audit-collector", tr("Audit collection", "Recolección de auditoría", "Coleta de auditoria"), "infrastructure", "log"),
    ("siem", tr("SIEM", "SIEM", "SIEM"), "infrastructure", "radar"),
    ("alert", tr("Alert", "Alerta", "Alerta"), "exception", "alert"),
    ("soc", tr("Security operations", "Operaciones de seguridad", "Operações de segurança"), "system", "radar"),
    ("playbook", tr("Response playbook", "Guía de respuesta", "Guia de resposta"), "service", "policy"),
    ("quarantine", tr("Containment", "Contención", "Contenção"), "exception", "lock"),
    ("backup", tr("Backup", "Respaldo", "Backup"), "data", "database"),
    ("recovery", tr("Recovery", "Recuperación", "Recuperação"), "data", "recovery"),
    ("pipeline", tr("Build pipeline", "Canal de compilación", "Pipeline de compilação"), "service", "service"),
    ("artifact", tr("Artifact", "Artefacto", "Artefato"), "infrastructure", "package"),
    ("scanner", tr("Security scanner", "Analizador de seguridad", "Analisador de segurança"), "note", "radar"),
    ("sbom", tr("Software inventory", "Inventario de software", "Inventário de software"), "note", "log"),
    ("attestation", tr("Attestation", "Atestación", "Atestação"), "data", "certificate"),
    ("threat-actor", tr("Threat actor", "Actor de amenaza", "Ator de ameaça"), "exception", "person"),
    ("threat", tr("Threat", "Amenaza", "Ameaça"), "exception", "alert"),
    ("vulnerability", tr("Vulnerability", "Vulnerabilidad", "Vulnerabilidade"), "exception", "break"),
    ("control", tr("Control", "Control", "Controle"), "data", "shield"),
    ("risk", tr("Risk", "Riesgo", "Risco"), "note", "alert"),
    ("residual-risk", tr("Residual risk", "Riesgo residual", "Risco residual"), "note", "alert"),
    ("evidence", tr("Evidence", "Evidencia", "Evidência"), "note", "log"),
]
SHAPES = {k: (label, 340, 180) for k, label, _, _ in DEFINITIONS}
ROLES = {k: (role, glyph) for k, _, role, glyph in DEFINITIONS}
SHAPES.update({
    "trust-boundary": (tr("Trust boundary", "Límite de confianza", "Limite de confiança"), 880, 540),
    "security-zone": (tr("Security zone", "Zona de seguridad", "Zona de segurança"), 880, 540),
    "dfd-process": (tr("Process", "Proceso", "Processo"), 220, 160),
    "dfd-entity": (tr("External entity", "Entidad externa", "Entidade externa"), 280, 130),
    "dfd-store": (tr("Data store", "Almacén de datos", "Armazenamento"), 280, 130),
    "and-gate": (tr("AND · all", "Y · todas", "E · todas"), 180, 100),
    "or-gate": (tr("OR · any", "O · cualquiera", "OU · qualquer"), 180, 100),
})
EDGES = {
    "data-flow": (tr("Data flow", "Flujo de datos", "Fluxo de dados"), "endArrow=block;endFill=1;", "infrastructure"),
    "request": (tr("Request", "Solicitud", "Solicitação"), "endArrow=block;endFill=1;", "system"),
    "response": (tr("Response", "Respuesta", "Resposta"), "endArrow=open;dashed=1;dashPattern=6 4;", "system"),
    "control-flow": (tr("Control plane", "Plano de control", "Plano de controle"), "endArrow=block;dashed=1;dashPattern=7 4;", "service"),
    "identity-flow": (tr("Identity flow", "Flujo de identidad", "Fluxo de identidade"), "endArrow=open;strokeWidth=3;", "service"),
    "telemetry": (tr("Telemetry", "Telemetría", "Telemetria"), "endArrow=open;dashed=1;dashPattern=2 4;", "note"),
    "threatens": (tr("Threatens", "Amenaza a", "Ameaça"), "endArrow=block;dashed=1;dashPattern=7 3;", "exception"),
    "mitigates": (tr("Mitigates", "Mitiga", "Mitiga"), "endArrow=open;strokeWidth=3;", "data"),
    "depends-on": (tr("Depends on", "Depende de", "Depende de"), "endArrow=open;dashed=1;dashPattern=3 3;", "note"),
    "association": (tr("Association", "Asociación", "Associação"), "endArrow=none;dashed=1;dashPattern=2 4;", "infrastructure"),
}


class SecurityGraph(Graph):
    def cell(self, ident, label, style, parent="1", **flags):
        reserved = {"__proto__", "constructor", "length", "at", "concat", "copyWithin", "entries", "every", "fill", "filter",
                    "find", "findIndex", "findLast", "findLastIndex", "flat", "flatMap", "forEach", "includes", "indexOf",
                    "join", "keys", "lastIndexOf", "map", "pop", "push", "reduce", "reduceRight", "reverse", "shift",
                    "slice", "some", "sort", "splice", "toLocaleString", "toReversed", "toSorted", "toSpliced", "toString",
                    "unshift", "values", "with"}
        if ident in reserved:
            raise ValueError(f"Unsafe native cell identifier: {ident}")
        if "umlKind" in flags:
            flags["securityKind"] = flags.pop("umlKind")
        return super().cell(ident, label, style, parent, **flags)

    def get(self, ident):
        for element in self.root:
            if element.get("id") == ident:
                return element if element.tag == "mxCell" else element.find("mxCell")
        raise KeyError(ident)

    def edge(self, ident, source, target, kind="data-flow", label="", points=None, parent="1", extra=""):
        _, style, role = EDGES[kind]
        color = SIGNATURE[role][3 if self.theme == "dark" else 0]
        cell = self.cell(ident, label, f"html=0;whiteSpace=wrap;labelWidth=160;fontFamily=Arial;fontSize=18;fontColor={self.ink};"
                         f"strokeColor={color};strokeWidth=2;labelBackgroundColor={self.bg};"
                         f"edgeStyle=orthogonalEdgeStyle;rounded=1;arcSize=12;{style}{extra}",
                         parent, edge="1", securityKind=kind)
        if source: cell.set("source", source)
        if target: cell.set("target", target)
        geom = ET.SubElement(cell, "mxGeometry", relative="1", **{"as": "geometry"})
        if points:
            if source and target:
                array = ET.SubElement(geom, "Array", **{"as": "points"})
                for x, y in points: ET.SubElement(array, "mxPoint", x=str(x), y=str(y))
            else:
                for (x, y), name in zip((points[0], points[-1]), ("sourcePoint", "targetPoint")):
                    ET.SubElement(geom, "mxPoint", x=str(x), y=str(y), **{"as": name})
        return ident

    def glyph(self, ident, symbol, x, y, size, color, parent):
        """Inline vector stencil: no font icons, external shapes or raster assets."""
        stencil = ET.Element("shape", w="40", h="40", aspect="fixed", strokewidth="inherit")
        ET.SubElement(stencil, "background")
        fg = ET.SubElement(stencil, "foreground")
        ET.SubElement(fg, "strokewidth", width="2")
        ET.SubElement(fg, "linejoin", join="round")
        ET.SubElement(fg, "linecap", cap="round")
        def path(points, closed=False):
            p = ET.SubElement(fg, "path")
            for i, (a,b) in enumerate(points): ET.SubElement(p, "move" if i == 0 else "line", x=str(a), y=str(b))
            if closed: ET.SubElement(p, "close")
            ET.SubElement(fg, "stroke")
        def ellipse(a,b,w,h):
            ET.SubElement(fg, "ellipse", x=str(a), y=str(b), w=str(w), h=str(h)); ET.SubElement(fg, "stroke")
        def rect(a,b,w,h):
            ET.SubElement(fg, "rect", x=str(a), y=str(b), w=str(w), h=str(h)); ET.SubElement(fg, "stroke")
        if symbol == "shield":
            path([(20,3),(34,9),(32,25),(27,32),(20,37),(13,32),(8,25),(6,9)],True)
            path([(13,20),(18,25),(28,14)])
        elif symbol in ("person", "group"):
            ellipse(14,4,12,12); path([(7,35),(8,26),(13,21),(27,21),(32,26),(33,35)])
            if symbol == "group": path([(3,15),(7,18),(3,23)]);path([(37,15),(33,18),(37,23)])
        elif symbol == "key":
            ellipse(3,4,17,17);path([(17,18),(35,36),(39,32),(34,27),(30,31),(26,27),(29,24)])
        elif symbol in ("lock", "vault"):
            rect(7,18,26,18);path([(12,18),(12,9),(16,4),(24,4),(28,9),(28,18)])
            if symbol == "vault": ellipse(14,22,12,10);path([(20,22),(20,32)]);path([(14,27),(26,27)])
            else: ellipse(18,23,4,4);path([(20,27),(20,31)])
        elif symbol in ("policy", "log", "certificate"):
            path([(7,3),(26,3),(34,11),(34,36),(7,36)],True);path([(26,3),(26,11),(34,11)])
            for row in (15,21,27): path([(12,row),(27,row)])
            if symbol == "certificate": ellipse(22,25,13,13)
        elif symbol == "database":
            ellipse(5,4,30,9);path([(5,9),(5,31),(10,35),(30,35),(35,31),(35,9)])
            path([(5,20),(12,24),(28,24),(35,20)])
        elif symbol == "radar":
            ellipse(3,3,34,34);ellipse(11,11,18,18);path([(20,20),(32,5)]);ellipse(26,24,4,4)
        elif symbol == "clock":
            ellipse(3,3,34,34);path([(20,8),(20,20),(29,26)])
        elif symbol == "wall":
            rect(3,6,34,28)
            for row in (15,25): path([(3,row),(37,row)])
            path([(15,6),(15,15)]);path([(26,15),(26,25)]);path([(15,25),(15,34)])
        elif symbol == "gateway":
            rect(3,5,12,30);rect(25,5,12,30);path([(10,20),(30,20)]);path([(23,13),(30,20),(23,27)])
        elif symbol in ("alert", "break"):
            path([(20,3),(38,35),(2,35)],True)
            if symbol == "break": path([(23,12),(16,21),(25,21),(18,30)])
            else: path([(20,13),(20,24)]);ellipse(19,28,2,2)
        elif symbol == "check":
            ellipse(3,3,34,34);path([(10,20),(17,27),(31,12)])
        elif symbol == "recovery":
            path([(7,14),(12,6),(25,5),(34,14),(34,27),(25,35),(12,34),(6,27)])
            path([(2,9),(7,17),(15,13)]);path([(14,21),(19,26),(28,17)])
        elif symbol == "token":
            path([(12,3),(28,3),(37,12),(37,28),(28,37),(12,37),(3,28),(3,12)],True);ellipse(12,12,16,16)
        elif symbol == "package":
            path([(20,3),(36,11),(36,29),(20,37),(4,29),(4,11)],True);path([(4,11),(20,20),(36,11)]);path([(20,20),(20,37)])
        elif symbol == "device":
            rect(4,5,32,24);path([(13,36),(27,36)]);path([(20,29),(20,36)])
        elif symbol == "app":
            rect(3,5,34,30);path([(3,13),(37,13)]);path([(8,9),(12,9)]);path([(10,21),(16,26),(10,31)])
        else:
            for a,b in ((4,4),(24,4),(4,24),(24,24)): rect(a,b,12,12)
            path([(16,10),(24,10)]);path([(10,16),(10,24)]);path([(30,16),(30,24)])
        return self.ornament(ident,x,y,size,size,"none",parent,
                             f"shape=stencil({encode(stencil)});strokeColor={color};strokeWidth=2;")

    def node(self, kind, ident, label, x, y, w=None, h=None, parent="1", detail=""):
        caption, default_w, default_h = SHAPES[kind]; w=w or default_w; h=h or default_h
        if kind in ("trust-boundary", "security-zone"):
            accent, pale, dark, bright = SIGNATURE["exception" if kind == "trust-boundary" else "infrastructure"]
            color=bright if self.theme=="dark" else accent
            self.vertex(ident,"",x,y,w,h,f"rounded=1;arcSize=4;fillColor=none;strokeColor={color};"
                        "dashed=1;dashPattern=8 5;container=1;collapsible=0;",parent,kind)
            self.text(ident+"-heading",label,22,16,w-44,44,22,ident,f"fontStyle=1;fontColor={color};")
            self.text(ident+"-type",caption,22,62,w-44,28,18,ident,f"fontColor={self.muted};")
        elif kind.startswith("dfd-") or kind.endswith("-gate"):
            shape="ellipse;" if kind=="dfd-process" else "rhombus;" if kind.endswith("-gate") else ""
            if kind=="dfd-store": shape="shape=partialRectangle;left=0;right=0;"
            self.vertex(ident,label,x,y,w,h,shape+f"fillColor={self.fill};strokeColor={self.muted};fontSize=22;",parent,kind)
        else:
            role, symbol=ROLES[kind];accent,pale,dark,bright=SIGNATURE[role]
            color=bright if self.theme=="dark" else accent; tint=dark if self.theme=="dark" else pale
            self.vertex(ident,"",x,y,w,h,f"rounded=1;arcSize=8;strokeColor={color};container=1;collapsible=0;",parent,kind)
            self.ornament(ident+"-rail",0,12,5,h-24,color,ident,"rounded=1;")
            self.ornament(ident+"-badge-depth",19,19,50,50,color,ident,"rounded=1;arcSize=20;opacity=35;")
            self.ornament(ident+"-badge",16,15,50,50,tint,ident,f"rounded=1;arcSize=20;strokeColor={color};strokeWidth=1;")
            self.glyph(ident+"-glyph",symbol,24,23,34,color,ident)
            self.text(ident+"-type",caption,80,19,w-96,42,18,ident,f"fontColor={color};fontStyle=1;")
            self.text(ident+"-name",label,20,76,w-40,52,22,ident,"fontStyle=1;")
            if detail: self.text(ident+"-detail",detail,20,134,w-40,h-145,18,ident,f"fontColor={self.muted};")
            self.ornament(ident+"-foot",w-64,h-7,42,3,color,ident)
        return ident
