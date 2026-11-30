"""Native provider-neutral Integration vocabulary in MATIOS Signature."""
import xml.etree.ElementTree as ET
from build_uml import SIGNATURE, encode, tr
from data_shapes import DataGraph

VOCABULARY = '''client;Requesting application|Aplicación solicitante|Aplicação solicitante;system;app
gateway;API gateway|Puerta de enlace API|Gateway de API;infrastructure;gateway
authorizer;Request authorization|Autorización de solicitud|Autorização da solicitação;service;shield
request-adapter;Request adapter|Adaptador de solicitud|Adaptador de solicitação;service;pipeline
service;Domain service|Servicio de dominio|Serviço de domínio;service;server
response-adapter;Response adapter|Adaptador de respuesta|Adaptador de resposta;service;pipeline
correlator;Request correlation|Correlación de solicitud|Correlação de solicitação;data;key
contract;Versioned contract|Contrato versionado|Contrato versionado;data;log
webhook-sender;Webhook sender|Emisor de webhook|Emissor de webhook;system;envelope
signature-check;Signature verification|Verificación de firma|Verificação de assinatura;service;shield
replay-guard;Replay guard|Control de repetición|Controle de repetição;service;clock
inbox;Durable inbox|Bandeja de entrada durable|Caixa de entrada durável;data;database
receipt;Delivery receipt|Acuse de recepción|Comprovante de recebimento;data;check
worker;Processing worker|Ejecutor de procesamiento|Executor de processamento;service;server
legacy-system;Legacy application|Aplicación heredada|Aplicação legada;system;app
channel-adapter;Channel adapter|Adaptador de canal|Adaptador de canal;service;gateway
canonical-model;Canonical representation|Representación canónica|Representação canônica;data;log
domain-facade;Domain facade|Fachada de dominio|Fachada de domínio;service;shield
integration-bus;Integration bus|Bus de integración|Barramento de integração;infrastructure;network
message-bridge;Messaging bridge|Puente de mensajería|Ponte de mensagens;service;pipeline
file-source;Partner file source|Origen de archivos externo|Origem externa de arquivos;system;folder
landing-store;File landing zone|Zona de recepción de archivos|Área de recebimento de arquivos;data;bucket
checksum;Integrity check|Control de integridad|Controle de integridade;service;check
parser;Bounded parser|Analizador acotado|Analisador limitado;service;code
validator;Contract validator|Validador de contrato|Validador de contrato;service;check
quarantine;Invalid message channel|Canal de mensajes inválidos|Canal de mensagens inválidas;exception;lock
router;Content-based router|Enrutador por contenido|Roteador por conteúdo;service;route
endpoint;Destination endpoint|Destino de integración|Destino de integração;system;gateway
splitter;Message splitter|Divisor de mensajes|Divisor de mensagens;service;split
aggregator;Correlated aggregator|Agregador correlacionado|Agregador correlacionado;service;merge
completion-policy;Completion policy|Política de completitud|Política de completude;note;policy
timeout;Deadline / timeout|Plazo y tiempo límite|Prazo e tempo limite;note;clock
recipient-list;Recipient list|Lista de destinatarios|Lista de destinatários;service;split
enricher;Content enricher|Enriquecedor de contenido|Enriquecedor de conteúdo;service;pipeline
lookup-store;Reference data|Datos de referencia|Dados de referência;data;database
content-filter;Content minimization|Minimización de contenido|Minimização de conteúdo;service;shield
message-filter;Message eligibility filter|Filtro de elegibilidad|Filtro de elegibilidade;service;route
publisher;Message publisher|Publicador de mensajes|Publicador de mensagens;system;envelope
topic;Publish-subscribe topic|Tema de publicación|Tópico de publicação;infrastructure;network
subscription;Durable subscription|Suscripción durable|Assinatura durável;data;queue
queue;Work queue|Cola de trabajo|Fila de trabalho;infrastructure;queue
consumer;Message consumer|Consumidor de mensajes|Consumidor de mensagens;service;server
business-store;Business state|Estado de negocio|Estado de negócio;data;database
outbox;Transactional outbox|Bandeja de salida transaccional|Caixa de saída transacional;data;database
relay;Outbox relay|Publicador de bandeja de salida|Publicador da caixa de saída;service;pipeline
checkpoint;Durable checkpoint|Punto de control durable|Ponto de controle durável;data;log
unit-of-work;Local transaction|Transacción local|Transação local;service;database
idempotent-receiver;Idempotent receiver|Receptor idempotente|Receptor idempotente;service;shield
result-store;Recorded result|Resultado registrado|Resultado registrado;data;log
failure-classifier;Failure classification|Clasificación de fallos|Classificação de falhas;service;route
retry-scheduler;Bounded retry scheduler|Planificador de reintentos|Agendador de tentativas;service;clock
dead-letter;Dead-letter channel|Canal de mensajes fallidos|Canal de mensagens com falha;exception;queue
operator;Integration operator|Operador de integración|Operador de integração;system;person
replay-gate;Controlled replay|Reenvío controlado|Reenvio controlado;service;recovery
bulkhead;Concurrency bulkhead|Aislamiento de concurrencia|Isolamento de concorrência;infrastructure;wall
circuit-breaker;Circuit breaker|Interruptor de circuito|Disjuntor de circuito;service;break
remote-service;Remote dependency|Dependencia remota|Dependência remota;system;server
fallback;Explicit degraded result|Resultado degradado explícito|Resultado degradado explícito;exception;log
probe;Half-open probe|Prueba de circuito semiabierto|Teste de circuito semiaberto;service;check
breaker-state;Circuit state|Estado del circuito|Estado do circuito;data;meter
orchestrator;Saga coordinator|Coordinador de saga|Coordenador de saga;service;network
saga-state;Durable saga state|Estado durable de saga|Estado durável da saga;data;database
compensator;Business compensation|Compensación de negocio|Compensação de negócio;service;recovery
manual-case;Manual resolution|Resolución manual|Resolução manual;exception;person
payload-store;Payload store|Almacén de contenido|Armazenamento de conteúdo;data;bucket
claim-check;Claim-check reference|Referencia de contenido|Referência de conteúdo;data;key
access-policy;Payload access policy|Política de acceso al contenido|Política de acesso ao conteúdo;service;shield
retention-policy;Payload retention|Retención del contenido|Retenção do conteúdo;note;clock'''

DEFINITIONS = []
for line in VOCABULARY.splitlines():
    kind, labels, role, glyph = line.split(';')
    DEFINITIONS.append((kind, tr(*labels.split('|')), role, glyph))
BOUNDARIES = {
    'trust-scope': tr('Ingress trust boundary','Límite de confianza de entrada','Limite de confiança de entrada'),
    'integration-scope': tr('Integration workspace','Espacio de integración','Espaço de integração'),
    'processing-scope': tr('Correlated processing scope','Ámbito de procesamiento correlacionado','Escopo de processamento correlacionado'),
    'subscription-scope': tr('Independent subscription scope','Ámbito de suscripciones independientes','Escopo de assinaturas independentes'),
    'transaction-scope': tr('One local database transaction','Una transacción local de base de datos','Uma transação local de banco de dados'),
    'saga-scope': tr('Independent saga participants','Participantes independientes de saga','Participantes independentes da saga'),
}
SHAPES = {kind:(label,380,210) for kind,label,_,_ in DEFINITIONS}
SHAPES.update({kind:(label,920,500) for kind,label in BOUNDARIES.items()})
ROLES = {kind:(role,glyph) for kind,_,role,glyph in DEFINITIONS}
EDGES = {
    'request': (tr('Request / command','Solicitud / comando','Solicitação / comando'),'endArrow=block;endFill=1;','system'),
    'response': (tr('Response / result','Respuesta / resultado','Resposta / resultado'),'endArrow=open;dashed=1;dashPattern=5 4;','system'),
    'publish': (tr('Publish message','Publicar mensaje','Publicar mensagem'),'endArrow=block;endFill=1;strokeWidth=3;','data'),
    'deliver': (tr('Deliver message','Entregar mensaje','Entregar mensagem'),'endArrow=block;endFill=1;','infrastructure'),
    'event': (tr('Event / observation','Evento / observación','Evento / observação'),'endArrow=open;dashed=1;dashPattern=3 3;','note'),
    'transform': (tr('Transform content','Transformar contenido','Transformar conteúdo'),'endArrow=block;endFill=1;','service'),
    'read': (tr('Read request','Solicitud de lectura','Solicitação de leitura'),'endArrow=open;dashed=1;dashPattern=5 4;','infrastructure'),
    'write': (tr('Persist state','Persistir estado','Persistir estado'),'endArrow=block;endFill=1;strokeWidth=3;','data'),
    'ack': (tr('Consumer acknowledgement','Acuse del consumidor','Confirmação do consumidor'),'endArrow=open;strokeWidth=3;','data'),
    'confirm': (tr('Publisher confirmation','Confirmación al publicador','Confirmação ao publicador'),'endArrow=open;dashed=1;dashPattern=3 3;','data'),
    'control': (tr('Policy / coordination','Política / coordinación','Política / coordenação'),'endArrow=block;dashed=1;dashPattern=7 4;','service'),
    'reject': (tr('Reject / failure','Rechazo / fallo','Rejeição / falha'),'endArrow=block;dashed=1;dashPattern=8 3;','exception'),
    'retry': (tr('Retry / replay','Reintento / reenvío','Nova tentativa / reenvio'),'endArrow=open;strokeWidth=3;dashed=1;dashPattern=7 4;','exception'),
    'compensate': (tr('Compensating command','Comando compensatorio','Comando compensatório'),'endArrow=block;strokeWidth=3;dashed=1;dashPattern=8 4;','exception'),
    'reference': (tr('Content reference','Referencia de contenido','Referência de conteúdo'),'endArrow=open;dashed=1;dashPattern=2 4;','note'),
}

class IntegrationGraph(DataGraph):
    def cell(self, ident, label, style, parent='1', **flags):
        if 'umlKind' in flags:
            flags['integrationKind'] = flags.pop('umlKind')
        return super().cell(ident,label,style,parent,**flags)

    def edge(self, ident, source, target, kind="publish", label="", points=None, parent="1", extra=""):
        _, marker, role = EDGES[kind]
        color = SIGNATURE[role][3 if self.theme == "dark" else 0]
        cell = self.cell(ident, label, f"html=0;whiteSpace=wrap;labelWidth=180;fontFamily=Arial;fontSize=18;"
                         f"fontColor={self.ink};strokeColor={color};strokeWidth=2;labelBackgroundColor={self.bg};"
                         f"edgeStyle=orthogonalEdgeStyle;rounded=1;arcSize=12;{marker}{extra}",
                         parent, edge="1", integrationKind=kind)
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
        if symbol not in {'envelope','split','merge','route'}:
            return super().glyph(ident,symbol,x,y,size,color,parent)
        stencil=ET.Element('shape',w='40',h='40',aspect='fixed',strokewidth='inherit')
        ET.SubElement(stencil,'background');fg=ET.SubElement(stencil,'foreground')
        ET.SubElement(fg,'strokewidth',width='2')
        paths={
            'envelope': [[(3,8),(37,8),(37,32),(3,32),(3,8)],[(3,8),(20,22),(37,8)]],
            'split': [[(3,20),(17,20),(17,7),(36,7)],[(17,20),(36,20)],[(17,20),(17,33),(36,33)]],
            'merge': [[(3,7),(23,7),(23,20),(37,20)],[(3,20),(23,20)],[(3,33),(23,33),(23,20)]],
            'route': [[(2,20),(12,20),(20,10),(28,20),(20,30),(12,20)],[(28,20),(37,20)],[(20,10),(20,2)],[(20,30),(20,38)]],
        }[symbol]
        for points in paths:
            path=ET.SubElement(fg,'path')
            for i,(a,b) in enumerate(points):ET.SubElement(path,'move' if i==0 else 'line',x=str(a),y=str(b))
            ET.SubElement(fg,'stroke')
        return self.ornament(ident,x,y,size,size,'none',parent,f'shape=stencil({encode(stencil)});strokeColor={color};strokeWidth=2;')
