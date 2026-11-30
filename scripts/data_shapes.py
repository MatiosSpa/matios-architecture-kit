"""Native Data modeling and architecture vocabulary in MATIOS Signature."""
import xml.etree.ElementTree as ET
from build_uml import SIGNATURE, encode, tr
from ai_shapes import AIGraph

DEFINITIONS = [
 ('entity',tr('Entity','Entidad','Entidade'),'data','table'),
 ('table',tr('Relational table','Tabla relacional','Tabela relacional'),'data','table'),
 ('fact',tr('Fact table','Tabla de hechos','Tabela de fatos'),'data','table'),
 ('dimension',tr('Dimension','Dimensión','Dimensão'),'data','table'),
 ('document-store',tr('Document store','Almacén documental','Armazenamento documental'),'data','code'),
 ('embedded-document',tr('Embedded document','Documento embebido','Documento embutido'),'data','code'),
 ('schema-registry',tr('Schema registry','Registro de esquemas','Registro de esquemas'),'infrastructure','package'),
 ('compatibility-check',tr('Compatibility check','Control de compatibilidad','Controle de compatibilidade'),'service','check'),
 ('relational-store',tr('Relational database','Base de datos relacional','Banco relacional'),'data','database'),
 ('source-file',tr('Source file','Archivo fuente','Arquivo de origem'),'data','log'),
 ('api-source',tr('Source API','API de origen','API de origem'),'system','gateway'),
 ('extractor',tr('Extraction','Extracción','Extração'),'service','pipeline'),
 ('transformer',tr('Transformation','Transformación','Transformação'),'service','pipeline'),
 ('loader',tr('Load / merge','Carga / combinación','Carga / mesclagem'),'service','pipeline'),
 ('orchestrator',tr('Orchestrator','Orquestador','Orquestrador'),'infrastructure','network'),
 ('staging',tr('Staging area','Área temporal','Área temporária'),'data','folder'),
 ('cdc-reader',tr('Change capture','Captura de cambios','Captura de alterações'),'service','wave'),
 ('transaction-log',tr('Transaction log','Registro de transacciones','Log de transações'),'data','log'),
 ('event-topic',tr('Event topic','Tópico de eventos','Tópico de eventos'),'infrastructure','queue'),
 ('stream-processor',tr('Stream processor','Procesador de eventos','Processador de eventos'),'service','wave'),
 ('event-window',tr('Event-time window','Ventana de eventos','Janela de eventos'),'service','clock'),
 ('watermark',tr('Watermark','Marca de agua',"Marca d'água"),'note','clock'),
 ('checkpoint',tr('Checkpoint','Punto de control','Ponto de controle'),'infrastructure','check'),
 ('idempotent-writer',tr('Idempotent writer','Escritor idempotente','Gravador idempotente'),'service','check'),
 ('late-events',tr('Late-event path','Ruta de eventos tardíos','Rota de eventos atrasados'),'exception','clock'),
 ('object-store',tr('Object storage','Almacén de objetos','Armazenamento de objetos'),'data','bucket'),
 ('table-format',tr('Table metadata layer','Capa de metadatos de tabla','Camada de metadados de tabela'),'data','layers'),
 ('snapshot',tr('Table snapshot','Instantánea de tabla','Snapshot de tabela'),'data','layers'),
 ('catalog',tr('Data catalog','Catálogo de datos','Catálogo de dados'),'infrastructure','log'),
 ('query-engine',tr('Query engine','Motor de consultas','Mecanismo de consultas'),'service','search'),
 ('warehouse',tr('Data warehouse','Almacén analítico','Armazém analítico'),'data','database'),
 ('data-mart',tr('Data mart','Almacén departamental','Armazém departamental'),'data','database'),
 ('semantic-model',tr('Semantic model','Modelo semántico','Modelo semântico'),'service','network'),
 ('dashboard',tr('Analytics consumer','Consumidor analítico','Consumidor analítico'),'system','rank'),
 ('key-value-store',tr('Key-value store','Almacén clave-valor','Armazenamento chave-valor'),'data','key'),
 ('search-index',tr('Search index','Índice de búsqueda','Índice de busca'),'data','search'),
 ('graph-store',tr('Graph database','Base de datos de grafos','Banco de grafos'),'data','network'),
 ('data-product',tr('Data product','Producto de datos','Produto de dados'),'service','package'),
 ('data-contract',tr('Data contract','Contrato de datos','Contrato de dados'),'data','certificate'),
 ('owner',tr('Data owner','Responsable de datos','Responsável pelos dados'),'system','person'),
 ('access-policy',tr('Access policy','Política de acceso','Política de acesso'),'data','shield'),
 ('quality-check',tr('Quality gate','Control de calidad','Controle de qualidade'),'service','check'),
 ('quality-rule',tr('Quality rule','Regla de calidad','Regra de qualidade'),'note','policy'),
 ('quarantine',tr('Quarantine','Cuarentena','Quarentena'),'exception','lock'),
 ('lineage-job',tr('Lineage job','Trabajo de linaje','Trabalho de linhagem'),'service','pipeline'),
 ('lineage-run',tr('Job run','Ejecución de trabajo','Execução do trabalho'),'infrastructure','clock'),
 ('lineage-dataset',tr('Lineage dataset','Conjunto de linaje','Conjunto de linhagem'),'data','table'),
 ('classification',tr('Data classification','Clasificación de datos','Classificação de dados'),'data','certificate'),
 ('masking',tr('Masking / tokenization','Enmascaramiento / tokens','Mascaramento / tokens'),'service','shield'),
 ('retention',tr('Retention policy','Política de retención','Política de retenção'),'note','clock'),
 ('delete-request',tr('Deletion request','Solicitud de eliminación','Solicitação de exclusão'),'system','log'),
 ('hold',tr('Retention hold','Bloqueo de eliminación','Bloqueio de exclusão'),'exception','lock'),
 ('delete-worker',tr('Deletion worker','Ejecutor de eliminación','Executor de exclusão'),'service','pipeline'),
 ('audit',tr('Audit evidence','Evidencia de auditoría','Evidência de auditoria'),'infrastructure','radar'),
 ('replay',tr('Controlled replay','Reproceso controlado','Reprocessamento controlado'),'service','recovery'),
 ('backup',tr('Recovery copy','Copia de recuperación','Cópia de recuperação'),'data','layers'),
]
TABLES={"entity","table","fact","dimension"}
BOUNDARIES={
 'domain':tr('Data domain','Dominio de datos','Domínio de dados'),
 'pipeline':tr('Pipeline scope','Ámbito del flujo','Escopo do fluxo'),
 'raw-zone':tr('Raw zone','Zona de datos crudos','Zona de dados brutos'),
 'curated-zone':tr('Curated zone','Zona de datos depurados','Zona de dados tratados'),
 'serving-zone':tr('Serving zone','Zona de consumo','Zona de consumo'),
 'product-scope':tr('Product boundary','Límite del producto','Limite do produto'),
 'document-scope':tr('Document aggregate','Agregado documental','Agregado documental'),
}
SHAPES={k:(label,380,350 if k in TABLES else 210) for k,label,_,_ in DEFINITIONS}
SHAPES.update({k:(label,920,500) for k,label in BOUNDARIES.items()})
ROLES={k:(role,glyph) for k,_,role,glyph in DEFINITIONS}
EDGES={
 'batch':(tr('Batch transfer','Transferencia por lote','Transferência em lote'),'endArrow=block;endFill=1;','data'),
 'stream':(tr('Event stream','Flujo de eventos','Fluxo de eventos'),'endArrow=block;endFill=1;strokeWidth=3;','infrastructure'),
 'change':(tr('Captured change','Cambio capturado','Alteração capturada'),'endArrow=open;dashPattern=8 3;dashed=1;','data'),
 'transform':(tr('Derived data','Datos derivados','Dados derivados'),'endArrow=block;endFill=1;','service'),
 'query':(tr('Read / query','Lectura / consulta','Leitura / consulta'),'endArrow=open;','system'),
 'metadata':(tr('Metadata / lineage','Metadatos / linaje','Metadados / linhagem'),'endArrow=open;dashed=1;dashPattern=3 3;','note'),
 'control':(tr('Control / policy','Control / política','Controle / política'),'endArrow=block;dashed=1;dashPattern=7 4;','service'),
 'approved':(tr('Accepted data','Datos aceptados','Dados aceitos'),'endArrow=block;endFill=1;strokeWidth=3;','data'),
 'rejected':(tr('Rejected / held','Rechazado / retenido','Rejeitado / retido'),'endArrow=block;dashed=1;dashPattern=8 3;','exception'),
 'reference':(tr('Logical reference','Referencia lógica','Referência lógica'),'endArrow=open;dashed=1;dashPattern=5 4;','data'),
 'one-many':(tr('One to one-or-many','Uno a uno-o-muchos','Um a um-ou-muitos'),'startArrow=ERmandOne;endArrow=ERoneToMany;startFill=0;endFill=0;startSize=14;endSize=14;','data'),
 'one-zero-many':(tr('One to zero-or-many','Uno a cero-o-muchos','Um a zero-ou-muitos'),'startArrow=ERmandOne;endArrow=ERzeroToMany;startFill=0;endFill=0;startSize=14;endSize=14;','data'),
 'one-zero-one':(tr('One to zero-or-one','Uno a cero-o-uno','Um a zero-ou-um'),'startArrow=ERmandOne;endArrow=ERzeroToOne;startFill=0;endFill=0;startSize=14;endSize=14;','data'),
 'replay':(tr('Controlled replay','Reproceso controlado','Reprocessamento controlado'),'endArrow=open;strokeWidth=3;dashed=1;dashPattern=6 4;','infrastructure'),
}

class DataGraph(AIGraph):
    def cell(self, ident, label, style, parent="1", **flags):
        if "umlKind" in flags:
            flags["dataKind"] = flags.pop("umlKind")
        return super().cell(ident, label, style, parent, **flags)

    def edge(self, ident, source, target, kind="batch", label="", points=None, parent="1", extra=""):
        _, marker, role = EDGES[kind]
        color = SIGNATURE[role][3 if self.theme == "dark" else 0]
        cell = self.cell(ident, label, f"html=0;whiteSpace=wrap;labelWidth=180;fontFamily=Arial;fontSize=18;"
                         f"fontColor={self.ink};strokeColor={color};strokeWidth=2;labelBackgroundColor={self.bg};"
                         f"edgeStyle=orthogonalEdgeStyle;rounded=1;arcSize=12;{marker}{extra}",
                         parent, edge="1", dataKind=kind)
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

    def node(self, kind, ident, label, x, y, w=None, h=None, parent="1", detail="", fields=None):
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
            if detail and kind not in TABLES: self.text(ident+"-detail",detail,20,145,w-40,h-156,18,ident,f"fontColor={self.muted};")
            self.ornament(ident+"-foot",w-64,h-7,42,3,color,ident)
        if kind in TABLES:
            self.ornament(ident+'-separator',20,142,w-40,1,self.line,ident)
            fields=fields or [tr('PK  id : uuid'),tr('name : text','nombre : texto','nome : texto'),tr('version : integer','version : entero','versao : inteiro'),tr('NOT NULL / UNIQUE')]
            if len(fields)>5:raise ValueError('Table cards support up to five visible fields')
            for index,field in enumerate(fields):
                self.text(ident+f'-field-{index}',field,20,154+index*34,w-40,32,18,ident)
        return ident



    def glyph(self, ident, symbol, x, y, size, color, parent):
        if symbol not in {'table','pipeline'}:
            return super().glyph(ident,symbol,x,y,size,color,parent)
        stencil=ET.Element('shape',w='40',h='40',aspect='fixed',strokewidth='inherit')
        ET.SubElement(stencil,'background');fg=ET.SubElement(stencil,'foreground')
        ET.SubElement(fg,'strokewidth',width='2')
        if symbol=='table':
            ET.SubElement(fg,'rect',x='3',y='5',w='34',h='30');ET.SubElement(fg,'stroke')
            points=[[(3,14),(37,14)],[(3,24),(37,24)],[(15,14),(15,35)]]
        else:
            for x0 in (2,27):ET.SubElement(fg,'rect',x=str(x0),y='13',w='11',h='14');ET.SubElement(fg,'stroke')
            points=[[(13,20),(27,20)],[(21,15),(27,20),(21,25)]]
        for coords in points:
            path=ET.SubElement(fg,'path')
            for j,(a,b) in enumerate(coords):ET.SubElement(path,'move' if j==0 else 'line',x=str(a),y=str(b))
            ET.SubElement(fg,'stroke')
        return self.ornament(ident,x,y,size,size,'none',parent,f'shape=stencil({encode(stencil)});strokeColor={color};strokeWidth=2;')
