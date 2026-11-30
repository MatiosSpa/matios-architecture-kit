"""Native BPMN 2.0.2 notation with MATIOS Signature decoration."""
import math
import xml.etree.ElementTree as ET

from build_uml import Graph, SIGNATURE, tr, encode

TRIGGERS = {
    "none": tr("None", "Simple", "Simples"),
    "message": tr("Message", "Mensaje", "Mensagem"),
    "timer": tr("Timer", "Temporizador", "Temporizador"),
    "conditional": tr("Conditional", "Condicional", "Condicional"),
    "signal": tr("Signal", "Señal", "Sinal"),
    "multiple": tr("Multiple", "Múltiple", "Múltiplo"),
    "parallel-multiple": tr("Parallel multiple", "Múltiple paralelo", "Múltiplo paralelo"),
    "error": tr("Error", "Error", "Erro"),
    "escalation": tr("Escalation", "Escalación", "Escalonamento"),
    "cancel": tr("Cancel", "Cancelación", "Cancelamento"),
    "compensation": tr("Compensation", "Compensación", "Compensação"),
    "link": tr("Link", "Enlace", "Ligação"),
    "terminate": tr("Terminate", "Terminación", "Término"),
}
CONTEXTS = {
    "start": (tr("Start", "Inicio", "Início"), "none message timer conditional signal multiple parallel-multiple"),
    "event-start": (tr("Event subprocess start", "Inicio de subproceso de evento", "Início de subprocesso de evento"), "message timer conditional signal error escalation multiple parallel-multiple"),
    "event-start-noninterrupt": (tr("Non-interrupting start", "Inicio no interruptivo", "Início não interruptivo"), "message timer conditional signal escalation multiple parallel-multiple"),
    "catch": (tr("Intermediate catch", "Captura intermedia", "Captura intermediária"), "message timer conditional signal link multiple parallel-multiple"),
    "throw": (tr("Intermediate throw", "Lanzamiento intermedio", "Lançamento intermediário"), "none message signal escalation compensation link multiple"),
    "boundary": (tr("Boundary", "Borde", "Borda"), "message timer conditional signal error escalation cancel compensation multiple parallel-multiple"),
    "boundary-noninterrupt": (tr("Non-interrupting boundary", "Borde no interruptivo", "Borda não interruptiva"), "message timer conditional signal escalation multiple parallel-multiple"),
    "end": (tr("End", "Fin", "Fim"), "none message signal error escalation cancel compensation multiple terminate"),
}
EVENTS = {}
for context, (label, triggers) in CONTEXTS.items():
    for trigger in triggers.split():
        EVENTS[f"{context}-{trigger}"] = (context, trigger, {l: label[l]+" · "+TRIGGERS[trigger][l] for l in label})

ACTIVITIES = {
    "task": tr("Task", "Tarea", "Tarefa"),
    "user-task": tr("User task", "Tarea de usuario", "Tarefa de usuário"),
    "service-task": tr("Service task", "Tarea de servicio", "Tarefa de serviço"),
    "manual-task": tr("Manual task", "Tarea manual", "Tarefa manual"),
    "script-task": tr("Script task", "Tarea de script", "Tarefa de script"),
    "business-rule-task": tr("Business rule", "Regla de negocio", "Regra de negócio"),
    "send-task": tr("Send task", "Tarea de envío", "Tarefa de envio"),
    "receive-task": tr("Receive task", "Tarea de recepción", "Tarefa de recebimento"),
    "loop-task": tr("Loop task", "Tarea con bucle", "Tarefa em ciclo"),
    "parallel-task": tr("Parallel instances", "Instancias paralelas", "Instâncias paralelas"),
    "sequential-task": tr("Sequential instances", "Instancias secuenciales", "Instâncias sequenciais"),
    "compensation-task": tr("Compensation handler", "Acción compensatoria", "Ação compensatória"),
    "call-activity": tr("Call activity", "Actividad de llamada", "Atividade de chamada"),
    "subprocess": tr("Subprocess", "Subproceso", "Subprocesso"),
    "expanded-subprocess": tr("Expanded subprocess", "Subproceso expandido", "Subprocesso expandido"),
    "event-subprocess": tr("Event subprocess", "Subproceso de evento", "Subprocesso de evento"),
    "transaction": tr("Transaction", "Transacción", "Transação"),
    "ad-hoc-subprocess": tr("Ad-hoc subprocess", "Subproceso ad hoc", "Subprocesso ad hoc"),
}
GATEWAYS = {
    "exclusive": tr("Exclusive", "Exclusiva", "Exclusivo"),
    "inclusive": tr("Inclusive", "Inclusiva", "Inclusivo"),
    "parallel": tr("Parallel", "Paralela", "Paralelo"),
    "complex": tr("Complex", "Compleja", "Complexo"),
    "event-based": tr("Event-based", "Basada en eventos", "Baseado em eventos"),
    "event-exclusive-start": tr("Event instantiation", "Inicio por evento", "Início por evento"),
    "event-parallel-start": tr("Parallel event instantiation", "Inicio por eventos paralelos", "Início por eventos paralelos"),
}
SHAPES = {k: (v[2], 56, 56) for k, v in EVENTS.items()}
SHAPES.update({k: (v, 280, 130) for k, v in ACTIVITIES.items()})
for key in ("expanded-subprocess", "event-subprocess", "transaction", "ad-hoc-subprocess"):
    SHAPES[key] = (ACTIVITIES[key], 600, 340)
SHAPES.update({"gateway-"+k: (v, 80, 80) for k, v in GATEWAYS.items()})
SHAPES.update({
    "pool": (tr("Participant", "Participante", "Participante"), 600, 380),
    "black-box-pool": (tr("Participant", "Participante", "Participante"), 340, 100),
    "lane": (tr("Responsibility", "Responsabilidad", "Responsabilidade"), 400, 320),
    "data-object": (tr("Data object", "Objeto de datos", "Objeto de dados"), 80, 100),
    "data-input": (tr("Data input", "Entrada de datos", "Entrada de dados"), 80, 100),
    "data-output": (tr("Data output", "Salida de datos", "Saída de dados"), 80, 100),
    "data-collection": (tr("Data collection", "Colección de datos", "Coleção de dados"), 80, 100),
    "data-store": (tr("Data store", "Almacén de datos", "Armazenamento"), 150, 100),
    "annotation": (tr("Text annotation", "Anotación", "Anotação"), 310, 110),
    "group": (tr("Group", "Grupo", "Grupo"), 600, 340),
    "choreography-task": (tr("Choreography task", "Tarea de coreografía", "Tarefa de coreografia"), 360, 210),
    "sub-choreography": (tr("Sub-choreography", "Subcoreografía", "Subcoreografia"), 360, 230),
    "call-choreography": (tr("Call choreography", "Llamada de coreografía", "Chamada de coreografia"), 360, 210),
    "conversation": (tr("Conversation", "Conversación", "Conversação"), 310, 160),
    "sub-conversation": (tr("Sub-conversation", "Subconversación", "Subconversação"), 310, 160),
    "call-conversation": (tr("Call conversation", "Llamada de conversación", "Chamada de conversação"), 310, 160),
})
EDGES = {
    "sequence-flow": (tr("Sequence flow", "Flujo de secuencia", "Fluxo de sequência"), "endArrow=block;endFill=1;"),
    "conditional-flow": (tr("Conditional flow", "Flujo condicional", "Fluxo condicional"), "startArrow=diamond;startFill=0;endArrow=block;endFill=1;"),
    "default-flow": (tr("Default flow", "Flujo predeterminado", "Fluxo padrão"), "startArrow=dash;endArrow=block;endFill=1;"),
    "message-flow": (tr("Message flow", "Flujo de mensaje", "Fluxo de mensagem"), "startArrow=oval;startFill=0;startSize=8;endArrow=block;endFill=0;dashed=1;dashPattern=6 4;"),
    "association": (tr("Association", "Asociación", "Associação"), "endArrow=none;dashed=1;dashPattern=1 4;"),
    "directed-association": (tr("Directed association", "Asociación dirigida", "Associação direcionada"), "endArrow=open;endFill=0;dashed=1;dashPattern=1 4;"),
    "data-association": (tr("Data association", "Asociación de datos", "Associação de dados"), "endArrow=open;endFill=0;dashed=1;dashPattern=1 4;"),
    "conversation-link": (tr("Conversation link", "Enlace de conversación", "Vínculo de conversação"), "shape=link;endArrow=none;width=4;"),
}


class BpmnGraph(Graph):
    def cell(self, ident, label, style, parent="1", **flags):
        if "umlKind" in flags:
            flags["bpmnKind"] = flags.pop("umlKind")
        return super().cell(ident, label, style, parent, **flags)

    def get(self, ident):
        for node in self.root:
            if node.get("id") == ident:
                return node if node.tag == "mxCell" else node.find("mxCell")
        raise KeyError(ident)

    def edge(self, ident, source, target, kind="sequence-flow", label="", points=None, parent="1", extra=""):
        properties = EDGES[kind][1] if kind in EDGES else "endArrow=none;"
        style = (f"html=0;fontFamily=Arial;fontSize=18;fontColor={self.ink};strokeColor={self.muted};"
                 f"strokeWidth=2;labelBackgroundColor={self.bg};edgeStyle=none;rounded=0;startArrow=none;"
                 f"endSize=12;startSize=12;{properties}{extra}")
        cell = self.cell(ident, label, style, parent, edge="1", bpmnKind=kind)
        if kind == "decoration":
            cell.set("connectable", "0")
        for key, value in (("source", source), ("target", target)):
            if value:
                cell.set(key, value)
        geom = ET.SubElement(cell, "mxGeometry", relative="1", **{"as": "geometry"})
        if points:
            if not source and not target:
                for key, (x, y) in zip(("sourcePoint", "targetPoint"), (points[0], points[-1])):
                    ET.SubElement(geom, "mxPoint", x=str(x), y=str(y), **{"as": key})
                points = points[1:-1]
            if points:
                array = ET.SubElement(geom, "Array", **{"as": "points"})
                for x, y in points:
                    ET.SubElement(array, "mxPoint", x=str(x), y=str(y))
        return ident

    def stroke(self, ident, points, parent, color, extra=""):
        return self.edge(ident, None, None, "decoration", points=points, parent=parent,
                         extra=f"strokeColor={color};strokeWidth=1.8;{extra}")

    def glyph(self, symbol, ident, parent, x, y, size, ink, filled=False):
        """Draw marker geometry, never an external image or a font pictogram."""
        fill = ink if filled else "none"
        def shape(suffix, xx, yy, w, h, style="", color=fill):
            self.ornament(ident+suffix, x+xx*size, y+yy*size, w*size, h*size, color, parent,
                          f"strokeColor={ink};strokeWidth=1.6;{style}")
        def line(suffix, pts, extra=""):
            self.stroke(ident+suffix, [(x+a*size,y+b*size) for a,b in pts], parent, ink, extra)
        def polygon(suffix, pts):
            stencil=ET.Element("shape",w="100",h="100",aspect="fixed",strokewidth="inherit")
            ET.SubElement(stencil,"background")
            foreground=ET.SubElement(stencil,"foreground")
            path=ET.SubElement(foreground,"path")
            for i,(a,b) in enumerate(pts):
                ET.SubElement(path,"move" if i==0 else "line",x=str(a*100),y=str(b*100))
            ET.SubElement(path,"close")
            ET.SubElement(foreground,"fillstroke")
            shape(suffix,0,0,1,1,"shape=stencil("+encode(stencil)+");")
        if symbol in ("none", "task"):
            return
        if symbol in ("message", "send", "receive"):
            shape("-box", .08,.22,.84,.56)
            # Fold remains visible even when the throwing envelope is filled.
            self.stroke(ident+"-fold", [(x+.08*size,y+.22*size),(x+.5*size,y+.57*size),(x+.92*size,y+.22*size)], parent,
                      self.fill if filled else ink)
        elif symbol == "timer":
            shape("-clock",.08,.08,.84,.84,"ellipse;", "none")
            for i in range(12):
                a=i*math.pi/6
                line(f"-tick-{i}",[(.5+.33*math.sin(a),.5+.33*math.cos(a)),(.5+.39*math.sin(a),.5+.39*math.cos(a))])
            line("-hands",[(.5,.22),(.5,.5),(.73,.63)])
        elif symbol == "signal":
            shape("-triangle",.12,.08,.76,.84,"triangle;direction=north;")
        elif symbol == "multiple":
            polygon("-pentagon",[(.5,.05),(.95,.38),(.78,.92),(.22,.92),(.05,.38)])
        elif symbol in ("parallel", "parallel-multiple", "complex", "cancel"):
            if symbol == "cancel":
                shape("-cross",.12,.12,.76,.76,"shape=cross;size=0.22;rotation=45;",fill)
            else:
                shape("-plus",.1,.1,.8,.8,"shape=cross;size=0.22;",fill if symbol=="parallel-multiple" else ink)
                if symbol == "complex":
                    shape("-diagonal",.1,.1,.8,.8,"shape=cross;size=0.16;rotation=45;",ink)
        elif symbol == "exclusive":
            line("-one",[(.2,.2),(.8,.8)],"strokeWidth=3;")
            line("-two",[(.8,.2),(.2,.8)],"strokeWidth=3;")
        elif symbol == "inclusive":
            shape("-circle",.12,.12,.76,.76,"ellipse;strokeWidth=3;", "none")
        elif symbol == "terminate":
            shape("-dot",.08,.08,.84,.84,"ellipse;",ink)
        elif symbol == "compensation":
            shape("-left",.02,.15,.45,.7,"triangle;direction=west;")
            shape("-right",.48,.15,.45,.7,"triangle;direction=west;")
        elif symbol == "error":
            polygon("-bolt",[(.18,.9),(.42,.12),(.55,.58),(.82,.1),(.6,.88),(.45,.45)])
        elif symbol == "escalation":
            polygon("-chevron",[(.12,.9),(.5,.08),(.88,.9),(.5,.64)])
        elif symbol == "link":
            polygon("-arrow",[(.08,.32),(.58,.32),(.58,.12),(.94,.5),(.58,.88),(.58,.68),(.08,.68)])
        elif symbol in ("conditional", "script", "business-rule"):
            shape("-page",.15,.08,.7,.84,"shape=note;size=5;" if symbol=="script" else "", "none")
            for i in range(3):
                line(f"-row-{i}",[(.23,.33+i*.19),(.77,.33+i*.19)])
            if symbol == "business-rule":
                line("-column",[(.43,.1),(.43,.9)])
        elif symbol == "user":
            shape("-head",.35,.05,.3,.3,"ellipse;",ink)
            line("-body",[(.5,.35),(.5,.64),(.22,.94)])
            line("-leg",[(.5,.64),(.78,.94)])
            line("-arms",[(.12,.5),(.88,.5)])
        elif symbol == "manual":
            line("-hand",[(.12,.65),(.1,.38),(.24,.34),(.3,.52),(.3,.12),(.42,.1),(.46,.46),(.5,.08),(.62,.1),(.63,.46),(.7,.16),(.82,.2),(.8,.55),(.92,.38),(.98,.48),(.76,.92),(.34,.92),(.12,.65)])
        elif symbol == "service":
            for i in range(8):
                a=i*math.pi/4
                shape(f"-tooth-{i}",.42+.32*math.sin(a),.42+.32*math.cos(a),.16,.16,f"rotation={-i*45};",ink)
            shape("-gear",.18,.18,.64,.64,"ellipse;",ink)
            shape("-hole",.36,.36,.28,.28,"ellipse;",self.fill)
        elif symbol in ("parallel-instance", "sequential-instance"):
            for i in range(3):
                pts=[(.25+i*.25,.15),(.25+i*.25,.85)] if symbol=="parallel-instance" else [(.15,.25+i*.25),(.85,.25+i*.25)]
                line(f"-bar-{i}",pts,"strokeWidth=2.5;")
        elif symbol == "loop":
            pts=[(.5+.34*math.cos(a),.5+.34*math.sin(a)) for a in [i*math.pi/12 for i in range(3,24)]]
            line("-loop",pts,"endArrow=block;endFill=1;endSize=5;")
        elif symbol == "collapsed":
            shape("-box",.05,.05,.9,.9,"",self.fill)
            line("-h",[(.22,.5),(.78,.5)])
            line("-v",[(.5,.22),(.5,.78)])
        elif symbol == "ad-hoc":
            pts=[(.06+i*.055,.5-.2*math.sin(i*math.pi/8)) for i in range(17)]
            line("-wave",pts,"strokeWidth=2.5;")

    def caption(self, ident, label, w, h):
        if label:
            self.text(ident+"-label", label, (w-240)/2, h+10, 240, 80, 18, ident, "align=center;verticalAlign=top;")

    def node(self, kind, ident, label, x, y, w=None, h=None, parent="1", role=None,
             participants=None):
        _, dw, dh = SHAPES[kind]
        w,h=w or dw,h or dh
        role=role or ("exception" if kind in EVENTS and EVENTS[kind][1] in ("error","cancel","terminate") else
                      "data" if kind.startswith("data-") else "system" if kind in ("user-task","manual-task","pool","lane","black-box-pool") else "service")
        accent,pale,dark,bright=SIGNATURE[role]
        tint,readable=(dark,bright) if self.theme=="dark" else (pale,accent)
        base=f"fillColor={tint};strokeColor={accent};"
        if kind in EVENTS:
            context,trigger,_=EVENTS[kind]
            dashed="noninterrupt" in context
            double=context in ("catch","throw","boundary","boundary-noninterrupt")
            throwing=context in ("throw","end")
            self.vertex(ident,"",x,y,w,h,base+f"ellipse;strokeWidth={4.5 if context=='end' else 1.8};"+("dashed=1;dashPattern=4 3;" if dashed else ""),parent,kind)
            self.get(ident).attrib.update(eventContext=context,eventTrigger=trigger,eventDirection="throw" if throwing else "catch",
                                           interrupting="not-applicable" if trigger=="compensation" else "false" if dashed else "true")
            if double:
                self.ornament(ident+"-inner",5,5,w-10,h-10,"none",ident,f"ellipse;strokeColor={accent};strokeWidth=1.4;"+("dashed=1;dashPattern=4 3;" if dashed else ""))
            self.glyph(trigger,ident+"-marker",ident,w*.22,h*.22,w*.56,readable,throwing)
            self.caption(ident,label,w,h)
            return ident
        if kind.startswith("gateway-"):
            subtype=kind.removeprefix("gateway-")
            self.vertex(ident,"",x,y,w,h,base+"rhombus;",parent,kind)
            if subtype.startswith("event-"):
                self.ornament(ident+"-event",w*.24,h*.24,w*.52,h*.52,"none",ident,f"ellipse;strokeColor={readable};strokeWidth=1.5;")
                if subtype=="event-based":
                    self.ornament(ident+"-event-inner",w*.29,h*.29,w*.42,h*.42,"none",ident,f"ellipse;strokeColor={readable};strokeWidth=1.3;")
                self.glyph("parallel" if subtype=="event-parallel-start" else "multiple",ident+"-marker",ident,w*.36,h*.36,w*.28,readable)
            else:
                self.glyph(subtype,ident+"-marker",ident,w*.24,h*.24,w*.52,readable)
            self.caption(ident,label,w,h)
            return ident
        if kind in ACTIVITIES:
            container=kind in ("expanded-subprocess","transaction","event-subprocess","ad-hoc-subprocess")
            extra="dashed=1;dashPattern=1 4;" if kind=="event-subprocess" else ""
            extra+="strokeWidth=4;" if kind=="call-activity" else ""
            extra+="container=1;collapsible=0;" if container else ""
            self.vertex(ident,"",x,y,w,h,base+"rounded=1;absoluteArcSize=1;arcSize=20;shadow=1;"+extra,parent,kind)
            if container:
                self.get(ident).set("container","1")
            if kind=="transaction":
                self.ornament(ident+"-transaction-border",6,6,w-12,h-12,"none",ident,f"rounded=1;absoluteArcSize=1;arcSize=16;strokeColor={accent};strokeWidth=1.5;")
            self.ornament(ident+"-rail",5,15,4,(55 if container else h-30),accent,ident)
            symbol=kind.removesuffix("-task")
            typed=symbol in ("user","service","manual","script","business-rule","send","receive")
            if typed:
                self.ornament(ident+"-badge-depth",18,20,38,38,accent,ident,"rounded=1;arcSize=20;opacity=35;")
                self.ornament(ident+"-badge",16,16,38,38,self.fill,ident,f"rounded=1;arcSize=20;strokeColor={readable};strokeWidth=1.5;")
                self.glyph(symbol,ident+"-type-marker",ident,20,20,30,readable,symbol=="send")
            tx=68 if typed else 24
            self.text(ident+"-name",label,tx,18,w-tx-20,48 if container else h-56,20,ident,"fontStyle=1;verticalAlign=top;")
            marker={"loop-task":"loop","parallel-task":"parallel-instance","sequential-task":"sequential-instance",
                    "compensation-task":"compensation","subprocess":"collapsed","ad-hoc-subprocess":"ad-hoc"}.get(kind)
            if marker:
                self.glyph(marker,ident+"-activity-marker",ident,w/2-12,h-32,24,readable)
            return ident
        if kind in ("pool","lane","black-box-pool"):
            self.vertex(ident,"",x,y,w,h,base+f"swimlane;horizontal=1;startSize={60 if kind!='black-box-pool' else h};container=1;collapsible=0;",parent,kind)
            self.ornament(ident+"-rail",0,0,5,60 if kind!="black-box-pool" else h,accent,ident)
            self.text(ident+"-name",label,22,12,w-44,38,20,ident,"fontStyle=1;")
            return ident
        if kind.startswith("data-"):
            self.vertex(ident,"",x,y,w,h,base+("shape=cylinder;" if kind=="data-store" else "shape=note;size=18;"),parent,kind)
            if kind in ("data-input","data-output"):
                self.glyph("link",ident+"-data-marker",ident,10,15,25,readable,kind=="data-output")
            if kind=="data-collection":
                self.glyph("parallel-instance",ident+"-collection",ident,w/2-14,h-32,28,readable)
            self.caption(ident,label,w,h)
            return ident
        if kind=="annotation":
            self.vertex(ident,"",x,y,w,h,"group;",parent,kind)
            self.stroke(ident+"-bracket",[(18,0),(0,0),(0,h),(18,h)],ident,readable)
            self.text(ident+"-name",label,22,6,w-28,h-12,18,ident)
            return ident
        if kind=="group":
            self.vertex(ident,label,x,y,w,h,f"fillColor=none;strokeColor={self.muted};rounded=1;arcSize=8;dashed=1;dashPattern=6 3 1 3;verticalAlign=top;align=left;",parent,kind)
            return ident
        if "choreography" in kind:
            self.vertex(ident,"",x,y,w,h,base+"rounded=1;absoluteArcSize=1;arcSize=16;"+("strokeWidth=4;" if kind=="call-choreography" else ""),parent,kind)
            a,b=participants or (tr("Initiator", "Iniciador", "Iniciador"),tr("Responder", "Receptor", "Receptor"))
            self.ornament(ident+"-initiator",2,2,w-4,46,self.fill,ident,"rounded=1;absoluteArcSize=1;arcSize=12;")
            self.ornament(ident+"-responder",2,h-48,w-4,46,"#40516A" if self.theme=="dark" else "#DCE3ED",ident,"rounded=1;absoluteArcSize=1;arcSize=12;")
            self.stroke(ident+"-top-line",[(0,48),(w,48)],ident,accent)
            self.stroke(ident+"-bottom-line",[(0,h-48),(w,h-48)],ident,accent)
            self.text(ident+"-initiator-name",a,14,9,w-28,30,18,ident,"align=center;")
            self.text(ident+"-responder-name",b,14,h-39,w-28,30,18,ident,"align=center;")
            self.text(ident+"-name",label,22,65,w-44,h-130,20,ident,"align=center;fontStyle=1;")
            if kind=="sub-choreography":
                self.glyph("collapsed",ident+"-collapsed",ident,w/2-10,h-76,20,readable)
            return ident
        if "conversation" in kind:
            self.vertex(ident,"",x,y,w,h,base+"shape=hexagon;size=0.18;"+("strokeWidth=4;" if kind=="call-conversation" else ""),parent,kind)
            self.text(ident+"-name",label,w*.2,35,w*.6,h-70,20,ident,"align=center;fontStyle=1;")
            if kind=="sub-conversation":
                self.glyph("collapsed",ident+"-collapsed",ident,w/2-11,h-34,22,readable)
            return ident
        raise ValueError(kind)
