"""Provider-neutral Cloud vocabulary using native MATIOS Signature geometry."""
import xml.etree.ElementTree as ET
from build_uml import Graph, SIGNATURE, encode, tr
from security_shapes import SecurityGraph

# Identifiers are stable; glyphs are embedded vector geometry, not provider logos.
DEFINITIONS = [
    ("client", tr("Client", "Cliente", "Cliente"), "system", "device"),
    ("organization", tr("Organization", "Organización", "Organização"), "system", "group"),
    ("identity", tr("Identity federation", "Identidad federada", "Identidade federada"), "service", "shield"),
    ("policy", tr("Policy", "Política", "Política"), "service", "policy"),
    ("budget", tr("Budget", "Presupuesto", "Orçamento"), "note", "meter"),
    ("dns", tr("DNS", "DNS", "DNS"), "infrastructure", "globe"),
    ("cdn", tr("Content delivery", "Entrega de contenido", "Entrega de conteúdo"), "infrastructure", "globe"),
    ("load-balancer", tr("Load balancer", "Balanceador", "Balanceador"), "infrastructure", "balance"),
    ("api-gateway", tr("API gateway", "Puerta de enlace API", "Gateway de API"), "infrastructure", "gateway"),
    ("firewall", tr("Firewall", "Firewall", "Firewall"), "exception", "wall"),
    ("router", tr("Router", "Enrutador", "Roteador"), "infrastructure", "network"),
    ("route-table", tr("Route table", "Tabla de rutas", "Tabela de rotas"), "infrastructure", "log"),
    ("nat", tr("Outbound NAT", "NAT de salida", "NAT de saída"), "infrastructure", "gateway"),
    ("private-endpoint", tr("Private endpoint", "Punto de acceso privado", "Ponto de acesso privado"), "infrastructure", "lock"),
    ("vpn", tr("VPN gateway", "Puerta de enlace VPN", "Gateway VPN"), "infrastructure", "tunnel"),
    ("interconnect", tr("Dedicated link", "Enlace dedicado", "Conexão dedicada"), "infrastructure", "tunnel"),
    ("virtual-machine", tr("Virtual machine", "Máquina virtual", "Máquina virtual"), "system", "server"),
    ("autoscaler", tr("Autoscaler", "Autoescalador", "Escalonador"), "service", "scale"),
    ("container", tr("Container workload", "Carga en contenedor", "Carga em contêiner"), "system", "package"),
    ("control-plane", tr("Control plane", "Plano de control", "Plano de controle"), "service", "network"),
    ("registry", tr("Image registry", "Registro de imágenes", "Registro de imagens"), "infrastructure", "package"),
    ("function", tr("Function", "Función", "Função"), "service", "function"),
    ("app-service", tr("Managed application", "Aplicación administrada", "Aplicação gerenciada"), "system", "app"),
    ("scheduler", tr("Scheduler", "Planificador", "Agendador"), "service", "clock"),
    ("event-bus", tr("Event bus", "Bus de eventos", "Barramento de eventos"), "service", "network"),
    ("queue", tr("Queue", "Cola", "Fila"), "service", "queue"),
    ("dead-letter", tr("Dead-letter queue", "Cola de fallos", "Fila de falhas"), "exception", "queue"),
    ("object-store", tr("Object storage", "Almacenamiento de objetos", "Armazenamento de objetos"), "data", "bucket"),
    ("block-store", tr("Block storage", "Almacenamiento de bloques", "Armazenamento em blocos"), "data", "disk"),
    ("file-store", tr("File storage", "Almacenamiento de archivos", "Armazenamento de arquivos"), "data", "folder"),
    ("database", tr("Managed database", "Base de datos administrada", "Banco de dados gerenciado"), "data", "database"),
    ("replica", tr("Database replica", "Réplica de datos", "Réplica de dados"), "data", "database"),
    ("cache", tr("Cache", "Caché", "Cache"), "data", "disk"),
    ("warehouse", tr("Data warehouse", "Almacén analítico", "Armazém analítico"), "data", "database"),
    ("backup", tr("Backup vault", "Bóveda de respaldo", "Cofre de backup"), "data", "vault"),
    ("archive", tr("Archive tier", "Nivel de archivo", "Camada de arquivo"), "data", "folder"),
    ("key-management", tr("Key management", "Gestión de claves", "Gestão de chaves"), "data", "key"),
    ("secret-store", tr("Secret store", "Almacén de secretos", "Cofre de segredos"), "data", "lock"),
    ("telemetry", tr("Telemetry", "Telemetría", "Telemetria"), "infrastructure", "radar"),
    ("health-probe", tr("Health probe", "Sonda de salud", "Sonda de saúde"), "data", "check"),
    ("alert", tr("Alert", "Alerta", "Alerta"), "exception", "alert"),
    ("deployment", tr("Deployment controller", "Control de despliegue", "Controle de implantação"), "service", "service"),
    ("restore", tr("Recovery test", "Prueba de recuperación", "Teste de recuperação"), "data", "recovery"),
    ("edge-device", tr("Edge device", "Dispositivo de borde", "Dispositivo de borda"), "system", "device"),
    ("local-buffer", tr("Local buffer", "Búfer local", "Buffer local"), "data", "queue"),
]
BOUNDARIES = {
    "account": tr("Account / project", "Cuenta / proyecto", "Conta / projeto"),
    "region": tr("Region", "Región", "Região"),
    "availability-zone": tr("Availability zone", "Zona de disponibilidad", "Zona de disponibilidade"),
    "virtual-network": tr("Virtual network", "Red virtual", "Rede virtual"),
    "subnet": tr("Subnet", "Subred", "Sub-rede"),
    "cluster": tr("Container cluster", "Clúster de contenedores", "Cluster de contêineres"),
    "on-premises": tr("On-premises site", "Sitio local", "Site local"),
    "edge-site": tr("Edge site", "Sitio de borde", "Site de borda"),
}
SHAPES = {k: (label, 380, 210) for k, label, _, _ in DEFINITIONS}
SHAPES.update({k: (label, 920, 500) for k, label in BOUNDARIES.items()})
ROLES = {k: (role, glyph) for k, _, role, glyph in DEFINITIONS}
EDGES = {
    "request": (tr("Request", "Solicitud", "Solicitação"), "endArrow=block;endFill=1;", "system"),
    "event": (tr("Async event", "Evento asíncrono", "Evento assíncrono"), "endArrow=open;endFill=0;", "service"),
    "control": (tr("Control", "Control", "Controle"), "endArrow=block;dashed=1;dashPattern=7 4;", "service"),
    "replication": (tr("Replication", "Replicación", "Replicação"), "endArrow=block;dashed=1;dashPattern=3 3;", "data"),
    "backup": (tr("Backup / restore", "Respaldo / restauración", "Backup / restauração"), "endArrow=open;dashed=1;dashPattern=8 3;", "data"),
    "telemetry": (tr("Telemetry", "Telemetría", "Telemetria"), "endArrow=open;dashed=1;dashPattern=2 4;", "note"),
    "private-link": (tr("Private connectivity", "Conectividad privada", "Conectividade privada"), "startArrow=open;endArrow=open;strokeWidth=3;", "infrastructure"),
    "failover": (tr("Failover route", "Ruta de conmutación", "Rota de failover"), "endArrow=block;dashed=1;dashPattern=9 4;", "exception"),
    "attachment": (tr("Attachment", "Asociación", "Associação"), "startArrow=none;endArrow=none;", "data"),
    "dependency": (tr("Dependency", "Dependencia", "Dependência"), "endArrow=open;dashed=1;dashPattern=3 5;", "note"),
}


class CloudGraph(SecurityGraph):
    def cell(self, ident, label, style, parent="1", **flags):
        if "umlKind" in flags:
            flags["cloudKind"] = flags.pop("umlKind")
        return super().cell(ident, label, style, parent, **flags)

    def edge(self, ident, source, target, kind="request", label="", points=None, parent="1", extra=""):
        _, marker, role = EDGES[kind]
        color = SIGNATURE[role][3 if self.theme == "dark" else 0]
        cell = self.cell(ident, label, f"html=0;whiteSpace=wrap;labelWidth=180;fontFamily=Arial;fontSize=18;"
                         f"fontColor={self.ink};strokeColor={color};strokeWidth=2;labelBackgroundColor={self.bg};"
                         f"edgeStyle=orthogonalEdgeStyle;rounded=1;arcSize=12;{marker}{extra}",
                         parent, edge="1", cloudKind=kind)
        if source: cell.set("source", source)
        if target: cell.set("target", target)
        geom = ET.SubElement(cell, "mxGeometry", relative="1", **{"as": "geometry"})
        if points:
            if source and target:
                array = ET.SubElement(geom, "Array", **{"as": "points"})
                for x, y in points: ET.SubElement(array, "mxPoint", x=str(x), y=str(y))
            else:
                for (x,y), name in zip((points[0],points[-1]), ("sourcePoint","targetPoint")):
                    ET.SubElement(geom,"mxPoint",x=str(x),y=str(y),**{"as":name})
        return ident

    def node(self, kind, ident, label, x, y, w=None, h=None, parent="1", detail=""):
        caption, default_w, default_h = SHAPES[kind]; w=w or default_w; h=h or default_h
        role = "infrastructure" if kind in BOUNDARIES else ROLES[kind][0]
        accent,pale,dark,bright = SIGNATURE[role]
        color=bright if self.theme=="dark" else accent; tint=dark if self.theme=="dark" else pale
        if kind in BOUNDARIES:
            self.vertex(ident,"",x,y,w,h,f"rounded=1;arcSize=4;fillColor=none;strokeColor={color};"
                        "dashed=1;dashPattern=8 5;container=1;collapsible=0;",parent,kind)
            self.ornament(ident+"-tab",12,12,6,72,color,ident,"rounded=1;")
            self.text(ident+"-heading",label,30,16,w-52,36,22,ident,f"fontStyle=1;fontColor={color};")
            self.text(ident+"-type",caption,30,60,w-52,44,18,ident,f"fontColor={self.muted};")
        else:
            self.vertex(ident,"",x,y,w,h,f"rounded=1;arcSize=8;strokeColor={color};container=1;collapsible=0;",parent,kind)
            self.ornament(ident+"-rail",0,12,5,h-24,color,ident,"rounded=1;")
            self.ornament(ident+"-depth",19,19,50,50,color,ident,"rounded=1;arcSize=20;opacity=35;")
            self.ornament(ident+"-badge",16,15,50,50,tint,ident,f"rounded=1;arcSize=20;strokeColor={color};strokeWidth=1;")
            self.glyph(ident+"-glyph",ROLES[kind][1],24,23,34,color,ident)
            self.text(ident+"-type",caption,80,18,w-98,52,18,ident,f"fontColor={color};fontStyle=1;")
            self.text(ident+"-name",label,20,82,w-40,52,22,ident,"fontStyle=1;")
            if detail: self.text(ident+"-detail",detail,20,145,w-40,h-156,18,ident,f"fontColor={self.muted};")
            self.ornament(ident+"-foot",w-64,h-7,42,3,color,ident)
        return ident

    def glyph(self, ident, symbol, x, y, size, color, parent):
        if symbol not in {"globe","balance","network","tunnel","server","scale","function","queue","bucket","disk","folder","meter"}:
            return super().glyph(ident,symbol,x,y,size,color,parent)
        stencil=ET.Element("shape",w="40",h="40",aspect="fixed",strokewidth="inherit")
        ET.SubElement(stencil,"background"); fg=ET.SubElement(stencil,"foreground")
        ET.SubElement(fg,"strokewidth",width="2"); ET.SubElement(fg,"linejoin",join="round")
        def path(points,close=False):
            p=ET.SubElement(fg,"path")
            for i,(a,b) in enumerate(points): ET.SubElement(p,"move" if i==0 else "line",x=str(a),y=str(b))
            if close: ET.SubElement(p,"close")
            ET.SubElement(fg,"stroke")
        def shape(tag,a,b,w,h):
            ET.SubElement(fg,tag,x=str(a),y=str(b),w=str(w),h=str(h));ET.SubElement(fg,"stroke")
        if symbol=="globe":
            shape("ellipse",3,3,34,34);shape("ellipse",12,3,16,34);path([(3,20),(37,20)])
        elif symbol in ("balance","network"):
            shape("rect",14,3,12,9);path([(20,12),(20,22),(6,22),(6,28)]);path([(20,22),(34,22),(34,28)])
            shape("rect",1,28,10,9);shape("rect",29,28,10,9)
        elif symbol=="server":
            for row in (4,16,28): shape("rect",4,row,32,9);shape("ellipse",8,row+3,2,2);path([(17,row+5),(31,row+5)])
        elif symbol=="scale":
            path([(4,35),(4,24),(13,24),(13,16),(23,16),(23,6),(36,6)])
            path([(27,2),(36,6),(32,15)])
        elif symbol=="function":
            path([(10,3),(17,3),(29,36)]);path([(20,15),(9,36)]);path([(29,36),(35,36)])
        elif symbol=="queue":
            for a in (3,15,27):shape("rect",a,12,9,17)
            path([(3,35),(36,35),(31,31)])
        elif symbol=="bucket":
            shape("ellipse",4,4,32,8);path([(4,8),(9,35),(31,35),(36,8)])
            path([(13,20),(27,20)])
        elif symbol=="disk":
            shape("rect",3,5,34,30);shape("ellipse",11,10,18,18);shape("ellipse",18,17,4,4)
        elif symbol=="folder":
            path([(3,9),(16,9),(20,14),(37,14),(37,34),(3,34)],True)
        elif symbol=="meter":
            shape("ellipse",3,3,34,34);path([(20,20),(31,11)]);path([(8,29),(32,29)])
        else:
            path([(2,10),(10,4),(18,10),(18,31),(10,37),(2,31)],True)
            path([(22,10),(30,4),(38,10),(38,31),(30,37),(22,31)],True);path([(10,20),(30,20)])
        return self.ornament(ident,x,y,size,size,"none",parent,f"shape=stencil({encode(stencil)});strokeColor={color};strokeWidth=2;")
