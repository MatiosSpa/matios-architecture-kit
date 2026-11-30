"""Sixteen fictional Data scenarios with native modeling and explicit flow contracts."""
from functools import partial
from build_uml import tr


def t(value):
    parts=value.split('|')
    return tr(*(parts if len(parts)==3 else parts*3))


def n(ident,kind,name,detail=''):
    return ident,kind,t(name),t(detail)


def e(source,target,kind='batch',label=''):
    return source,target,kind,t(label)


SCENARIOS={
 'relational-orders':{
  'title':'Relational order model|Modelo relacional de pedidos|Modelo relacional de pedidos','view':'modeling','rows':[],
  'note':'Keys and cardinalities are explicit. Receipt.order_id is unique; at least one order line requires a separate business rule, not just a foreign key.|Claves y cardinalidades explícitas. Receipt.order_id es único; exigir una línea por pedido requiere una regla adicional, no solo una clave foránea.|Chaves e cardinalidades explícitas. Receipt.order_id é único; exigir uma linha por pedido requer regra adicional, não apenas chave estrangeira.'},
 'dimensional-sales':{
  'title':'Sales star schema|Esquema estrella de ventas|Esquema estrela de vendas','view':'modeling','rows':[],
  'note':'Fact grain: one posted sale line. Dimension keys identify the historical version at sale time; measures must be aggregated at their declared grain.|Grano del hecho: una línea de venta registrada. Las claves identifican la versión histórica de la dimensión; agrega medidas según su grano declarado.|Grão do fato: uma linha de venda registrada. Chaves identificam a versão histórica da dimensão; agregue medidas conforme o grão declarado.'},
 'document-aggregate':{
  'title':'Bounded document aggregate|Agregado documental delimitado|Agregado documental delimitado','view':'modeling',
  'rows':[
   [n('profile','document-store','Customer profile document|Documento de perfil de cliente|Documento de perfil de cliente','One aggregate per customer|Un agregado por cliente|Um agregado por cliente'),n('orders','relational-store','Order records|Registros de pedidos|Registros de pedidos','Referenced by customer_id|Referencia por customer_id|Referência por customer_id')],
   [n('address','embedded-document','Current shipping address|Dirección de envío actual|Endereço de entrega atual','Bounded object, not history|Objeto limitado, sin historial|Objeto limitado, sem histórico'),n('preferences','embedded-document','Notification preferences|Preferencias de notificación|Preferências de notificação','Small bounded collection|Colección pequeña y limitada|Coleção pequena e limitada')],
   [n('contract','data-contract','Aggregate contract|Contrato del agregado|Contrato do agregado','Size + schema + ownership|Tamaño + esquema + propiedad|Tamanho + esquema + propriedade'),n('owner','owner','Customer domain team|Equipo del dominio de clientes|Equipe do domínio de clientes','Explicit update authority|Autoridad de cambio explícita|Autoridade de alteração explícita')]],
  'scopes':[(1,'document-scope','embedded','Embedded profile fields|Campos embebidos del perfil|Campos embutidos do perfil')],
  'edges':[e('profile','orders','reference'),e('profile','address','reference'),e('profile','preferences','reference'),e('contract','profile','control'),e('owner','contract','control')],
  'note':'Embed bounded data that shares an update boundary. Reference growing histories separately; a document reference does not enforce a relational foreign key.|Embebe datos limitados que comparten actualización. Referencia los historiales crecientes por separado; una referencia documental no aplica una clave foránea.|Inclua dados limitados que compartilham atualização. Referencie históricos crescentes separadamente; referência documental não aplica chave estrangeira.'},
 'schema-evolution':{
  'title':'Compatible schema evolution|Evolución compatible de esquemas|Evolução compatível de esquemas','view':'modeling',
  'rows':[
   [n('producer','api-source','Order event producer|Productor de eventos de pedidos|Produtor de eventos de pedidos','Candidate schema v2|Esquema candidato v2|Esquema candidato v2'),n('registry','schema-registry','Versioned schema history|Historial de esquemas|Histórico de esquemas','Compatibility policy declared|Política de compatibilidad explícita|Política de compatibilidade explícita')],
   [n('check','compatibility-check','Check reader compatibility|Verificar lectores compatibles|Verificar leitores compatíveis','Defaults + required fields|Valores iniciales + campos requeridos|Valores iniciais + campos obrigatórios'),n('reject','quarantine','Reject breaking change|Rechazar cambio incompatible|Rejeitar alteração incompatível','No silent type replacement|Sin reemplazar tipos en silencio|Sem substituir tipos em silêncio')],
   [n('publish','event-topic','Approved v2 events|Eventos v2 aprobados|Eventos v2 aprovados','Publish only after checks|Publicar después de controles|Publicar após controles'),n('consumer','stream-processor','Supported consumers|Consumidores compatibles|Consumidores compatíveis','Test old and new readers|Probar lectores previos y nuevos|Testar leitores antigos e novos')]],
  'edges':[e('producer','registry','metadata'),e('registry','check','control'),e('check','reject','rejected'),e('check','publish','approved'),e('publish','consumer','stream')],
  'note':'Compatibility depends on the serialization format and reader/writer direction. Test actual consumers; a version number alone does not guarantee compatibility.|La compatibilidad depende del formato y de la dirección lector/escritor. Prueba consumidores reales; un número de versión no garantiza compatibilidad.|Compatibilidade depende do formato e da direção leitor/escritor. Teste consumidores reais; um número de versão não garante compatibilidade.'},
 'batch-etl':{
  'title':'Validated batch ETL|ETL por lotes validado|ETL em lote validado','view':'movement',
  'rows':[
   [n('file','source-file','Daily sales file|Archivo diario de ventas|Arquivo diário de vendas','Immutable batch identifier|Identificador de lote inmutable|Identificador de lote imutável'),n('extract','extractor','Read approved batch|Leer lote aprobado|Ler lote aprovado','Checksum + source metadata|Checksum + metadatos de origen|Checksum + metadados de origem')],
   [n('stage','staging','Isolated working data|Datos de trabajo aislados|Dados de trabalho isolados','Retain source batch ID|Conservar ID del lote de origen|Preservar ID do lote de origem'),n('transform','transformer','Normalize and deduplicate|Normalizar y deduplicar|Normalizar e deduplicar','Typed amounts + business keys|Importes tipados + claves de negocio|Valores tipados + chaves de negócio')],
   [n('quality','quality-check','Validate before loading|Validar antes de cargar|Validar antes de carregar','Uniqueness + totals + schema|Unicidad + totales + esquema|Unicidade + totais + esquema'),n('reject','quarantine','Rejected rows|Filas rechazadas|Linhas rejeitadas','Reason + batch + row ID|Motivo + lote + ID de fila|Motivo + lote + ID da linha')],
   [n('load','loader','Idempotent target merge|Combinación idempotente|Mesclagem idempotente','Batch key + atomic commit|Clave de lote + commit atómico|Chave de lote + commit atômico'),n('target','warehouse','Validated sales data|Datos de ventas validados|Dados de vendas validados','Committed batches only|Solo lotes confirmados|Somente lotes confirmados')]],
  'scopes':[(1,'pipeline','etl-work','Transform before target load|Transformar antes de cargar|Transformar antes de carregar')],
  'edges':[e('file','extract'),e('extract','stage'),e('stage','transform','transform'),e('transform','quality','transform'),e('quality','reject','rejected'),e('quality','load','approved'),e('load','target')],
  'note':'ETL transforms before loading the serving target. Quarantined rows do not enter the accepted path; replay uses batch identity and idempotent writes.|ETL transforma antes de cargar el destino de consumo. Las filas rechazadas no entran a la ruta aceptada; el reproceso usa identidad e idempotencia.|ETL transforma antes de carregar o destino de consumo. Linhas rejeitadas não entram na rota aceita; reprocessamento usa identidade e idempotência.'},
 'warehouse-elt':{
  'title':'Warehouse ELT orchestration|Orquestación ELT en almacén|Orquestração ELT no armazém','view':'movement',
  'rows':[
   [n('api','api-source','Partner source API|API de origen del socio|API de origem do parceiro','Cursor + extraction interval|Cursor + intervalo de extracción|Cursor + intervalo de extração'),n('load','loader','Land source-shaped data|Cargar datos de origen|Carregar dados de origem','Load before transformation|Cargar antes de transformar|Carregar antes de transformar')],
   [n('raw','warehouse','Restricted raw tables|Tablas crudas restringidas|Tabelas brutas restritas','Source version + batch ID|Versión de origen + ID de lote|Versão de origem + ID do lote'),n('transform','transformer','Warehouse-side models|Modelos dentro del almacén|Modelos dentro do armazém','Versioned transformations|Transformaciones versionadas|Transformações versionadas')],
   [n('orchestrate','orchestrator','Dependency-aware run|Ejecución por dependencias|Execução por dependências','Retries + run identity|Reintentos + identidad de ejecución|Repetições + identidade da execução'),n('quality','quality-check','Model acceptance checks|Controles de aceptación|Controles de aceitação','Freshness + schema + counts|Actualización + esquema + conteos|Atualização + esquema + contagens')],
   [n('reject','quarantine','Hold failed publication|Retener publicación fallida|Reter publicação com falha','Keep prior accepted version|Mantener versión aceptada previa|Manter versão aceita anterior'),n('mart','data-mart','Published analytical model|Modelo analítico publicado|Modelo analítico publicado','Atomic version promotion|Promoción atómica de versión|Promoção atômica de versão')]],
  'edges':[e('api','load'),e('load','raw'),e('raw','transform','transform'),e('orchestrate','transform','control'),e('transform','quality','transform'),e('quality','reject','rejected'),e('quality','mart','approved')],
  'note':'ELT lands data before transformation in the analytical platform. A successful load does not imply that the modeled data passed its publication checks.|ELT carga datos antes de transformarlos en la plataforma analítica. Una carga exitosa no implica que el modelo supere los controles de publicación.|ELT carrega dados antes de transformá-los na plataforma analítica. Uma carga bem-sucedida não implica aprovação dos controles de publicação.'},
 'change-data-capture':{
  'title':'Snapshot and change capture|Instantánea y captura de cambios|Snapshot e captura de alterações','view':'movement',
  'rows':[
   [n('source','relational-store','Operational order database|Base operativa de pedidos|Banco operacional de pedidos','Primary business keys|Claves de negocio primarias|Chaves primárias de negócio'),n('log','transaction-log','Committed change log|Registro de cambios confirmados|Log de alterações confirmadas','Retained log position|Posición de log retenida|Posição de log retida')],
   [n('capture','cdc-reader','Snapshot then log stream|Instantánea y luego cambios|Snapshot e depois alterações','Consistent starting position|Posición inicial consistente|Posição inicial consistente'),n('topic','event-topic','Keyed change events|Eventos de cambio con clave|Eventos de alteração com chave','Insert / update / delete|Insertar / actualizar / eliminar|Inserir / atualizar / excluir')],
   [n('offset','checkpoint','Durable source position|Posición de origen persistida|Posição de origem persistida','Recover within log retention|Recuperar dentro de retención|Recuperar dentro da retenção'),n('writer','idempotent-writer','Apply by key and version|Aplicar por clave y versión|Aplicar por chave e versão','Deduplicate + propagate deletes|Deduplicar + propagar eliminaciones|Deduplicar + propagar exclusões')],
   [n('audit','audit','Lag and replay evidence|Evidencia de retraso y reproceso|Evidência de atraso e reprocesso','Detect missing log history|Detectar historial de log faltante|Detectar histórico de log ausente'),n('target','warehouse','Downstream projection|Proyección de destino|Projeção de destino','Eventually updated view|Vista actualizada eventualmente|Visão atualizada eventualmente')]],
  'edges':[e('source','log','change'),e('source','capture'),e('log','capture','change'),e('capture','topic','change'),e('capture','offset','metadata'),e('topic','writer','change'),e('writer','target','change'),e('offset','audit','metadata')],
  'note':'Snapshot handoff, log retention and restart offsets are explicit. Duplicate delivery is possible; sink idempotency and delete handling are required.|El paso de instantánea a log, la retención y las posiciones son explícitos. Puede haber duplicados; el destino debe aplicar idempotencia y eliminaciones.|A passagem de snapshot para log, retenção e posições são explícitas. Pode haver duplicatas; o destino deve aplicar idempotência e exclusões.'},
 'streaming-windows':{
  'title':'Event-time window processing|Procesamiento por tiempo de evento|Processamento por tempo de evento','view':'movement',
  'rows':[
   [n('topic','event-topic','Telemetry event stream|Flujo de eventos de telemetría|Fluxo de eventos de telemetria','Event ID + event timestamp|ID de evento + tiempo de evento|ID de evento + tempo do evento'),n('process','stream-processor','Partitioned processing|Procesamiento particionado|Processamento particionado','Per-key state and ordering|Estado y orden por clave|Estado e ordem por chave')],
   [n('watermark','watermark','Event-time progress|Progreso del tiempo de evento|Progresso do tempo de evento','Out-of-order tolerance|Tolerancia a desorden|Tolerância a desordem'),n('window','event-window','Five-minute aggregates|Agregados de cinco minutos|Agregados de cinco minutos','Declared lateness policy|Política de tardanza explícita|Política de atraso explícita')],
   [n('late','late-events','Events beyond tolerance|Eventos fuera de tolerancia|Eventos fora da tolerância','Review or corrective replay|Revisar o reprocesar|Revisar ou reprocessar'),n('checkpoint','checkpoint','Recover consistent state|Recuperar estado consistente|Recuperar estado consistente','State + consumed offsets|Estado + posiciones consumidas|Estado + posições consumidas')],
   [n('writer','idempotent-writer','Versioned aggregate upsert|Actualizar agregado versionado|Atualizar agregado versionado','Key + window + revision|Clave + ventana + revisión|Chave + janela + revisão'),n('target','data-mart','Published time series|Serie temporal publicada|Série temporal publicada','Corrections remain traceable|Correcciones trazables|Correções rastreáveis')]],
  'edges':[e('topic','process','stream'),e('process','window','stream'),e('watermark','window','control'),e('window','late','rejected'),e('process','checkpoint','metadata'),e('window','writer','transform'),e('writer','target','approved')],
  'note':'Watermarks estimate event-time progress, not wall-clock deadlines. Late events still occur; end-to-end guarantees depend on the sink and recovery protocol.|Las marcas de agua estiman progreso, no plazos de reloj. Aún llegan eventos tardíos; las garantías dependen del destino y del protocolo de recuperación.|Marcas d\'água estimam progresso, não prazos de relógio. Eventos atrasados ainda chegam; garantias dependem do destino e do protocolo de recuperação.'},
 'lakehouse-zones':{
  'title':'Governed lakehouse zones|Zonas de lakehouse gobernadas|Zonas de lakehouse governadas','view':'platforms',
  'rows':[
   [n('raw','object-store','Source-aligned objects|Objetos alineados al origen|Objetos alinhados à origem','Immutable input versions|Versiones de entrada inmutables|Versões de entrada imutáveis'),n('raw-policy','access-policy','Restricted source access|Acceso al origen restringido|Acesso à origem restrito','Least privilege + retention|Mínimo privilegio + retención|Menor privilégio + retenção')],
   [n('format','table-format','Versioned table metadata|Metadatos de tabla versionados|Metadados de tabela versionados','Schema + files + atomic commit|Esquema + archivos + commit|Esquema + arquivos + commit'),n('snapshot','snapshot','Committed table snapshot|Instantánea confirmada de tabla|Snapshot confirmado da tabela','Stable reader version|Versión estable para lectores|Versão estável para leitores')],
   [n('engine','query-engine','Authorized query engine|Motor de consultas autorizado|Mecanismo de consultas autorizado','Read committed snapshots|Leer instantáneas confirmadas|Ler snapshots confirmados'),n('mart','data-mart','Business-ready projections|Proyecciones para negocio|Projeções para negócio','Validated domain definitions|Definiciones de dominio validadas|Definições de domínio validadas')],
   [n('catalog','catalog','Discoverable metadata|Metadatos descubribles|Metadados localizáveis'),n('quality','quality-check','Publish only accepted data|Publicar datos aceptados|Publicar dados aceitos','Quality policy per zone|Política de calidad por zona|Política de qualidade por zona')]],
  'scopes':[(0,'raw-zone','raw-scope','Restricted raw input|Entrada cruda restringida|Entrada bruta restrita'),(1,'curated-zone','curated-scope','Validated table layer|Capa de tablas validadas|Camada de tabelas validadas'),(2,'serving-zone','serving-scope','Business consumption|Consumo del negocio|Consumo do negócio')],
  'edges':[e('raw-policy','raw','control'),e('raw','format','transform'),e('format','snapshot','metadata'),e('engine','snapshot','query'),e('engine','mart','transform'),e('snapshot','catalog','metadata'),e('quality','mart','control')],
  'note':'Zone names describe governance stages, not automatic isolation. Table metadata and snapshots add transactional structure; a snapshot is not a separate backup.|Las zonas describen etapas de gobierno, no aislamiento automático. Metadatos e instantáneas aportan estructura transaccional; una instantánea no es un respaldo separado.|Zonas descrevem etapas de governança, não isolamento automático. Metadados e snapshots dão estrutura transacional; snapshot não é backup separado.'},
 'warehouse-marts':{
  'title':'Consistent analytical consumption|Consumo analítico consistente|Consumo analítico consistente','view':'platforms',
  'rows':[
   [n('warehouse','warehouse','Conformed analytical data|Datos analíticos conformados|Dados analíticos conformados','Shared dimension definitions|Definiciones comunes de dimensión|Definições comuns de dimensão'),n('contract','data-contract','Metric and grain contract|Contrato de métrica y grano|Contrato de métrica e grão','Currency + time + ownership|Moneda + tiempo + propiedad|Moeda + tempo + propriedade')],
   [n('sales','data-mart','Sales domain mart|Almacén del dominio de ventas|Armazém do domínio de vendas','Sale-line grain|Grano de línea de venta|Grão de linha de venda'),n('finance','data-mart','Finance domain mart|Almacén del dominio financiero|Armazém do domínio financeiro','Posting-line grain|Grano de línea contable|Grão de linha contábil')],
   [n('semantic','semantic-model','Approved business measures|Medidas de negocio aprobadas|Medidas de negócio aprovadas','Avoid fan-out double counting|Evitar doble conteo por expansión|Evitar contagem dupla por expansão'),n('dashboard','dashboard','Governed reporting|Informes gobernados|Relatórios governados','Freshness + filter context|Actualización + contexto de filtro|Atualização + contexto de filtro')]],
  'edges':[e('contract','warehouse','control'),e('warehouse','sales','transform'),e('warehouse','finance','transform'),e('semantic','sales','query'),e('semantic','finance','query'),e('dashboard','semantic','query')],
  'note':'Data marts have explicit grains. Reconcile measures through conformed dimensions and documented rules; joining different grains can multiply totals.|Los almacenes tienen granos explícitos. Reconcilia medidas con dimensiones y reglas comunes; unir granos distintos puede multiplicar totales.|Os armazéns têm grãos explícitos. Reconcilie medidas com dimensões e regras comuns; unir grãos distintos pode multiplicar totais.'},
 'polyglot-storage':{
  'title':'Polyglot data projections|Proyecciones de datos políglotas|Projeções de dados poliglotas','view':'platforms',
  'rows':[
   [n('source','relational-store','Authoritative orders|Pedidos autoritativos|Pedidos autoritativos','System of record|Sistema de registro|Sistema de registro'),n('capture','cdc-reader','Versioned change feed|Flujo de cambios versionado|Fluxo de alterações versionado','Preserve keys and deletes|Conservar claves y eliminaciones|Preservar chaves e exclusões')],
   [n('kv','key-value-store','Low-latency lookup|Consulta de baja latencia|Consulta de baixa latência','Rebuildable by business key|Reconstruible por clave de negocio|Reconstruível por chave de negócio'),n('search','search-index','Search projection|Proyección de búsqueda|Projeção de busca','Eventual indexing lag|Retraso eventual de indexación|Atraso eventual de indexação')],
   [n('graph','graph-store','Relationship projection|Proyección de relaciones|Projeção de relacionamentos','Versioned vertices and edges|Vértices y aristas versionados|Vértices e arestas versionados'),n('document','document-store','Read-oriented document|Documento para lectura|Documento para leitura','Denormalized read model|Modelo de lectura desnormalizado|Modelo de leitura desnormalizado')]],
  'edges':[e('source','capture','change'),e('capture','kv','change'),e('capture','search','change'),e('capture','graph','change'),e('capture','document','change')],
  'note':'One authoritative source feeds independent projections. Declare staleness, idempotency and rebuild behavior; multiple stores do not imply an atomic distributed write.|Una fuente autoritativa alimenta proyecciones independientes. Declara retrasos, idempotencia y reconstrucción; varios almacenes no implican escritura atómica distribuida.|Uma fonte autoritativa alimenta projeções independentes. Declare atraso, idempotência e reconstrução; vários bancos não implicam gravação atômica distribuída.'},
 'data-product':{
  'title':'Owned data product|Producto de datos con responsable|Produto de dados com responsável','view':'platforms',
  'rows':[
   [n('owner','owner','Sales data team|Equipo de datos de ventas|Equipe de dados de vendas','Ownership + support channel|Responsable + canal de soporte|Responsável + canal de suporte'),n('catalog','catalog','Product discovery|Descubrimiento de productos|Descoberta de produtos','Metadata is not authorization|Metadatos no son autorización|Metadados não são autorização')],
   [n('product','data-product','Published sales product|Producto de ventas publicado|Produto de vendas publicado','Versioned serving interface|Interfaz de consumo versionada|Interface de consumo versionada'),n('contract','data-contract','Consumer-facing contract|Contrato para consumidores|Contrato para consumidores','Schema + grain + freshness|Esquema + grano + actualización|Esquema + grão + atualização')],
   [n('policy','access-policy','Enforced access policy|Política de acceso aplicada|Política de acesso aplicada','Identity + purpose + scope|Identidad + propósito + alcance|Identidade + finalidade + escopo'),n('consumer','query-engine','Authorized consumers|Consumidores autorizados|Consumidores autorizados','Explicit access decision|Decisión de acceso explícita|Decisão de acesso explícita')]],
  'scopes':[(1,'product-scope','product-boundary','Sales data product boundary|Límite del producto de ventas|Limite do produto de vendas')],
  'edges':[e('owner','product','control'),e('product','catalog','metadata'),e('contract','product','control'),e('policy','consumer','control'),e('consumer','product','query')],
  'note':'A data product combines ownership, contracts and a supported interface. Discovery metadata does not grant access or prove a freshness objective is met.|Un producto reúne responsable, contratos e interfaz soportada. Descubrir metadatos no concede acceso ni prueba que se cumpla un objetivo de actualización.|Um produto reúne responsável, contratos e interface suportada. Descobrir metadados não concede acesso nem comprova um objetivo de atualização.'},
 'quality-gates':{
  'title':'Quarantine before publication|Cuarentena antes de publicación|Quarentena antes da publicação','view':'governance',
  'rows':[
   [n('input','staging','Candidate customer batch|Lote candidato de clientes|Lote candidato de clientes','Batch identity and version|Identidad y versión de lote|Identidade e versão do lote'),n('rules','quality-rule','Explicit quality rules|Reglas de calidad explícitas|Regras de qualidade explícitas','Nulls + uniqueness + ranges|Nulos + unicidad + rangos|Nulos + unicidade + faixas')],
   [n('check','quality-check','Evaluate acceptance policy|Evaluar política de aceptación|Avaliar política de aceitação','Thresholds + run evidence|Umbrales + evidencia de ejecución|Limites + evidência da execução'),n('reject','quarantine','Isolate failing records|Aislar registros fallidos|Isolar registros com falha','Reason + source row identity|Motivo + identidad de origen|Motivo + identidade de origem')],
   [n('accepted','data-product','Accepted publication|Publicación aceptada|Publicação aceita','Only accepted data path|Solo ruta de datos aceptados|Somente rota de dados aceitos'),n('owner','owner','Review rejected records|Revisar registros rechazados|Revisar registros rejeitados','Correct and resubmit new batch|Corregir y reenviar nuevo lote|Corrigir e reenviar novo lote')]],
  'edges':[e('input','check'),e('rules','check','control'),e('check','reject','rejected'),e('check','accepted','approved'),e('reject','owner','metadata')],
  'note':'Publication follows the declared acceptance policy. Quarantined data is isolated; a review or repair must create a traceable revalidation, not bypass the gate.|La publicación sigue la política de aceptación. La cuarentena queda aislada; una reparación requiere revalidación trazable y no omitir el control.|A publicação segue a política de aceitação. A quarentena fica isolada; correções exigem revalidação rastreável sem ignorar o controle.'},
 'lineage-impact':{
  'title':'Dataset lineage and impact|Linaje e impacto de datos|Linhagem e impacto de dados','view':'governance',
  'rows':[
   [n('input','lineage-dataset','Order input dataset|Conjunto de pedidos de entrada|Conjunto de pedidos de entrada','Namespace + dataset name|Espacio + nombre del conjunto|Namespace + nome do conjunto'),n('job','lineage-job','Daily sales transformation|Transformación diaria de ventas|Transformação diária de vendas','Stable job definition|Definición de trabajo estable|Definição de trabalho estável')],
   [n('run','lineage-run','One execution instance|Una instancia de ejecución|Uma instância de execução','Unique run ID + state|ID único de ejecución + estado|ID único de execução + estado'),n('output','lineage-dataset','Sales output dataset|Conjunto de ventas de salida|Conjunto de vendas de saída','Output version + partitions|Versión y particiones de salida|Versão e partições de saída')],
   [n('catalog','catalog','Lineage and impact view|Vista de linaje e impacto|Visão de linhagem e impacto','Evidence from emitted events|Evidencia de eventos emitidos|Evidência de eventos emitidos'),n('consumer','dashboard','Downstream consumer|Consumidor posterior|Consumidor posterior','Assess change impact|Evaluar impacto de cambios|Avaliar impacto das alterações')]],
  'edges':[e('input','job','metadata'),e('job','run','metadata'),e('run','output','metadata'),e('input','catalog','metadata'),e('output','catalog','metadata'),e('catalog','consumer','metadata')],
  'note':'A job definition, a run and a dataset have different identities. Lineage records dependencies and observed execution; it does not prove data correctness.|Un trabajo, su ejecución y un conjunto tienen identidades distintas. El linaje registra dependencias y ejecución observada; no prueba exactitud de los datos.|Um trabalho, sua execução e um conjunto têm identidades distintas. Linhagem registra dependências e execução observada; não comprova exatidão dos dados.'},
 'privacy-retention':{
  'title':'Controlled data lifecycle|Ciclo de vida de datos controlado|Ciclo de vida de dados controlado','view':'governance',
  'rows':[
   [n('classify','classification','Classify sensitive fields|Clasificar campos sensibles|Classificar campos sensíveis','Purpose + owner + categories|Propósito + responsable + categorías|Finalidade + responsável + categorias'),n('mask','masking','Minimize consumer exposure|Minimizar exposición al consumo|Minimizar exposição ao consumo','Tokens are not anonymization|Tokens no son anonimización|Tokens não são anonimização')],
   [n('request','delete-request','Verified deletion request|Solicitud verificada de eliminación|Solicitação verificada de exclusão','Identity + scope + references|Identidad + alcance + referencias|Identidade + escopo + referências'),n('retention','retention','Applicable retention decision|Decisión de retención aplicable|Decisão de retenção aplicável','Review policy and exceptions|Revisar política y excepciones|Revisar política e exceções')],
   [n('hold','hold','Hold for authorized review|Retener para revisión autorizada|Reter para revisão autorizada','Explicit reason and review date|Motivo y fecha de revisión|Motivo e data de revisão'),n('delete','delete-worker','Apply approved deletion|Aplicar eliminación aprobada|Aplicar exclusão aprovada','Sources + indexes + replicas|Fuentes + índices + réplicas|Fontes + índices + réplicas')],
   [n('backup','backup','Recovery-copy policy|Política de copias de recuperación|Política de cópias de recuperação','Retention + restore filtering|Retención + filtrado al restaurar|Retenção + filtro na restauração'),n('audit','audit','Deletion evidence|Evidencia de eliminación|Evidência de exclusão','Record scope and exceptions|Registrar alcance y excepciones|Registrar escopo e exceções')]],
  'edges':[e('classify','mask','control'),e('classify','retention','metadata'),e('request','retention','control'),e('retention','hold','rejected'),e('retention','delete','control'),e('delete','audit','metadata'),e('retention','backup','control'),e('backup','audit','metadata')],
  'note':'This is a design review, not a legal retention schedule. Masking does not erase source data; deletions, recovery copies and holds need explicit lifecycle policies.|Es una revisión de diseño, no un calendario legal. Enmascarar no elimina el origen; eliminaciones, respaldos y bloqueos necesitan políticas explícitas.|É uma revisão de projeto, não um calendário legal. Mascarar não elimina a origem; exclusões, backups e bloqueios exigem políticas explícitas.'},
 'replay-recovery':{
  'title':'Safe replay and reconciliation|Reproceso seguro y conciliación|Reprocessamento seguro e conciliação','view':'governance',
  'rows':[
   [n('source','object-store','Retained source versions|Versiones de origen retenidas|Versões de origem retidas','Approved replay interval|Intervalo de reproceso aprobado|Intervalo de reprocesso aprovado'),n('checkpoint','checkpoint','Last accepted checkpoint|Último punto aceptado|Último ponto aceito','Input position + version|Posición y versión de entrada|Posição e versão de entrada')],
   [n('replay','replay','Bounded reprocessing run|Reproceso delimitado|Reprocessamento delimitado','Pinned code + source range|Código fijado + rango de origen|Código fixado + faixa de origem'),n('writer','idempotent-writer','Deduplicate target writes|Deduplicar escrituras de destino|Deduplicar gravações de destino','Business key + event version|Clave de negocio + versión|Chave de negócio + versão')],
   [n('reconcile','quality-check','Reconcile counts and totals|Conciliar conteos y totales|Conciliar contagens e totais','Compare accepted baseline|Comparar base aceptada|Comparar base aceita'),n('reject','quarantine','Hold inconsistent replay|Retener reproceso inconsistente|Reter reprocesso inconsistente','No checkpoint advance|Sin avanzar punto de control|Sem avançar ponto de controle')],
   [n('commit','loader','Commit accepted projection|Confirmar proyección aceptada|Confirmar projeção aceita','Advance checkpoint after commit|Avanzar punto tras confirmar|Avançar ponto após confirmar'),n('audit','audit','Recovery evidence|Evidencia de recuperación|Evidência de recuperação','Run ID + reconciled range|ID de ejecución + rango conciliado|ID de execução + faixa conciliada')]],
  'edges':[e('source','replay','replay'),e('checkpoint','replay','control'),e('replay','writer','replay'),e('writer','reconcile','transform'),e('reconcile','reject','rejected'),e('reconcile','commit','approved'),e('commit','checkpoint','control'),e('commit','audit','metadata')],
  'note':'Replay needs retained inputs, pinned transformations and an idempotent sink. Advance the accepted checkpoint after commit; failed reconciliation keeps the prior version.|El reproceso necesita entradas retenidas, transformación fijada y destino idempotente. Avanza el punto tras confirmar; si falla la conciliación, conserva la versión previa.|Reprocessamento exige entradas retidas, transformação fixada e destino idempotente. Avance o ponto após confirmar; se a conciliação falhar, preserve a versão anterior.'}
}

TITLES={slug:t(spec['title']) for slug,spec in SCENARIOS.items()}
VIEWS={slug:spec['view'] for slug,spec in SCENARIOS.items()}


def note(g,slug,y):
    g.vertex('review-note','',40,y,920,152,f'rounded=1;arcSize=8;strokeColor={g.line};fillColor={g.fill};',kind='decoration')
    g.text('review-heading',t('DESIGN CHECKPOINT|PUNTO DE DISEÑO|PONTO DE PROJETO'),60,y+14,880,30,18,extra=f'fontStyle=1;fontColor={g.muted};')
    g.text('review-body',t(SCENARIOS[slug]['note']),60,y+55,880,82,20)


def build(slug,g):
    spec=SCENARIOS[slug]; positions={}; scopes={row:(kind,ident,t(label)) for row,kind,ident,label in spec.get('scopes',[])}
    y=190
    for row,items in enumerate(spec['rows']):
        parent='1'; origin=0
        if row in scopes:
            kind,parent,label=scopes[row];g.node(kind,parent,label,40,y,920,370);origin=y+130
        for col,(ident,kind,name,detail) in enumerate(items):
            x=60+500*col;top=origin or y
            g.node(kind,ident,name,x-40 if parent!='1' else x,130 if parent!='1' else y,380,210,parent,detail)
            positions[ident]=(x,top,row,col)
        y+=(370 if parent!='1' else 210)+120
    for index,(source,target,kind,label) in enumerate(spec['edges']):
        sx,sy,sr,sc=positions[source];tx,ty,rr,tc=positions[target];points=None
        if sr==rr:
            extra=f'exitX={1 if sc<tc else 0};exitY=0.5;entryX={0 if sc<tc else 1};entryY=0.5;'
        elif rr>sr and rr in scopes:
            side=20 if tc==0 else 980;gap=sy+250
            extra=f'exitX=0.5;exitY=1;entryX={0 if tc==0 else 1};entryY=0.5;'
            points=[(sx+190,gap),(side,gap),(side,ty+105)]
        elif rr<sr and rr in scopes and sc!=tc:
            side=20 if sc==0 else 980;target_side=20 if tc==0 else 980
            extra=f'exitX={0 if sc==0 else 1};exitY=0.5;entryX={0 if tc==0 else 1};entryY=0.5;'
            points=[(side,sy+105),(side,ty+250),(target_side,ty+250),(target_side,ty+105)]
        elif rr==sr+1:
            extra='exitX=0.5;exitY=1;entryX=0.5;entryY=0;'
            if sc!=tc:
                gap=sy+210+(ty-sy-210)*0.5;points=[(sx+190,gap),(tx+190,gap)]
        else:
            side=20 if sc==0 else 980
            extra=f'exitX={0 if sc==0 else 1};exitY=0.5;entryX={0 if tc==0 else 1};entryY=0.5;'
            if sc==tc:points=[(side,sy+105),(side,ty+105)]
            else:
                gap=ty-45;points=[(side,sy+105),(side,gap),(tx+190,gap)]
                extra=f'exitX={0 if sc==0 else 1};exitY=0.5;entryX=0.5;entryY=0;'
        g.edge(f'flow-{index}',source,target,kind,label,points=points,extra=extra)
    note(g,slug,y)


def relational(g):
    items=[
     ('entity','customer','Customer|Cliente|Cliente',60,190,['PK customer_id : uuid','name : text NOT NULL','email : text UNIQUE']),
     ('table','order','Order|Pedido|Pedido',560,190,['PK order_id : uuid','FK customer_id : uuid NOT NULL','created_at : timestamp']),
     ('table','product','Product|Producto|Produto',60,700,['PK product_id : uuid','sku : text UNIQUE NOT NULL','name : text NOT NULL']),
     ('table','line','Order line|Línea de pedido|Linha do pedido',560,700,['PK (order_id, line_no)','FK order_id : uuid NOT NULL','FK product_id : uuid NOT NULL','quantity : integer CHECK > 0','unit_price : decimal CHECK >= 0']),
     ('table','receipt','Receipt|Comprobante|Comprovante',560,1210,['PK receipt_id : uuid','FK order_id : uuid UNIQUE NOT NULL','issued_at : timestamp NOT NULL'])]
    for kind,ident,label,x,y,fields in items:g.node(kind,ident,t(label),x,y,fields=[t(f) for f in fields])
    g.edge('customer-orders','customer','order','one-zero-many',extra='exitX=1;exitY=0.5;entryX=0;entryY=0.5;')
    g.edge('order-lines','order','line','one-many',extra='exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
    g.edge('product-lines','product','line','one-zero-many',extra='exitX=1;exitY=0.5;entryX=0;entryY=0.5;')
    g.edge('order-receipt','order','receipt','one-zero-one',points=[(980,365),(980,1385)],extra='exitX=1;exitY=0.5;entryX=1;entryY=0.5;')
    g.text('cardinality-legend',t('CARDINALITY\n1 : exactly one\n0..* : zero or many\n1..* : one or many\n0..1 : zero or one|CARDINALIDAD\n1 : exactamente uno\n0..* : cero o muchos\n1..* : uno o muchos\n0..1 : cero o uno|CARDINALIDADE\n1 : exatamente um\n0..* : zero ou muitos\n1..* : um ou muitos\n0..1 : zero ou um'),60,1240,380,200,20)
    note(g,'relational-orders',1680)


def star(g):
    g.node('domain','sales-domain',t('Sales analytical domain|Dominio analítico de ventas|Domínio analítico de vendas'),40,190,920,1500)
    items=[('date','Date dimension|Dimensión de fecha|Dimensão de data',20,130,['PK date_key : integer','calendar_date : date UNIQUE','fiscal_period : text']),
           ('product','Product dimension|Dimensión de producto|Dimensão de produto',520,130,['PK product_key : integer','product_id : uuid','valid_from / valid_to : timestamp']),
           ('customer','Customer dimension|Dimensión de cliente|Dimensão de cliente',270,1080,['PK customer_key : integer','customer_id : uuid','valid_from / valid_to : timestamp'])]
    for ident,label,x,y,fields in items:g.node('dimension',ident,t(label),x,y,parent='sales-domain',fields=[t(f) for f in fields])
    g.node('fact','sales',t('Sale line fact|Hecho de línea de venta|Fato de linha de venda'),270,610,parent='sales-domain',fields=[t(f) for f in ['PK sale_line_key : uuid','FK date_key : integer NOT NULL','FK product_key : integer NOT NULL','FK customer_key : integer NOT NULL','net_amount : decimal']])
    for ident,x,entry in [('date',250,0.25),('product',750,0.75)]:
        g.edge(ident+'-sales',ident,'sales','one-zero-many',points=[(x,730),(310+380*entry,730)],extra=f'exitX=0.5;exitY=1;entryX={entry};entryY=0;')
    g.edge('customer-sales','customer','sales','one-zero-many',extra='exitX=0.5;exitY=0;entryX=0.5;entryY=1;')
    note(g,'dimensional-sales',1800)


BUILDERS={slug:partial(build,slug) for slug in SCENARIOS}
BUILDERS['relational-orders']=relational
BUILDERS['dimensional-sales']=star
