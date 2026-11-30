"""Native provider-neutral Observability vocabulary in MATIOS Signature."""
import xml.etree.ElementTree as ET
from build_uml import SIGNATURE, encode, tr
from data_shapes import DataGraph

VOCABULARY = '''application;Instrumented application|Aplicación instrumentada|Aplicação instrumentada;system;app
sdk;Instrumentation SDK|SDK de instrumentación|SDK de instrumentação;service;code
context;Trace context|Contexto de traza|Contexto de rastreamento;data;trace
span;Trace span|Span de traza|Span de rastreamento;service;trace
metric;Metric instrument|Instrumento de métrica|Instrumento de métrica;data;chart
histogram;Latency histogram|Histograma de latencia|Histograma de latência;data;chart
log-record;Structured log|Registro estructurado|Log estruturado;data;log
resource;Resource identity|Identidad de recurso|Identidade do recurso;note;tag
collector;Telemetry collector|Recolector de telemetría|Coletor de telemetria;infrastructure;network
receiver;Telemetry receiver|Receptor de telemetría|Receptor de telemetria;infrastructure;gateway
processor;Signal processor|Procesador de señales|Processador de sinais;service;pipeline
exporter;Telemetry exporter|Exportador de telemetría|Exportador de telemetria;infrastructure;gateway
metrics-store;Metrics backend|Almacén de métricas|Armazenamento de métricas;data;database
trace-store;Trace backend|Almacén de trazas|Armazenamento de rastreamentos;data;database
log-store;Log backend|Almacén de registros|Armazenamento de logs;data;database
query;Scoped query|Consulta acotada|Consulta delimitada;service;search
dashboard;Evidence dashboard|Panel de evidencia|Painel de evidências;system;chart
redactor;Data minimization|Minimización de datos|Minimização de dados;service;shield
cardinality;Cardinality policy|Política de cardinalidad|Política de cardinalidade;note;meter
probe;Synthetic probe|Sonda sintética|Sonda sintética;system;pulse
journey;User journey|Recorrido de usuario|Jornada do usuário;service;route
scheduler;Probe scheduler|Planificador de sondas|Agendador de sondas;infrastructure;clock
check;Outcome validation|Validación de resultado|Validação de resultado;service;check
sampling;Sampling policy|Política de muestreo|Política de amostragem;note;policy
trace-router;Trace affinity router|Enrutador por traza|Roteador por rastreamento;infrastructure;network
tail-sampler;Tail sampler|Muestreador diferido|Amostrador tardio;service;trace
buffer;Bounded buffer|Búfer acotado|Buffer limitado;data;queue
queue;Persistent send queue|Cola persistente de envío|Fila persistente de envio;data;disk
retry;Retry policy|Política de reintentos|Política de tentativas;note;clock
loss;Telemetry loss signal|Señal de pérdida de telemetría|Sinal de perda de telemetria;exception;break
identity;Authenticated identity|Identidad autenticada|Identidade autenticada;system;key
authorizer;Tenant authorization|Autorización de cliente|Autorização do cliente;service;shield
tenant-router;Tenant routing|Enrutamiento por cliente|Roteamento por cliente;infrastructure;network
quota;Tenant quota|Cuota por cliente|Cota por cliente;note;meter
sli;Service level indicator|Indicador de nivel de servicio|Indicador de nível de serviço;data;pulse
slo;Service level objective|Objetivo de nivel de servicio|Objetivo de nível de serviço;note;target
budget;Error budget|Presupuesto de error|Orçamento de erro;data;meter
window;Evaluation window|Ventana de evaluación|Janela de avaliação;note;clock
rule;Recording rule|Regla de registro|Regra de gravação;service;code
burn;Budget burn rate|Tasa de consumo del presupuesto|Taxa de consumo do orçamento;service;meter
alert-rule;Alert evaluation|Evaluación de alertas|Avaliação de alertas;service;bell
no-data;Missing data policy|Política de datos ausentes|Política de dados ausentes;exception;break
heartbeat;Telemetry heartbeat|Pulso de telemetría|Pulso de telemetria;data;pulse
alert-router;Notification router|Enrutador de notificaciones|Roteador de notificações;infrastructure;bell
group;Alert grouping|Agrupación de alertas|Agrupamento de alertas;service;network
silence;Expiring silence|Silencio con vencimiento|Silêncio com expiração;note;clock
inhibition;Dependency inhibition|Inhibición por dependencia|Inibição por dependência;service;shield
oncall;On-call responder|Responsable de guardia|Responsável de plantão;system;person
incident;Incident record|Registro de incidente|Registro de incidente;data;log
runbook;Response runbook|Guía de respuesta|Guia de resposta;note;log
approval;Action authorization|Autorización de acción|Autorização de ação;service;check
mitigation;Bounded mitigation|Mitigación acotada|Mitigação limitada;service;recovery
timeline;Incident timeline|Cronología del incidente|Cronologia do incidente;data;log
postmortem;Learning review|Revisión de aprendizaje|Revisão de aprendizado;note;search
recovery-target;Recovery objective|Objetivo de recuperación|Objetivo de recuperação;note;target
restore;Isolated restore|Restauración aislada|Restauração isolada;service;recovery
backup;Recovery copy|Copia de recuperación|Cópia de recuperação;data;bucket
fence;Traffic isolation|Aislamiento de tráfico|Isolamento de tráfego;service;wall
retention;Retention policy|Política de retención|Política de retenção;note;clock
hold;Retention hold|Bloqueo de eliminación|Bloqueio de exclusão;service;lock
deletion;Verified expiry|Vencimiento verificado|Expiração verificada;service;check
audit;Access audit|Auditoría de acceso|Auditoria de acesso;data;log'''
BOUNDARY_TEXT = '''instrumentation-scope;Application boundary|Límite de aplicación|Limite da aplicação
pipeline-scope;Collector pipeline|Pipeline de recolección|Pipeline de coleta
tenant-scope;Authorized tenant boundary|Límite de cliente autorizado|Limite de cliente autorizado
objective-scope;One SLO population|Una población del SLO|Uma população do SLO
response-scope;Authorized response|Respuesta autorizada|Resposta autorizada
recovery-scope;Isolated recovery exercise|Ejercicio de recuperación aislado|Exercício de recuperação isolado'''
EDGE_TEXT = '''telemetry;Emit telemetry|Emitir telemetría|Emitir telemetria;endArrow=block;data
context;Propagate context|Propagar contexto|Propagar contexto;endArrow=open,dashed=1;service
request;Request / probe|Solicitud / sondeo|Solicitação / sondagem;endArrow=block;system
response;Response / result|Respuesta / resultado|Resposta / resultado;endArrow=open,dashed=1;system
process;Process signal|Procesar señal|Processar sinal;endArrow=block;service
export;Export signal|Exportar señal|Exportar sinal;endArrow=block,strokeWidth=3;infrastructure
query;Query request|Solicitud de consulta|Solicitação de consulta;endArrow=open,dashed=1;infrastructure
write;Persist evidence|Persistir evidencia|Persistir evidência;endArrow=block,strokeWidth=3;data
control;Policy / control|Política / control|Política / controle;endArrow=block,dashed=1,dashPattern=7 4;service
alert;Alert / notification|Alerta / notificación|Alerta / notificação;endArrow=block,strokeWidth=3;exception
reject;Drop / reject|Descartar / rechazar|Descartar / rejeitar;endArrow=open,dashed=1,dashPattern=5 4;exception
correlate;Evidence reference|Referencia de evidencia|Referência de evidência;endArrow=open,dashed=1,dashPattern=2 4;note
recover;Authorized recovery|Recuperación autorizada|Recuperação autorizada;endArrow=block,strokeWidth=3,dashed=1;service'''
DEFINITIONS=[]
for row in VOCABULARY.splitlines():
    kind,label,role,glyph=row.split(';');DEFINITIONS.append((kind,tr(*label.split('|')),role,glyph))
BOUNDARIES={kind:tr(*label.split('|')) for kind,label in (row.split(';') for row in BOUNDARY_TEXT.splitlines())}
SHAPES={kind:(label,380,210) for kind,label,_,_ in DEFINITIONS}
SHAPES.update({kind:(label,920,500) for kind,label in BOUNDARIES.items()})
ROLES={kind:(role,glyph) for kind,_,role,glyph in DEFINITIONS}
EDGES={}
for row in EDGE_TEXT.splitlines():
    kind,label,style,role=row.split(';');EDGES[kind]=(tr(*label.split('|')),style.replace(',',';')+';',role)

class ObservabilityGraph(DataGraph):
    def cell(self, ident, label, style, parent='1', **flags):
        if 'umlKind' in flags:
            flags['observabilityKind'] = flags.pop('umlKind')
        return super().cell(ident,label,style,parent,**flags)

    def edge(self, ident, source, target, kind="telemetry", label="", points=None, parent="1", extra=""):
        _, marker, role = EDGES[kind]
        color = SIGNATURE[role][3 if self.theme == "dark" else 0]
        cell = self.cell(ident, label, f"html=0;whiteSpace=wrap;labelWidth=180;fontFamily=Arial;fontSize=18;"
                         f"fontColor={self.ink};strokeColor={color};strokeWidth=2;labelBackgroundColor={self.bg};"
                         f"edgeStyle=orthogonalEdgeStyle;rounded=1;arcSize=12;{marker}{extra}",
                         parent, edge="1", observabilityKind=kind)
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
        paths={
            'tag':[[(3,4),(23,4),(37,18),(18,37),(3,22),(3,4)],[(10,11),(14,11),(14,15),(10,15),(10,11)]],
            'chart':[[(4,4),(4,36),(37,36)],[(10,30),(10,21),(15,21),(15,30)],[(21,30),(21,12),(26,12),(26,30)],[(32,30),(32,5),(37,5),(37,30)]],
            'trace':[[(3,8),(23,8)],[(10,19),(34,19)],[(18,30),(37,30)],[(10,8),(10,19)],[(18,19),(18,30)]],
            'pulse':[[(2,22),(10,22),(15,8),(23,33),(28,18),(32,22),(38,22)]],
            'bell':[[(7,30),(11,25),(11,14),(15,7),(25,7),(29,14),(29,25),(33,30),(7,30)],[(16,35),(24,35)],[(20,3),(20,7)]],
            'target':[[(3,20),(37,20)],[(20,3),(20,37)],[(8,8),(32,8),(32,32),(8,32),(8,8)]],
            'route':[[(3,20),(15,20),(22,8),(37,8)],[(15,20),(22,32),(37,32)]],
        }
        if symbol not in paths:return super().glyph(ident,symbol,x,y,size,color,parent)
        stencil=ET.Element('shape',w='40',h='40',aspect='fixed',strokewidth='inherit')
        ET.SubElement(stencil,'background');fg=ET.SubElement(stencil,'foreground');ET.SubElement(fg,'strokewidth',width='2')
        for points in paths[symbol]:
            path=ET.SubElement(fg,'path')
            for i,(a,b) in enumerate(points):ET.SubElement(path,'move' if i==0 else 'line',x=str(a),y=str(b))
            ET.SubElement(fg,'stroke')
        return self.ornament(ident,x,y,size,size,'none',parent,f'shape=stencil({encode(stencil)});strokeColor={color};strokeWidth=2;')
