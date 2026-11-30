"""Additional UML families and advanced scenarios, using native Signature shapes."""


def tr(en, es=None, pt=None):
    return dict(zip(("en", "es", "pt"), (en, es or en, pt or en)))


TITLES = {
    "object": tr("Object diagram", "Diagrama de objetos", "Diagrama de objetos"),
    "composite-structure": tr("Composite structure", "Estructura compuesta", "Estrutura composta"),
    "communication": tr("Communication diagram", "Diagrama de comunicación", "Diagrama de comunicação"),
    "timing": tr("Timing diagram", "Diagrama de tiempos", "Diagrama de tempo"),
    "interaction-overview": tr("Interaction overview", "Vista de interacciones", "Visão de interações"),
    "profile": tr("Profile diagram", "Diagrama de perfiles", "Diagrama de perfis"),
    "composite-state": tr("Composite states", "Estados compuestos", "Estados compostos"),
    "sequence-fragments": tr("Sequence fragments", "Fragmentos de secuencia", "Fragmentos de sequência"),
}
SHAPES = {
    "object": (tr("order : Order", "pedido : Pedido", "pedido : Pedido"), 340, 200),
    "structured-classifier": (tr("Structured classifier", "Clasificador estructurado", "Classificador estruturado"), 440, 300),
    "part": (tr("part : Type", "parte : Tipo", "parte : Tipo"), 290, 100),
    "interaction-use": (tr("Interaction", "Interacción", "Interação"), 320, 120),
    "timing-lifeline": (tr("order : Order", "pedido : Pedido", "pedido : Pedido"), 560, 250),
    "stereotype": (tr("Service", "Servicio", "Serviço"), 340, 200),
    "metaclass": (tr("Component"), 340, 160),
    "profile": (tr("ServiceProfile"), 440, 300),
    "composite-state": (tr("Composite state", "Estado compuesto", "Estado composto"), 440, 320),
    "state-region": (tr("Region", "Región", "Região"), 400, 240),
    "shallow-history": (tr("Shallow history", "Historia superficial", "Histórico superficial"), 52, 52),
    "deep-history": (tr("Deep history", "Historia profunda", "Histórico profundo"), 52, 52),
    "junction": (tr("Junction", "Unión", "Junção"), 24, 24),
    "entry-point": (tr("Entry point", "Punto de entrada", "Ponto de entrada"), 32, 32),
    "exit-point": (tr("Exit point", "Punto de salida", "Ponto de saída"), 32, 32),
    "terminate": (tr("Terminate", "Terminación", "Término"), 40, 40),
    **{f"fragment-{op}": (tr(op), 420, 260) for op in ("alt", "opt", "loop", "par", "break", "critical")},
}
EDGES = {
    "link": "endArrow=none;",
    "connector": "endArrow=none;",
    "extension": "endArrow=block;endFill=1;",
    "profile-application": "endArrow=open;endFill=0;dashed=1;",
    "timing-trace": "endArrow=none;",
    "duration-constraint": "startArrow=open;startFill=0;endArrow=open;endFill=0;",
}
EDGE_NAMES = {
    "link": tr("Instance link", "Enlace de instancias", "Vínculo de instâncias"),
    "connector": tr("Structure connector", "Conector estructural", "Conector estrutural"),
    "extension": tr("Stereotype extension", "Extensión de estereotipo", "Extensão de estereótipo"),
    "profile-application": tr("Profile application", "Aplicación de perfil", "Aplicação de perfil"),
    "timing-trace": tr("Timing trace", "Traza temporal", "Traçado temporal"),
    "duration-constraint": tr("Duration constraint", "Restricción de duración", "Restrição de duração"),
}


def node(g, kind, ident, label, x, y, w, h, parent, body, role, colors):
    accent, pale, dark, bright = colors
    tint, readable = (dark, bright) if g.theme == "dark" else (pale, accent)
    base = f"fillColor={g.fill};strokeColor={accent};"
    if kind in ("shallow-history", "deep-history", "junction", "entry-point", "exit-point", "terminate"):
        symbol = {"shallow-history": "H", "deep-history": "H*", "exit-point": "×", "terminate": "×"}.get(kind, "")
        shape = "text;strokeColor=none;" if kind == "terminate" else "ellipse;"
        if kind == "junction":
            base += f"fillColor={g.ink};strokeColor={g.ink};"
        return g.vertex(ident, symbol, x, y, w, h, base+shape+"fontSize=26;spacing=0;", parent, kind)
    if kind.startswith("fragment-") or kind == "interaction-use":
        op = "ref" if kind == "interaction-use" else kind.removeprefix("fragment-")
        frame_width = "width=100;" if op in ("break", "critical") else ""
        g.vertex(ident, "", x, y, w, h, base+"shape=umlFrame;fillColor=none;"+frame_width, parent, kind)
        g.text(ident+"-operator", op, 10, 4, 95, 28, 18, ident, f"fontStyle=1;fontColor={readable};")
        if kind == "interaction-use":
            g.badge(ident+"-badge", ident, 18, 55, 36, role, "action")
            g.text(ident+"-name", label, 68, 47, w-88, h-60, 20, ident, "fontStyle=1;")
        else:
            guard = body if body is not None else tr("[condition]", "[condición]", "[condição]")
            g.text(ident+"-guard", guard, 20, 42, w-40, 32, 18, ident)
            if op in ("alt", "par"):
                g.ornament(ident+"-divider", 0, h/2, w, 1, "none", ident,
                           f"shape=line;strokeColor={g.muted};strokeWidth=1;dashed=1;")
                g.text(ident+"-operand", "[else]" if op == "alt" else "", 20, h/2+12, w-40, 30, 18, ident)
        return ident
    if kind == "state-region":
        g.vertex(ident, "", x, y, w, h, "group;", parent, kind)
        g.text(ident+"-name", label, 12, 6, w-24, 26, 18, ident, f"fontColor={g.muted};")
        return ident
    outlines = {"profile": "shape=folder;tabWidth=110;tabHeight=28;",
                "composite-state": "rounded=1;absoluteArcSize=1;arcSize=16;"}
    g.vertex(ident, "", x, y, w, h, base+outlines.get(kind, "")+"shadow=1;", parent, kind)
    header_y = 30 if kind == "profile" else 0
    header_h = 92 if kind in ("object", "stereotype", "metaclass") else 80
    rounded = kind == "composite-state"
    g.ornament(ident+"-header", 2, header_y+2, w-4, header_h-4, tint, ident,
               "rounded=1;absoluteArcSize=1;arcSize=14;" if rounded else "")
    g.ornament(ident+"-rail", 2 if rounded else 0, 10 if rounded else header_y,
               4 if rounded else 5, h-20 if rounded else h-header_y, accent, ident)
    g.badge(ident+"-badge", ident, 16, header_y+20, 40, role, "class")
    tag = {"object": "instance", "stereotype": "«stereotype»", "metaclass": "«metaclass»", "profile": "«profile»"}.get(kind)
    if tag:
        g.text(ident+"-type", tag, 72, header_y+8, w-88, 26, 18, ident, f"fontColor={readable};")
    g.text(ident+"-name", label, 72, header_y+(36 if tag else 12), w-88, 50, 20, ident,
           "fontStyle="+("4;" if kind == "object" else "1;"))
    if kind in ("object", "stereotype"):
        g.ornament(ident+"-rule", 5, header_h, w-5, 1, g.line, ident)
        default = tr("id = 42\nstatus = PAID") if kind == "object" else tr("owner: String\nversion: String")
        g.text(ident+"-slots", body if body is not None else default, 18, header_h+14, w-36, h-header_h-24,
               18, ident, "fontFamily=Consolas;")
    if kind == "timing-lifeline":
        g.text(ident+"-ready", tr("Ready", "Listo", "Pronto"), 18, 105, 110, 30, 18, ident)
        g.text(ident+"-idle", tr("Idle", "Inactivo", "Inativo"), 18, 180, 110, 30, 18, ident)
        g.edge(ident+"-trace", None, None, "timing-trace", "",
               [(140, 195), (230, 195), (230, 120), (w-25, 120)], ident,
               f"strokeColor={accent};strokeWidth=3;")
    return ident


def legend(g, label, y):
    g.text("legend", label, 40, y, 790, 85, 18)


def sample_object(g):
    g.node("object", "order-instance", "order42 : Order", 40, 190, body=tr("id = 42\nstatus = PAID\ntotal = 120.00"))
    g.node("object", "customer-instance", "ana : Customer", 510, 190, body=tr('id = 7\nname = "Ana"'), role="system")
    g.node("object", "line-one", "line1 : OrderLine", 40, 560, body=tr('sku = "A100"\nquantity = 2\nprice = 30.00'), role="data")
    g.node("object", "line-two", "line2 : OrderLine", 510, 560, body=tr('sku = "B200"\nquantity = 1\nprice = 60.00'), role="data")
    g.edge("customer-link", "order-instance", "customer-instance", "link", "customer")
    g.edge("line-link-one", "order-instance", "line-one", "link", "lines")
    g.edge("line-link-two", "order-instance", "line-two", "link", "lines")
    legend(g, tr("Snapshot of instances: underlined names, concrete slots and links.",
                 "Instantánea de instancias: nombres subrayados, valores y enlaces.",
                 "Retrato de instâncias: nomes sublinhados, valores e vínculos."), 825)


def sample_composite_structure(g):
    g.node("structured-classifier", "checkout-structure", "Checkout", 60, 200, 760, 620)
    g.node("port", "public-port", "", -12, 218, parent="checkout-structure", role="system")
    g.text("public-contract", "IOrders", 65, 370, 120, 30, 18)
    g.node("part", "controller-part", "api : OrderController", 100, 180, 550, 110, parent="checkout-structure")
    g.node("port", "controller-in", "", -12, 43, parent="controller-part")
    g.node("port", "controller-out", "", 263, 98, parent="controller-part")
    g.node("part", "store-part", "store : OrderStore", 100, 420, 550, 110, parent="checkout-structure", role="data")
    g.node("port", "store-in", "", 263, -12, parent="store-part", role="data")
    g.edge("delegation", "public-port", "controller-in", "connector", parent="checkout-structure")
    g.edge("internal-connector", "controller-out", "store-in", "connector", "IOrderStore", parent="checkout-structure")
    legend(g, tr("Boundary port delegates to an internal part. Parts are roles, not instances.",
                 "El puerto externo delega en una parte interna. Las partes son roles, no instancias.",
                 "A porta externa delega a uma parte interna. Partes são papéis, não instâncias."), 885)


def sample_communication(g):
    # Communication lifeline heads are role rectangles, without a vertical time axis.
    for ident, label, x, y, role in (("ui-role", "ui : Client", 40, 220, "system"),
                                   ("orders-role", "svc : Orders", 480, 220, "service"),
                                   ("store-role", "repo : Store", 480, 600, "data")):
        g.node("part", ident, label, x, y, 300, 110, role=role)
    g.edge("ui-orders-link", "ui-role", "orders-role", "link")
    g.edge("orders-store-link", "orders-role", "store-role", "link")
    # Message arrows run alongside links; numbered labels define the order.
    g.edge("message-one", "ui-role", "orders-role", "sync-message", "1: createOrder()",
           [(190, 165), (630, 165)], extra="exitX=0.5;exitY=0;entryX=0.5;entryY=0;")
    g.edge("message-save", "orders-role", "store-role", "sync-message", "1.1: save(order)",
           [(415, 308), (415, 655)], extra="exitX=0;exitY=0.8;entryX=0;entryY=0.5;")
    g.edge("message-reply", "store-role", "orders-role", "return-message", "1.2: orderId",
           [(815, 655), (815, 275)], extra="exitX=1;exitY=0.5;entryX=1;entryY=0.5;")
    legend(g, tr("Read numbered messages in order. Plain lines identify communication links.",
                 "Lee los mensajes en orden numérico. Las líneas simples representan enlaces.",
                 "Leia as mensagens em ordem numérica. Linhas simples representam vínculos."), 800)


def sample_timing(g):
    g.node("timing-lifeline", "payment-timing", "payment : Payment", 40, 190, 800, 250, role="service")
    g.node("timing-lifeline", "stock-timing", "stock : Inventory", 40, 520, 800, 250, role="data")
    # Each trace has a different transition instant, on the same millisecond scale.
    trace = g.root.find("mxCell[@id='stock-timing-trace']/mxGeometry/Array")
    for point in trace:
        point.set("x", "410")
    g.edge("duration", None, None, "duration-constraint", "{180 ms}", [(270, 480), (450, 480)])
    g.edge("time-axis", None, None, "directed-association", "", [(180, 830), (815, 830)])
    for i, value in enumerate((0, 200, 400, 600)):
        x = 180+value
        g.ornament(f"tick-{i}", x, 825, 1, 10, g.muted, "1")
        g.text(f"time-{i}", str(value), x-20, 845, 60, 30, 18)
    g.text("time-unit", "t / ms", 715, 900, 100, 30, 18)
    legend(g, tr("Time advances rightward. Payment changes at 90 ms; stock at 270 ms.",
                 "El tiempo avanza a la derecha. Pago cambia a 90 ms; inventario a 270 ms.",
                 "O tempo avança à direita. Pagamento muda em 90 ms; estoque em 270 ms."), 965)


def sample_interaction_overview(g):
    g.node("initial", "overview-start", "", 434, 160)
    g.node("interaction-use", "validate-ref", "ValidateOrder", 285, 250, 330)
    g.node("decision", "overview-choice", "", 410, 445)
    g.node("interaction-use", "payment-ref", "TakePayment", 40, 625, 350)
    g.node("interaction-use", "reject-ref", "RejectOrder", 510, 625, 350, role="exception")
    g.node("decision", "overview-merge", "", 410, 865)
    g.node("final", "overview-final", "", 431, 1030)
    g.edge("overview-begin", "overview-start", "validate-ref", "control-flow")
    g.edge("overview-check", "validate-ref", "overview-choice", "control-flow")
    g.edge("overview-valid", "overview-choice", "payment-ref", "control-flow", "[valid]", [(215, 485)], extra="exitX=0;exitY=0.5;entryX=0.5;entryY=0;")
    g.edge("overview-invalid", "overview-choice", "reject-ref", "control-flow", "[else]", [(685, 485)], extra="exitX=1;exitY=0.5;entryX=0.5;entryY=0;")
    g.edge("payment-merge", "payment-ref", "overview-merge", "control-flow", points=[(215, 905)], extra="exitX=0.5;exitY=1;entryX=0;entryY=0.5;")
    g.edge("reject-merge", "reject-ref", "overview-merge", "control-flow", points=[(685, 905)], extra="exitX=0.5;exitY=1;entryX=1;entryY=0.5;")
    g.edge("overview-end", "overview-merge", "overview-final", "control-flow")
    legend(g, tr("Each ref invokes an interaction. Guards select one route; the diamond merges it.",
                 "Cada ref invoca una interacción. Las guardas eligen una ruta; el rombo la reúne.",
                 "Cada ref invoca uma interação. Guardas escolhem uma rota; o losango a reúne."), 1120)


def sample_profile(g):
    g.node("profile", "service-profile", "ServiceProfile", 40, 180, 810, 420)
    g.node("stereotype", "service-stereotype", "Service", 35, 155, 340, 200, parent="service-profile", body=tr("owner: String\nversion: String"))
    g.node("metaclass", "component-metaclass", "Component", 440, 155, 340, 200, parent="service-profile", role="infrastructure")
    g.edge("extends-metaclass", "service-stereotype", "component-metaclass", "extension", parent="service-profile")
    g.node("package", "orders-model", "OrdersModel", 40, 760, 810, 330, role="system")
    g.node("component", "tagged-service", "«Service»\nOrders API", 240, 150, 400, 130, parent="orders-model")
    g.text("tag-values", '{owner = "Orders", version = "1.0"}', 35, 285, 740, 32, 18, "orders-model", "align=center;")
    g.edge("apply-profile", "orders-model", "service-profile", "profile-application", "«apply»",
           extra="exitX=0.5;exitY=0.090909;exitPerimeter=0;entryX=0.5;entryY=1;entryPerimeter=0;")
    legend(g, tr("Extension targets a metaclass. The model applies the profile and its stereotype.",
                 "La extensión apunta a una metaclase. El modelo aplica el perfil y su estereotipo.",
                 "A extensão aponta a uma metaclasse. O modelo aplica o perfil e seu estereótipo."), 1150)


def sample_composite_state(g):
    g.node("initial", "outer-initial", "", 434, 160)
    g.node("composite-state", "fulfillment", tr("Fulfillment", "Preparación", "Preparação"), 70, 280, 760, 670)
    g.node("state-region", "fulfillment-region", tr("Order workflow", "Flujo del pedido", "Fluxo do pedido"), 25, 95, 710, 550, parent="fulfillment")
    g.node("initial", "region-initial", "", 45, 70, parent="fulfillment-region")
    g.node("shallow-history", "resume-history", "", 585, 60, parent="fulfillment-region")
    g.node("state", "packing", tr("Packing", "Empacando", "Embalando"), 220, 155, 300, parent="fulfillment-region")
    g.node("state", "dispatching", tr("Dispatching", "Despachando", "Despachando"), 220, 330, 300, parent="fulfillment-region", role="infrastructure")
    g.node("final", "region-final", "", 351, 490, parent="fulfillment-region")
    g.node("final", "outer-final", "", 431, 1080)
    g.edge("enter-composite", "outer-initial", "fulfillment", "transition")
    g.edge("region-default", "region-initial", "packing", "transition", points=[(61, 205)], parent="fulfillment-region", extra="exitX=0.5;exitY=1;entryX=0;entryY=0.5;")
    g.edge("history-default", "resume-history", "packing", "transition", points=[(611, 205)], parent="fulfillment-region", extra="exitX=0.5;exitY=1;entryX=1;entryY=0.5;")
    g.edge("pack-done", "packing", "dispatching", "transition", "packed", parent="fulfillment-region")
    g.edge("dispatch-done", "dispatching", "region-final", "transition", "sent", parent="fulfillment-region")
    g.edge("complete-composite", "fulfillment", "outer-final", "transition")
    # External self-transition re-enters through history; use boundary waypoints.
    g.edge("resume", "fulfillment", "resume-history", "transition", "resume", [(865, 615), (865, 350), (706, 350)],
           extra="exitX=1;exitY=0.5;entryX=0.5;entryY=0;")
    legend(g, tr("H restores the last active direct substate; completion leaves the composite state.",
                 "H restaura el último subestado directo activo; la finalización sale del compuesto.",
                 "H restaura o último subestado direto ativo; a conclusão sai do estado composto."), 1160)


def sample_sequence_fragments(g):
    # Frames precede lifelines in paint order, so message endpoints stay visible.
    g.node("fragment-loop", "retry-loop", "loop", 35, 340, 825, 650, body=tr("[retry < 3]"))
    g.node("fragment-alt", "result-alt", "alt", 20, 165, 785, 410, parent="retry-loop", body=tr("[ok]"))
    for ident, label, x, role in (("client-fragment", "ui : Client", 65, "system"),
                                 ("service-fragment", "svc : Orders", 360, "service"),
                                 ("gateway-fragment", "pay : Gateway", 655, "infrastructure")):
        g.node("lifeline", ident, label, x, 170, 180, 870, role=role)
    def message(ident, source, target, y, kind, label):
        fraction = (y-170)/870
        g.edge(ident, source, target, kind, label, extra=f"exitX=0.5;exitY={fraction};entryX=0.5;entryY={fraction};exitPerimeter=0;entryPerimeter=0;verticalAlign=bottom;")
    message("charge-attempt", "service-fragment", "gateway-fragment", 455, "sync-message", "authorize()")
    message("approved-reply", "gateway-fragment", "service-fragment", 625, "return-message", "token")
    message("approved-notify", "service-fragment", "client-fragment", 680, "async-message", "confirmed")
    message("declined-reply", "gateway-fragment", "service-fragment", 825, "return-message", "declined")
    legend(g, tr("Nested alt operands select a result inside loop. Edit guards and message anchors.",
                 "Los operandos alt eligen un resultado dentro de loop. Edita guardas y anclajes.",
                 "Operandos alt escolhem um resultado dentro de loop. Edite guardas e âncoras."), 1105)


BUILDERS = dict(zip(TITLES, (sample_object, sample_composite_structure, sample_communication,
                           sample_timing, sample_interaction_overview, sample_profile,
                           sample_composite_state, sample_sequence_fragments)))
