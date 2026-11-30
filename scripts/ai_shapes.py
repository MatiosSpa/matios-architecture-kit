"""Provider-neutral AI architecture vocabulary in native MATIOS Signature geometry."""
import xml.etree.ElementTree as ET
from build_uml import SIGNATURE, encode, tr
from cloud_shapes import CloudGraph

# Stable shape identifiers, localized captions, responsibility role and inline glyph.
DEFINITIONS = [
 ('user',tr('User','Usuario','Usuário'),'system','person'),
 ('conversation',tr('Conversation','Conversación','Conversa'),'system','prompt'),
 ('prompt',tr('Prompt template','Plantilla de instrucciones','Modelo de instruções'),'service','prompt'),
 ('context',tr('Context builder','Constructor de contexto','Construtor de contexto'),'service','layers'),
 ('token-budget',tr('Token budget','Presupuesto de tokens','Orçamento de tokens'),'note','meter'),
 ('language-model',tr('Language model','Modelo de lenguaje','Modelo de linguagem'),'service','neural'),
 ('model-router',tr('Model router','Enrutador de modelos','Roteador de modelos'),'infrastructure','network'),
 ('model-endpoint',tr('Model endpoint','Acceso al modelo','Acesso ao modelo'),'service','neural'),
 ('multimodal-model',tr('Multimodal model','Modelo multimodal','Modelo multimodal'),'service','vision'),
 ('image-input',tr('Image input','Entrada de imagen','Entrada de imagem'),'data','vision'),
 ('audio-input',tr('Audio input','Entrada de audio','Entrada de áudio'),'data','wave'),
 ('schema',tr('Output schema','Esquema de salida','Esquema de saída'),'data','code'),
 ('validator',tr('Output validator','Validador de salida','Validador de saída'),'data','check'),
 ('response',tr('Response','Respuesta','Resposta'),'system','prompt'),
 ('refusal',tr('Abstention / refusal','Abstención / rechazo','Abstenção / recusa'),'exception','stop'),
 ('document',tr('Source document','Documento fuente','Documento de origem'),'data','log'),
 ('parser',tr('Document parser','Analizador de documentos','Analisador de documentos'),'service','code'),
 ('chunker',tr('Chunking','Fragmentación','Fragmentação'),'service','layers'),
 ('embedding',tr('Embedding model','Modelo de embeddings','Modelo de embeddings'),'service','embedding'),
 ('vector-store',tr('Vector index','Índice vectorial','Índice vetorial'),'data','embedding'),
 ('keyword-index',tr('Keyword index','Índice de palabras','Índice de palavras'),'data','log'),
 ('retriever',tr('Retriever','Recuperador','Recuperador'),'service','search'),
 ('reranker',tr('Reranker','Reordenador','Reordenador'),'service','rank'),
 ('citation',tr('Source citations','Citas de fuentes','Citações de fontes'),'data','certificate'),
 ('access-filter',tr('Access filter','Filtro de acceso','Filtro de acesso'),'data','shield'),
 ('redactor',tr('Data redaction','Redacción de datos sensibles','Remoção de dados sensíveis'),'data','shield'),
 ('agent',tr('Agent runtime','Ejecución del agente','Execução do agente'),'service','agent'),
 ('planner',tr('Task planner','Planificador de tareas','Planejador de tarefas'),'service','policy'),
 ('step-budget',tr('Step / cost budget','Límite de pasos y costo','Limite de passos e custo'),'note','meter'),
 ('stop-condition',tr('Stop condition','Condición de parada','Condição de parada'),'exception','stop'),
 ('memory',tr('Scoped memory','Memoria delimitada','Memória delimitada'),'data','database'),
 ('tool-proposal',tr('Tool proposal','Propuesta de herramienta','Proposta de ferramenta'),'service','tool'),
 ('policy-gate',tr('Policy gate','Control de políticas','Controle de políticas'),'data','shield'),
 ('approval',tr('Human approval','Aprobación humana','Aprovação humana'),'system','person'),
 ('executor',tr('Tool executor','Ejecutor de herramientas','Executor de ferramentas'),'infrastructure','tool'),
 ('tool-result',tr('Tool result','Resultado de herramienta','Resultado de ferramenta'),'data','log'),
 ('sandbox',tr('Execution sandbox','Entorno aislado','Ambiente isolado'),'infrastructure','package'),
 ('mcp-client',tr('MCP client','Cliente MCP','Cliente MCP'),'infrastructure','gateway'),
 ('mcp-server',tr('MCP server','Servidor MCP','Servidor MCP'),'infrastructure','server'),
 ('mcp-tool',tr('MCP tool','Herramienta MCP','Ferramenta MCP'),'service','tool'),
 ('mcp-resource',tr('MCP resource','Recurso MCP','Recurso MCP'),'data','folder'),
 ('mcp-prompt',tr('MCP prompt','Plantilla MCP','Modelo MCP'),'service','prompt'),
 ('eval-dataset',tr('Evaluation dataset','Conjunto de evaluación','Conjunto de avaliação'),'data','database'),
 ('evaluator',tr('Evaluation runner','Ejecutor de evaluación','Executor de avaliação'),'service','check'),
 ('model-judge',tr('Model-based judge','Evaluador basado en modelo','Avaliador baseado em modelo'),'service','neural'),
 ('metric',tr('Evaluation metrics','Métricas de evaluación','Métricas de avaliação'),'note','rank'),
 ('reviewer',tr('Human review','Revisión humana','Revisão humana'),'system','person'),
 ('model-registry',tr('Model / prompt registry','Registro de modelos y prompts','Registro de modelos e prompts'),'infrastructure','package'),
 ('training-job',tr('Training / tuning job','Entrenamiento / ajuste','Treinamento / ajuste'),'service','neural'),
 ('deployment',tr('Model deployment','Despliegue de modelo','Implantação de modelo'),'infrastructure','scale'),
 ('telemetry',tr('AI telemetry','Telemetría de AI','Telemetria de AI'),'infrastructure','radar'),
 ('feedback',tr('User feedback','Opinión del usuario','Feedback do usuário'),'system','prompt'),
 ('quarantine',tr('Quarantine','Cuarentena','Quarentena'),'exception','lock'),
]
BOUNDARIES={
 'application':tr('Application boundary','Límite de aplicación','Limite da aplicação'),
 'external-content':tr('Untrusted content','Contenido no confiable','Conteúdo não confiável'),
 'tenant':tr('Tenant scope','Ámbito del cliente','Escopo do cliente'),
 'mcp-host':tr('MCP host application','Aplicación anfitriona MCP','Aplicação hospedeira MCP'),
 'agent-team':tr('Agent team','Equipo de agentes','Equipe de agentes'),
 'evaluation':tr('Offline evaluation','Evaluación sin conexión','Avaliação offline'),
}
SHAPES={k:(label,380,210) for k,label,_,_ in DEFINITIONS}
SHAPES.update({k:(label,920,500) for k,label in BOUNDARIES.items()})
ROLES={k:(role,glyph) for k,_,role,glyph in DEFINITIONS}
EDGES={
 'inference':(tr('Inference request','Solicitud de inferencia','Solicitação de inferência'),'endArrow=block;endFill=1;','service'),
 'result':(tr('Generated result','Resultado generado','Resultado gerado'),'endArrow=open;dashed=1;dashPattern=6 4;','system'),
 'context':(tr('Context data','Datos de contexto','Dados de contexto'),'endArrow=open;dashed=1;dashPattern=3 3;','data'),
 'retrieval':(tr('Retrieval query','Consulta de recuperación','Consulta de recuperação'),'endArrow=block;endFill=1;','data'),
 'embedding':(tr('Embedding / indexing','Embedding / indexación','Embedding / indexação'),'endArrow=open;strokeWidth=3;','data'),
 'proposal':(tr('Proposed action','Acción propuesta','Ação proposta'),'endArrow=open;dashed=1;dashPattern=8 4;','service'),
 'authorized-call':(tr('Authorized execution','Ejecución autorizada','Execução autorizada'),'endArrow=block;endFill=1;strokeWidth=3;','infrastructure'),
 'observation':(tr('Observation','Observación','Observação'),'endArrow=open;dashed=1;dashPattern=2 4;','note'),
 'control':(tr('Control / decision','Control / decisión','Controle / decisão'),'endArrow=block;dashed=1;dashPattern=7 4;','service'),
 'delegation':(tr('Delegated task','Tarea delegada','Tarefa delegada'),'endArrow=open;strokeWidth=3;','system'),
 'feedback':(tr('Reviewed feedback','Opinión revisada','Feedback revisado'),'endArrow=open;dashed=1;dashPattern=4 4;','note'),
 'rejection':(tr('Rejected / stopped','Rechazado / detenido','Rejeitado / interrompido'),'endArrow=block;dashed=1;dashPattern=8 3;','exception'),
}


class AIGraph(CloudGraph):
    def cell(self, ident, label, style, parent="1", **flags):
        if "umlKind" in flags:
            flags["aiKind"] = flags.pop("umlKind")
        return super().cell(ident, label, style, parent, **flags)

    def edge(self, ident, source, target, kind="inference", label="", points=None, parent="1", extra=""):
        _, marker, role = EDGES[kind]
        color = SIGNATURE[role][3 if self.theme == "dark" else 0]
        cell = self.cell(ident, label, f"html=0;whiteSpace=wrap;labelWidth=180;fontFamily=Arial;fontSize=18;"
                         f"fontColor={self.ink};strokeColor={color};strokeWidth=2;labelBackgroundColor={self.bg};"
                         f"edgeStyle=orthogonalEdgeStyle;rounded=1;arcSize=12;{marker}{extra}",
                         parent, edge="1", aiKind=kind)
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
        if symbol not in {'neural','prompt','layers','vision','wave','code','embedding','search','rank','agent','tool','stop','certificate','lock'}:
            return super().glyph(ident,symbol,x,y,size,color,parent)
        stencil=ET.Element('shape',w='40',h='40',aspect='fixed',strokewidth='inherit')
        ET.SubElement(stencil,'background'); fg=ET.SubElement(stencil,'foreground')
        ET.SubElement(fg,'strokewidth',width='2');ET.SubElement(fg,'linejoin',join='round')
        def path(points,close=False):
            p=ET.SubElement(fg,'path')
            for i,(a,b) in enumerate(points):ET.SubElement(p,'move' if i==0 else 'line',x=str(a),y=str(b))
            if close:ET.SubElement(p,'close')
            ET.SubElement(fg,'stroke')
        def box(tag,a,b,w,h):
            ET.SubElement(fg,tag,x=str(a),y=str(b),w=str(w),h=str(h));ET.SubElement(fg,'stroke')
        if symbol=='neural':
            for a,b in [(6,8),(6,30),(20,18),(34,8),(34,30)]:box('ellipse',a-3,b-3,6,6)
            for a,b,c,d in [(9,8,17,18),(9,30,17,18),(23,18,31,8),(23,18,31,30)]:path([(a,b),(c,d)])
        elif symbol=='prompt':
            path([(3,5),(37,5),(37,28),(17,28),(9,36),(9,28),(3,28)],True)
            path([(10,12),(30,12)]);path([(10,20),(25,20)])
        elif symbol=='layers':
            for b in [4,12,20]:path([(3,b+6),(20,b),(37,b+6),(20,b+12),(3,b+6)])
        elif symbol=='vision':
            box('rect',3,5,34,30);box('ellipse',25,10,6,6);path([(6,30),(15,17),(23,27),(28,22),(34,30)])
        elif symbol=='wave':
            for a,b in [(5,12),(12,5),(20,1),(28,8),(35,14)]:path([(a,b),(a,40-b)])
        elif symbol=='code':
            path([(13,8),(3,20),(13,32)]);path([(27,8),(37,20),(27,32)]);path([(23,4),(17,36)])
        elif symbol=='embedding':
            for a in [4,16,28]:
                for b in [4,16,28]:box('rect',a,b,8,8)
        elif symbol=='search':
            box('ellipse',3,3,24,24);path([(24,24),(37,37)])
        elif symbol=='rank':
            for a,b in [(4,25),(16,16),(28,5)]:box('rect',a,b,8,36-b)
        elif symbol=='agent':
            box('rect',5,10,30,24);path([(20,2),(20,10)]);box('ellipse',11,17,4,4);box('ellipse',25,17,4,4);path([(13,27),(27,27)])
        elif symbol=='tool':
            path([(5,3),(13,11),(21,8),(24,1),(31,8),(29,18),(20,23),(8,37),(2,31),(15,17),(8,14),(5,3)])
        elif symbol=='certificate':
            path([(7,3),(27,3),(34,10),(34,37),(7,37)],True);path([(27,3),(27,10),(34,10)]);path([(12,17),(28,17)]);path([(12,24),(28,24)]);path([(12,31),(22,31)])
        elif symbol=='lock':
            box('rect',6,16,28,21);path([(12,16),(12,6),(28,6),(28,16)]);box('ellipse',18,23,4,4)
        else:
            path([(12,3),(28,3),(37,12),(37,28),(28,37),(12,37),(3,28),(3,12)],True);path([(12,12),(28,28)]);path([(12,28),(28,12)])
        return self.ornament(ident,x,y,size,size,'none',parent,f'shape=stencil({encode(stencil)});strokeColor={color};strokeWidth=2;')
