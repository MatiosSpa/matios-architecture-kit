"""Sixteen fictional integration scenarios with explicit delivery contracts."""
from functools import partial
from build_uml import tr


def t(value):
    parts=value.split('|')
    return tr(*(parts if len(parts)==3 else parts*3))


def n(ident,kind,name,detail=''):
    return ident,kind,t(name),t(detail)


SCENARIOS={}


def add(slug,view,title,nodes,edges,note,scopes=()):
    parsed=[]
    for edge in edges.split():
        route,kind,*label=edge.split(':');source,target=route.split('>')
        parsed.append((source,target,kind,t(label[0] if label else '')))
    SCENARIOS[slug]=dict(view=view,title=title,rows=[nodes[i:i+2] for i in range(0,len(nodes),2)],
                         edges=parsed,note=note,scopes=scopes)

add('api-request-reply','connectivity','Correlated API request and reply|Solicitud y respuesta API correlacionadas|Solicitação e resposta API correlacionadas',[
 n('caller','client','Request a domain operation|Solicitar operación de dominio|Solicitar operação de domínio','Deadline + request ID|Plazo + ID de solicitud|Prazo + ID da solicitação'),
 n('gateway','gateway','Admit bounded API traffic|Admitir tráfico API acotado|Admitir tráfego API limitado','Size + rate + transport limits|Límites de tamaño, tasa y transporte|Limites de tamanho, taxa e transporte'),
 n('auth','authorizer','Authorize the actual operation|Autorizar la operación real|Autorizar a operação real','Identity + tenant + resource|Identidad + cliente + recurso|Identidade + cliente + recurso'),
 n('request-map','request-adapter','Map the external request|Adaptar solicitud externa|Adaptar solicitação externa','Validate before domain mapping|Validar antes de mapear al dominio|Validar antes de mapear ao domínio'),
 n('contract','contract','Versioned request and response|Solicitud y respuesta versionadas|Solicitação e resposta versionadas','Compatibility is explicit|Compatibilidad explícita|Compatibilidade explícita'),
 n('handler','service','Execute authorized operation|Ejecutar operación autorizada|Executar operação autorizada','Bound work and side effects|Acotar trabajo y efectos|Limitar trabalho e efeitos'),
 n('correlation','correlator','Match request and response|Vincular solicitud y respuesta|Vincular solicitação e resposta','Correlation ID is not authority|Correlación no es autorización|Correlação não é autorização'),
 n('response-map','response-adapter','Return an explicit outcome|Devolver resultado explícito|Retornar resultado explícito','Success, rejection or timeout|Éxito, rechazo o tiempo agotado|Sucesso, rejeição ou tempo esgotado')],
 'caller>gateway:request gateway>auth:request auth>request-map:control contract>request-map:control request-map>handler:transform handler>response-map:response correlation>response-map:control response-map>caller:response',
 'A timeout leaves the outcome uncertain; it does not undo remote effects. Correlation identifies a conversation, not permission to execute it.|Un tiempo agotado deja el resultado incierto; no deshace efectos remotos. La correlación identifica una conversación, no un permiso de ejecución.|Um tempo esgotado deixa o resultado incerto; não desfaz efeitos remotos. A correlação identifica uma conversa, não uma permissão de execução.')

add('verified-webhook','connectivity','Verify, persist and acknowledge webhooks|Verificar y confirmar recepción de webhooks|Verificar e confirmar recebimento de webhooks',[
 n('sender','webhook-sender','Deliver signed notification|Entregar notificación firmada|Entregar notificação assinada','Stable delivery identity|Identidad estable de entrega|Identidade estável de entrega'),
 n('edge','gateway','Bound the incoming request|Acotar solicitud entrante|Limitar solicitação de entrada','Raw body retained for verification|Conservar bytes para verificar|Preservar bytes para verificar'),
 n('signature','signature-check','Verify exact signed bytes|Verificar bytes firmados exactos|Verificar os bytes assinados','Trusted key + constant-time check|Clave confiable + comparación segura|Chave confiável + comparação segura'),
 n('replay','replay-guard','Enforce replay policy|Aplicar política de repetición|Aplicar política de repetição','Timestamp + delivery ID + scope|Marca temporal + ID + ámbito|Data e hora + ID + escopo'),
 n('inbox','inbox','Persist accepted delivery|Persistir entrega aceptada|Persistir entrega aceita','Durable commit before receipt|Commit durable antes del acuse|Commit durável antes da confirmação'),
 n('receipt','receipt','Acknowledge durable acceptance|Acusar aceptación durable|Confirmar aceitação durável','Duplicate: return recorded receipt|Duplicado: devolver acuse registrado|Duplicado: retornar confirmação salva'),
 n('worker','worker','Process accepted inbox records|Procesar entradas aceptadas|Processar entradas aceitas','Idempotent business effects|Efectos de negocio idempotentes|Efeitos de negócio idempotentes'),
 n('result','result-store','Record processing outcome|Registrar resultado de proceso|Registrar resultado do processo','Receipt is not business success|Acuse no implica éxito de negocio|Confirmação não implica sucesso')],
 'sender>edge:request edge>signature:request signature>replay:control replay>inbox:write inbox>receipt:event receipt>sender:response inbox>worker:deliver worker>result:write',
 'Reject invalid signatures or stale deliveries before persistence. The receipt confirms durable acceptance, not completion. Worker retries still require idempotency.|Rechaza firmas inválidas o entregas vencidas antes de persistir. El acuse confirma aceptación durable, no finalización. Los reintentos requieren idempotencia.|Rejeite assinaturas inválidas ou entregas vencidas antes de persistir. A confirmação indica aceitação durável, não conclusão. Tentativas exigem idempotência.',
 [(1,'trust-scope','verified','Verified ingress|Entrada verificada|Entrada verificada')])

add('legacy-anticorruption','connectivity','Legacy integration through domain contracts|Integración heredada con contratos de dominio|Integração legada com contratos de domínio',[
 n('legacy','legacy-system','Existing partner application|Aplicación existente del socio|Aplicação existente do parceiro','Legacy format and semantics|Formato y semántica heredados|Formato e semântica legados'),
 n('adapter','channel-adapter','Terminate the legacy protocol|Adaptar protocolo heredado|Adaptar protocolo legado','Own connection and error mapping|Controlar conexión y errores|Controlar conexão e erros'),
 n('bus','integration-bus','Route integration messages|Encaminar mensajes de integración|Encaminhar mensagens de integração','Explicit ownership and contracts|Responsables y contratos explícitos|Responsáveis e contratos explícitos'),
 n('bridge','message-bridge','Bridge bounded channels|Conectar canales acotados|Conectar canais limitados','Prevent loops; retain message ID|Evitar ciclos; conservar ID|Evitar ciclos; preservar ID'),
 n('canonical','canonical-model','Normalize the exchange format|Normalizar formato de intercambio|Normalizar formato de intercâmbio','Versioned mapping, no shared domain|Mapeo versionado, dominio separado|Mapeamento versionado, domínio separado'),
 n('facade','domain-facade','Protect domain semantics|Proteger semántica del dominio|Proteger semântica do domínio','Translate concepts and failures|Traducir conceptos y fallos|Traduzir conceitos e falhas'),
 n('domain','service','Apply domain rules|Aplicar reglas de dominio|Aplicar regras de domínio','Independent data ownership|Propiedad de datos independiente|Propriedade de dados independente'),
 n('invalid','quarantine','Hold incompatible messages|Retener mensajes incompatibles|Reter mensagens incompatíveis','Bound retention + review owner|Retención acotada + responsable|Retenção limitada + responsável')],
 'legacy>adapter:request adapter>bus:publish bus>bridge:deliver bridge>canonical:transform canonical>facade:transform facade>domain:request facade>invalid:reject',
 'A canonical exchange format does not impose one enterprise domain model. Bridges require loop prevention, identity preservation and explicit delivery guarantees.|Un formato canónico de intercambio no impone un único modelo de dominio. Los puentes requieren evitar ciclos, preservar identidad y definir garantías de entrega.|Um formato canônico de intercâmbio não impõe um único modelo de domínio. Pontes precisam evitar ciclos, preservar identidade e definir garantias de entrega.',
 [(1,'integration-scope','workspace','Managed integration workspace|Espacio de integración administrado|Espaço de integração gerenciado')])

add('managed-file-exchange','connectivity','Validate partner file exchanges|Validar intercambio de archivos externos|Validar intercâmbio de arquivos externos',[
 n('partner','file-source','Publish an immutable file|Publicar archivo inmutable|Publicar arquivo imutável','File ID + completion marker|ID de archivo + marca de cierre|ID de arquivo + marca de conclusão'),
 n('landing','landing-store','Land a complete object|Recibir objeto completo|Receber objeto completo','Scoped upload; no partial reads|Carga acotada; sin lecturas parciales|Envio limitado; sem leituras parciais'),
 n('integrity','checksum','Verify expected integrity|Verificar integridad esperada|Verificar integridade esperada','Trusted manifest + digest|Manifiesto confiable + digest|Manifesto confiável + digest'),
 n('parser','parser','Parse within resource limits|Analizar con recursos acotados|Analisar com recursos limitados','Size, depth and record limits|Límites de tamaño, profundidad y filas|Limites de tamanho, profundidade e linhas'),
 n('schema','validator','Validate records and contract|Validar registros y contrato|Validar registros e contrato','Reject or explicitly isolate rows|Rechazar o aislar filas explícitamente|Rejeitar ou isolar linhas explicitamente'),
 n('worker','worker','Process accepted records|Procesar registros aceptados|Processar registros aceitos','File + record idempotency key|Clave idempotente de archivo y fila|Chave idempotente de arquivo e linha'),
 n('invalid','quarantine','Retain invalid input evidence|Retener evidencia de entrada inválida|Reter evidência de entrada inválida','Restricted access and retention|Acceso y retención restringidos|Acesso e retenção restritos'),
 n('receipt','receipt','Report explicit batch outcome|Informar resultado explícito del lote|Informar resultado explícito do lote','Accepted, rejected and pending counts|Conteos aceptados, rechazados y pendientes|Contagens aceitas, rejeitadas e pendentes')],
 'partner>landing:write landing>integrity:deliver integrity>parser:transform integrity>invalid:reject parser>schema:transform schema>worker:deliver schema>invalid:reject worker>receipt:event',
 'A checksum detects changes relative to a trusted expected value; it does not authenticate an untrusted sender. File acceptance and business processing are separate outcomes.|Un checksum detecta cambios respecto de un valor esperado confiable; no autentica al emisor. Aceptar el archivo y procesar el negocio son resultados separados.|Um checksum detecta alterações em relação a um valor esperado confiável; não autentica o emissor. Aceitação do arquivo e processamento são resultados separados.')

add('content-based-routing','routing','Route by validated message content|Enrutar por contenido validado|Rotear por conteúdo validado',[
 n('source','publisher','Publish a versioned command|Publicar comando versionado|Publicar comando versionado','Message ID + contract version|ID de mensaje + versión de contrato|ID de mensagem + versão do contrato'),
 n('validate','validator','Validate routing fields|Validar campos de enrutamiento|Validar campos de roteamento','Reject ambiguous or missing keys|Rechazar claves ambiguas o ausentes|Rejeitar chaves ambíguas ou ausentes'),
 n('router','router','Choose exactly one destination|Elegir exactamente un destino|Escolher exatamente um destino','Mutually exclusive rules + default|Reglas excluyentes + ruta por defecto|Regras exclusivas + rota padrão'),
 n('local','endpoint','Domestic fulfillment channel|Canal de atención nacional|Canal de atendimento nacional','Authorized domestic contract|Contrato nacional autorizado|Contrato nacional autorizado'),
 n('external','endpoint','International fulfillment channel|Canal de atención internacional|Canal de atendimento internacional','Authorized international contract|Contrato internacional autorizado|Contrato internacional autorizado'),
 n('invalid','quarantine','Explicit unmatched destination|Destino explícito sin coincidencia|Destino explícito sem correspondência','No silent loss or implicit broadcast|Sin pérdida silenciosa ni difusión|Sem perda silenciosa nem difusão')],
 'source>validate:publish validate>router:deliver validate>invalid:reject router>local:deliver:Local router>external:deliver:Global router>invalid:reject',
 'This router selects one destination per valid message. Recipient lists and publish-subscribe have different fan-out semantics; unmatched input has an explicit outcome.|Este enrutador elige un destino por mensaje válido. Las listas de destinatarios y publicación-suscripción tienen otra semántica; una entrada sin coincidencia tiene salida explícita.|Este roteador escolhe um destino por mensagem válida. Listas de destinatários e publicação-assinatura têm outra semântica; entradas sem correspondência têm saída explícita.')

add('split-aggregate','routing','Split, correlate and complete a batch|Dividir, correlacionar y completar un lote|Dividir, correlacionar e concluir um lote',[
 n('batch','publisher','Submit a bounded batch|Enviar lote acotado|Enviar lote limitado','Batch ID + expected item count|ID de lote + cantidad esperada|ID do lote + quantidade esperada'),
 n('splitter','splitter','Create stable child identities|Crear identidades estables por parte|Criar identidades estáveis por parte','Batch ID + item key + sequence|ID de lote + clave + secuencia|ID do lote + chave + sequência'),
 n('worker','worker','Process each item idempotently|Procesar cada parte con idempotencia|Processar cada parte com idempotência','Out-of-order and duplicate delivery|Entregas repetidas y fuera de orden|Entregas repetidas e fora de ordem'),
 n('aggregate','aggregator','Collect distinct correlated results|Reunir resultados correlacionados únicos|Reunir resultados correlacionados únicos','Durable state by batch and item ID|Estado durable por lote y parte|Estado durável por lote e parte'),
 n('complete','completion-policy','Require the declared item set|Exigir conjunto de partes declarado|Exigir conjunto de partes declarado','Count distinct IDs, not deliveries|Contar IDs únicos, no entregas|Contar IDs únicos, não entregas'),
 n('deadline','timeout','Bound aggregation lifetime|Acotar tiempo de agregación|Limitar tempo de agregação','Explicit missing-item outcome|Resultado explícito de partes faltantes|Resultado explícito de partes ausentes'),
 n('result','result-store','Publish complete batch outcome|Publicar resultado de lote completo|Publicar resultado do lote completo','Accepted only after completeness|Aceptar solo después de completar|Aceitar somente após completar'),
 n('incomplete','manual-case','Resolve incomplete batches|Resolver lotes incompletos|Resolver lotes incompletos','Late result policy + retention|Política de tardíos + retención|Política de atrasos + retenção')],
 'batch>splitter:publish splitter>worker:deliver worker>aggregate:event complete>aggregate:control deadline>aggregate:control aggregate>result:publish aggregate>incomplete:reject',
 'Aggregation needs correlation, a completeness rule and a result policy. Duplicate deliveries cannot satisfy missing items; late results follow an explicit retention policy.|Agregar requiere correlación, regla de completitud y política de resultado. Los duplicados no reemplazan partes faltantes; los resultados tardíos siguen una política explícita.|Agregar exige correlação, regra de completude e política de resultado. Duplicatas não substituem partes ausentes; resultados atrasados seguem uma política explícita.',
 [(1,'processing-scope','batch-scope','One correlated batch|Un lote correlacionado|Um lote correlacionado')])

add('scatter-gather','routing','Query recipients with a bounded gather|Consultar destinatarios con espera acotada|Consultar destinatários com espera limitada',[
 n('request','client','Request comparable quotes|Solicitar cotizaciones comparables|Solicitar cotações comparáveis','Correlation + response deadline|Correlación + plazo de respuesta|Correlação + prazo de resposta'),
 n('recipients','recipient-list','Select authorized providers|Seleccionar proveedores autorizados|Selecionar provedores autorizados','Fixed recipient set per request|Conjunto fijo por solicitud|Conjunto fixo por solicitação'),
 n('provider-a','remote-service','Provider A quote|Cotización del proveedor A|Cotação do provedor A','Independent response and failure|Respuesta y fallo independientes|Resposta e falha independentes'),
 n('provider-b','remote-service','Provider B quote|Cotización del proveedor B|Cotação do provedor B','Independent response and failure|Respuesta y fallo independientes|Resposta e falha independentes'),
 n('gather','aggregator','Gather correlated responses|Reunir respuestas correlacionadas|Reunir respostas correlacionadas','One accepted response per provider|Una respuesta aceptada por proveedor|Uma resposta aceita por provedor'),
 n('deadline','timeout','Close the collection window|Cerrar ventana de recopilación|Encerrar janela de coleta','Late responses excluded by policy|Excluir tardíos según política|Excluir atrasos conforme política'),
 n('policy','completion-policy','Choose full or partial outcome|Elegir resultado total o parcial|Escolher resultado total ou parcial','Minimum responses + explicit status|Mínimo de respuestas + estado explícito|Mínimo de respostas + estado explícito'),
 n('result','result-store','Return the evaluated quote set|Devolver conjunto evaluado|Retornar conjunto avaliado','Partial is never labeled complete|Parcial nunca se marca completo|Parcial nunca é marcado completo')],
 'request>recipients:request recipients>provider-a:request recipients>provider-b:request provider-a>gather:response provider-b>gather:response deadline>gather:control policy>gather:control gather>result:response result>request:response',
 'Gathering is bounded by policy, not the assumption that every recipient replies. Minimum quorum, duplicate responses and partial outcomes must be explicit.|La espera se acota por política, no suponiendo que todos respondan. El mínimo de respuestas, los duplicados y los resultados parciales deben ser explícitos.|A espera é limitada por política, sem supor que todos responderão. Mínimo de respostas, duplicatas e resultados parciais devem ser explícitos.')

add('enrich-and-minimize','routing','Enrich eligible messages and minimize data|Enriquecer mensajes elegibles y minimizar datos|Enriquecer mensagens elegíveis e minimizar dados',[
 n('source','publisher','Submit an integration event|Enviar evento de integración|Enviar evento de integração','Message identity + tenant scope|Identidad de mensaje + ámbito|Identidade da mensagem + escopo'),
 n('eligibility','message-filter','Select eligible messages|Seleccionar mensajes elegibles|Selecionar mensagens elegíveis','Explicit eligibility predicate|Condición explícita de elegibilidad|Condição explícita de elegibilidade'),
 n('enricher','enricher','Add authorized reference fields|Agregar referencias autorizadas|Adicionar referências autorizadas','Tenant-scoped lookup; bounded cache|Consulta por cliente; caché acotada|Consulta por cliente; cache limitado'),
 n('lookup','lookup-store','Serve versioned reference data|Entregar referencias versionadas|Fornecer referências versionadas','Source version + freshness policy|Versión de origen + vigencia|Versão de origem + validade'),
 n('minimize','content-filter','Remove unnecessary fields|Eliminar campos innecesarios|Remover campos desnecessários','Explicit output allowlist|Lista explícita de campos permitidos|Lista explícita de campos permitidos'),
 n('target','endpoint','Receive the minimal contract|Recibir contrato mínimo|Receber contrato mínimo','No hidden sensitive payload copy|Sin copia oculta de datos sensibles|Sem cópia oculta de dados sensíveis'),
 n('rejected','result-store','Record ineligible outcome|Registrar resultado no elegible|Registrar resultado não elegível','Minimal reason, no raw body|Motivo mínimo, sin cuerpo completo|Motivo mínimo, sem corpo completo'),
 n('contract','contract','Pin the output contract|Fijar contrato de salida|Fixar contrato de saída','Missing lookup has explicit policy|Consulta fallida con política explícita|Consulta sem resultado tem política')],
 'source>eligibility:publish eligibility>enricher:deliver eligibility>rejected:reject enricher>lookup:read lookup>enricher:response enricher>minimize:transform contract>minimize:control minimize>target:deliver',
 'Message filtering selects whole messages; content filtering removes fields. Enrichment must respect identity scope and freshness, and must not expand downstream access.|Filtrar mensajes selecciona mensajes completos; filtrar contenido elimina campos. Enriquecer debe respetar identidad y vigencia, sin ampliar el acceso del destino.|Filtrar mensagens seleciona mensagens inteiras; filtrar conteúdo remove campos. Enriquecer deve respeitar identidade e validade, sem ampliar o acesso do destino.')

add('pubsub-fanout','messaging','Independent durable subscriptions|Suscripciones durables independientes|Assinaturas duráveis independentes',[
 n('publisher','publisher','Publish a domain event|Publicar evento de dominio|Publicar evento de domínio','Stable event identity + version|Identidad estable + versión|Identidade estável + versão'),
 n('topic','topic','Route to active subscriptions|Distribuir a suscripciones activas|Distribuir para assinaturas ativas','Explicit routing and retention|Enrutamiento y retención explícitos|Roteamento e retenção explícitos'),
 n('sub-a','subscription','Fulfillment subscription|Suscripción de atención|Assinatura de atendimento','Independent backlog and retries|Pendientes y reintentos propios|Pendências e tentativas próprias'),
 n('sub-b','subscription','Reporting subscription|Suscripción de informes|Assinatura de relatórios','Independent backlog and retries|Pendientes y reintentos propios|Pendências e tentativas próprias'),
 n('consumer-a','consumer','Process fulfillment event|Procesar evento de atención|Processar evento de atendimento','Acknowledge after durable effect|Acusar después del efecto durable|Confirmar após efeito durável'),
 n('consumer-b','consumer','Process reporting event|Procesar evento de informe|Processar evento de relatório','Acknowledge after durable effect|Acusar después del efecto durable|Confirmar após efeito durável')],
 'publisher>topic:publish topic>publisher:confirm topic>sub-a:deliver topic>sub-b:deliver sub-a>consumer-a:deliver sub-b>consumer-b:deliver consumer-a>sub-a:ack consumer-b>sub-b:ack',
 'Each subscription owns its delivery position. A slow subscriber does not acknowledge another subscriber. Broker confirmation does not prove that either consumer completed processing.|Cada suscripción controla sus entregas. Un suscriptor lento no confirma por otro. La confirmación del broker no demuestra que los consumidores terminaron de procesar.|Cada assinatura controla suas entregas. Um assinante lento não confirma pelo outro. A confirmação do broker não demonstra que os consumidores concluíram o processamento.',
 [(1,'subscription-scope','subscriptions','Separate delivery state|Estado de entrega separado|Estado de entrega separado')])

add('competing-consumers','messaging','Competing workers on one queue|Ejecutores competidores en una cola|Executores concorrentes em uma fila',[
 n('producer','publisher','Publish work items|Publicar unidades de trabajo|Publicar unidades de trabalho','Stable identity per work item|Identidad estable por unidad|Identidade estável por unidade'),
 n('queue','queue','Deliver each attempt to one worker|Entregar cada intento a un ejecutor|Entregar cada tentativa a um executor','Bound prefetch and concurrency|Acotar precarga y concurrencia|Limitar prefetch e concorrência'),
 n('worker-a','consumer','Worker A handles one attempt|Ejecutor A procesa un intento|Executor A processa uma tentativa','May be redelivered after a crash|Puede repetirse después de un fallo|Pode repetir após uma falha'),
 n('worker-b','consumer','Worker B handles another attempt|Ejecutor B procesa otro intento|Executor B processa outra tentativa','No strict global processing order|Sin orden global estricto de proceso|Sem ordem global estrita de processo'),
 n('commit-a','unit-of-work','Commit A effect idempotently|Confirmar efecto A con idempotencia|Confirmar efeito A com idempotência','Business state + deduplication key|Estado + clave de deduplicación|Estado + chave de deduplicação'),
 n('commit-b','unit-of-work','Commit B effect idempotently|Confirmar efecto B con idempotencia|Confirmar efeito B com idempotência','Business state + deduplication key|Estado + clave de deduplicación|Estado + chave de deduplicação')],
 'producer>queue:publish queue>producer:confirm queue>worker-a:deliver:A queue>worker-b:deliver:B worker-a>commit-a:write worker-b>commit-b:write commit-a>queue:ack commit-b>queue:ack',
 'The branches represent different delivery attempts, not broadcast copies. A worker crash can cause redelivery; acknowledge only after the durable idempotent effect is committed.|Las ramas son intentos distintos, no copias difundidas. Un fallo puede provocar otra entrega; acusa solo después de confirmar el efecto durable e idempotente.|As ramificações são tentativas distintas, não cópias difundidas. Uma falha pode causar nova entrega; confirme somente após concluir o efeito durável e idempotente.')

add('transactional-outbox','messaging','Commit state and outbox before publishing|Confirmar estado y salida antes de publicar|Confirmar estado e saída antes de publicar',[
 n('command','client','Request a business change|Solicitar cambio de negocio|Solicitar alteração de negócio','Command ID + aggregate version|ID de comando + versión de entidad|ID de comando + versão da entidade'),
 n('transaction','unit-of-work','Commit business state and event|Confirmar estado de negocio y evento|Confirmar estado de negócio e evento','Both records in one database commit|Ambos registros en un commit local|Ambos os registros em um commit local'),
 n('business','business-store','Persist the business change|Persistir cambio de negocio|Persistir alteração de negócio','Same local database transaction|Misma transacción local de datos|Mesma transação local de dados'),
 n('outbox','outbox','Persist the pending event|Persistir evento pendiente|Persistir evento pendente','Stable event ID + aggregate order|ID estable + orden por entidad|ID estável + ordem por entidade'),
 n('relay','relay','Read committed outbox records|Leer eventos de salida confirmados|Ler eventos de saída confirmados','Retry with the same event identity|Reintentar con la misma identidad|Repetir com a mesma identidade'),
 n('broker','queue','Accept the published event|Aceptar evento publicado|Aceitar evento publicado','Publisher confirmation required|Requiere confirmación al publicador|Exige confirmação ao publicador'),
 n('checkpoint','checkpoint','Record confirmed publication|Registrar publicación confirmada|Registrar publicação confirmada','Advance only after broker confirm|Avanzar solo tras confirmar el broker|Avançar apenas após confirmação'),
 n('consumer','consumer','Apply an idempotent event effect|Aplicar efecto de evento idempotente|Aplicar efeito de evento idempotente','Duplicates remain possible|Los duplicados siguen siendo posibles|Duplicatas continuam possíveis')],
 'command>transaction:request transaction>business:write transaction>outbox:write outbox>relay:deliver relay>broker:publish broker>relay:confirm relay>checkpoint:write broker>consumer:deliver consumer>broker:ack',
 'Only business state and outbox share the local transaction. Publishing is separate and may duplicate after a crash. Preserve event identity and per-aggregate order; consumers deduplicate.|Solo negocio y salida comparten transacción local. Publicar es separado y puede duplicarse tras un fallo. Conserva identidad y orden por entidad; el consumidor deduplica.|Só negócio e saída compartilham a transação local. Publicar é separado e pode duplicar após falha. Preserve identidade e ordem por entidade; o consumidor deduplica.',
 [(1,'transaction-scope','atomic-write','One database, one commit|Una base de datos, un commit|Um banco de dados, um commit')])

add('idempotent-inbox','messaging','Commit deduplication and local effect together|Confirmar deduplicación y efecto local juntos|Confirmar deduplicação e efeito local juntos',[
 n('broker','queue','Redeliver until acknowledged|Reentregar hasta recibir acuse|Reentregar até receber confirmação','At-least-once delivery contract|Contrato de entrega al menos una vez|Contrato de entrega pelo menos uma vez'),
 n('receiver','idempotent-receiver','Atomically accept a new identity|Aceptar identidad nueva atómicamente|Aceitar identidade nova atomicamente','Unique key scoped to consumer|Clave única por consumidor|Chave única por consumidor'),
 n('inbox','inbox','Record the processed message ID|Registrar ID de mensaje procesado|Registrar ID da mensagem processada','Unique constraint in same database|Restricción única en la misma base|Restrição única no mesmo banco'),
 n('effect','business-store','Apply the local business effect|Aplicar efecto de negocio local|Aplicar efeito de negócio local','Only for a new accepted identity|Solo para identidad nueva aceptada|Somente para identidade nova aceita'),
 n('result','result-store','Expose the committed outcome|Exponer resultado confirmado|Expor resultado confirmado','Duplicate returns prior outcome|Duplicado devuelve resultado previo|Duplicata retorna resultado anterior'),
 n('receipt','receipt','Acknowledge committed processing|Acusar procesamiento confirmado|Confirmar processamento concluído','No acknowledgement before commit|Sin acuse antes del commit|Sem confirmação antes do commit')],
 'broker>receiver:deliver receiver>inbox:write receiver>effect:write inbox>result:reference effect>result:event result>receipt:event receipt>broker:ack',
 'The unique identity and business effect must commit atomically. A separate deduplication cache is insufficient. External side effects need their own idempotency or an outbox.|La identidad única y el efecto deben confirmarse atómicamente. Una caché separada no basta. Los efectos externos requieren idempotencia propia o bandeja de salida.|A identidade única e o efeito devem ser confirmados atomicamente. Um cache separado não basta. Efeitos externos exigem idempotência própria ou caixa de saída.',
 [(1,'transaction-scope','atomic-effect','One local atomic effect|Un efecto local atómico|Um efeito local atômico')])

add('bounded-retry-dlq','reliability','Bound retries and control dead-letter replay|Acotar reintentos y controlar reenvíos|Limitar tentativas e controlar reenvios',[
 n('queue','queue','Deliver accepted work|Entregar trabajo aceptado|Entregar trabalho aceito','Message ID + attempt budget|ID de mensaje + presupuesto de intentos|ID de mensagem + limite de tentativas'),
 n('worker','consumer','Process with idempotency|Procesar con idempotencia|Processar com idempotência','Commit effect before acknowledgement|Confirmar efecto antes del acuse|Confirmar efeito antes da confirmação'),
 n('classify','failure-classifier','Classify the processing failure|Clasificar fallo de procesamiento|Classificar falha de processamento','Transient, permanent or exhausted|Transitorio, permanente o agotado|Transitório, permanente ou esgotado'),
 n('retry','retry-scheduler','Schedule a bounded retry|Programar reintento acotado|Agendar nova tentativa limitada','Backoff + jitter + total deadline|Espera variable + plazo total|Espera variável + prazo total'),
 n('dead','dead-letter','Retain failed work and reason|Retener fallo y motivo|Reter falha e motivo','Restricted payload + finite retention|Contenido restringido + retención finita|Conteúdo restrito + retenção finita'),
 n('operator','operator','Review cause and replay eligibility|Revisar causa y elegibilidad de reenvío|Revisar causa e elegibilidade de reenvio','Repair cause; authorize exact scope|Corregir causa; autorizar alcance|Corrigir causa; autorizar escopo'),
 n('gate','replay-gate','Replay with preserved identity|Reenviar conservando identidad|Reenviar preservando identidade','Rate limit + separate replay audit|Límite de tasa + auditoría de reenvío|Limite de taxa + auditoria de reenvio'),
 n('audit','result-store','Record replay outcome|Registrar resultado de reenvío|Registrar resultado do reenvio','Do not hide repeated failure|No ocultar fallos repetidos|Não ocultar falhas repetidas')],
 'queue>worker:deliver worker>queue:ack worker>classify:reject classify>retry:retry classify>dead:reject retry>queue:retry dead>operator:event operator>gate:control gate>queue:retry gate>audit:event',
 'A dead-letter route is not guaranteed storage by itself. Confirm handoff before acknowledging the original. Replay preserves identity and requires a bounded, reviewed policy.|Una ruta de fallidos no garantiza almacenamiento. Confirma el traspaso antes de acusar el original. El reenvío conserva identidad y requiere política acotada y revisada.|Uma rota de falhas não garante armazenamento. Confirme a transferência antes de confirmar o original. O reenvio preserva identidade e exige política limitada e revisada.')

add('circuit-breaker','reliability','Isolate remote calls and probe recovery|Aislar llamadas remotas y probar recuperación|Isolar chamadas remotas e testar recuperação',[
 n('caller','client','Request bounded remote work|Solicitar trabajo remoto acotado|Solicitar trabalho remoto limitado','Propagate deadline and cancellation|Propagar plazo y cancelación|Propagar prazo e cancelamento'),
 n('bulkhead','bulkhead','Bound concurrent calls|Acotar llamadas simultáneas|Limitar chamadas simultâneas','Queue capacity + rejection policy|Capacidad de cola + política de rechazo|Capacidade da fila + política de rejeição'),
 n('breaker','circuit-breaker','Admit calls by circuit state|Admitir llamadas según circuito|Admitir chamadas conforme circuito','Closed, open and half-open|Cerrado, abierto y semiabierto|Fechado, aberto e semiaberto'),
 n('remote','remote-service','Execute admitted calls|Ejecutar llamadas admitidas|Executar chamadas admitidas','Idempotency for retried operations|Idempotencia para operaciones repetidas|Idempotência para operações repetidas'),
 n('state','breaker-state','Track bounded failure evidence|Registrar evidencia acotada de fallos|Registrar evidência limitada de falhas','Threshold + observation window|Umbral + ventana de observación|Limite + janela de observação'),
 n('probe','probe','Allow limited recovery probes|Permitir pruebas limitadas de recuperación|Permitir testes limitados de recuperação','Half-open permits only|Permisos solo en semiabierto|Permissões somente em semiaberto'),
 n('deadline','timeout','Bound each call duration|Acotar duración de cada llamada|Limitar duração de cada chamada','A timeout is an uncertain outcome|Tiempo agotado implica incertidumbre|Tempo esgotado implica incerteza'),
 n('fallback','fallback','Return a declared degraded result|Devolver resultado degradado declarado|Retornar resultado degradado declarado','Never fabricate business success|Nunca inventar éxito de negocio|Nunca inventar sucesso de negócio')],
 'caller>bulkhead:request bulkhead>breaker:request breaker>remote:request remote>breaker:response breaker>state:event state>breaker:control breaker>probe:control probe>remote:request deadline>breaker:control breaker>fallback:reject fallback>caller:response',
 'A breaker limits calls during failure; it neither retries nor rolls back remote work. Half-open probes are bounded. A fallback must declare degraded behavior, not invent success.|El circuito limita llamadas durante fallos; no reintenta ni revierte trabajo remoto. Las pruebas semiabiertas son acotadas. La alternativa debe declarar degradación, no inventar éxito.|O circuito limita chamadas durante falhas; não repete nem reverte trabalho remoto. Testes semiabertos são limitados. A alternativa deve declarar degradação, não inventar sucesso.')

add('saga-orchestration','reliability','Orchestrate local steps and compensation|Orquestar pasos locales y compensaciones|Orquestrar etapas locais e compensações',[
 n('request','client','Start a reservation saga|Iniciar saga de reserva|Iniciar saga de reserva','Saga ID + command identity|ID de saga + identidad de comando|ID da saga + identidade do comando'),
 n('coordinator','orchestrator','Coordinate durable saga progress|Coordinar avance durable de saga|Coordenar progresso durável da saga','Commands, replies and deadlines|Comandos, respuestas y plazos|Comandos, respostas e prazos'),
 n('inventory','service','Reserve inventory locally|Reservar inventario localmente|Reservar estoque localmente','Committed reservation + identity|Reserva confirmada + identidad|Reserva confirmada + identidade'),
 n('billing','service','Reject payment in this scenario|Rechazar pago en este escenario|Rejeitar pagamento neste cenário','Definitive rejection, not timeout|Rechazo definitivo, no tiempo agotado|Rejeição definitiva, não tempo esgotado'),
 n('state','saga-state','Persist each saga transition|Persistir cada transición de saga|Persistir cada transição da saga','Durable dispatch via outbox|Envío durable mediante salida|Envio durável por caixa de saída'),
 n('compensate','compensator','Release the inventory reservation|Liberar reserva de inventario|Liberar reserva de estoque','Idempotent compensating command|Comando compensatorio idempotente|Comando compensatório idempotente'),
 n('manual','manual-case','Escalate failed compensation|Escalar compensación fallida|Escalar compensação com falha','Owner + retry budget + evidence|Responsable + intentos + evidencia|Responsável + tentativas + evidência'),
 n('result','result-store','Report actual saga outcome|Informar resultado real de saga|Informar resultado real da saga','Pending until compensation confirmed|Pendiente hasta confirmar compensación|Pendente até confirmar compensação')],
 'request>coordinator:request coordinator>inventory:request inventory>coordinator:response coordinator>billing:request billing>coordinator:reject coordinator>state:write coordinator>compensate:compensate compensate>inventory:compensate inventory>compensate:response compensate>coordinator:response compensate>manual:reject coordinator>result:event',
 'Participants commit separate local transactions. Compensation is a new business action, not database rollback. Persist pending work; do not report success while compensation remains unresolved.|Los participantes confirman transacciones locales separadas. Compensar es otra acción de negocio, no rollback de datos. Persiste lo pendiente; no declares éxito con compensación sin resolver.|Os participantes confirmam transações locais separadas. Compensar é outra ação de negócio, não rollback de dados. Persista pendências; não declare sucesso com compensação não resolvida.',
 [(1,'saga-scope','participants','Separate local transactions|Transacciones locales separadas|Transações locais separadas')])

add('claim-check-retention','reliability','Reference large payloads with bounded retention|Referenciar contenido con retención acotada|Referenciar conteúdo com retenção limitada',[
 n('source','publisher','Publish a large logical message|Publicar mensaje lógico grande|Publicar mensagem lógica grande','Stable identity + content digest|Identidad estable + digest del contenido|Identidade estável + digest do conteúdo'),
 n('store','payload-store','Persist the authorized payload|Persistir contenido autorizado|Persistir conteúdo autorizado','Immutable object + tenant scope|Objeto inmutable + ámbito de cliente|Objeto imutável + escopo do cliente'),
 n('claim','claim-check','Build an opaque payload reference|Crear referencia opaca de contenido|Criar referência opaca do conteúdo','Object ID + version + digest|ID de objeto + versión + digest|ID do objeto + versão + digest'),
 n('broker','queue','Deliver the small envelope|Entregar sobre pequeño|Entregar envelope pequeno','Reference is not an access token|Referencia no equivale a permiso|Referência não equivale a permissão'),
 n('consumer','consumer','Fetch and verify scoped content|Leer y verificar contenido autorizado|Ler e verificar conteúdo autorizado','Authorize, verify digest, process|Autorizar, verificar digest y procesar|Autorizar, verificar digest e processar'),
 n('policy','access-policy','Authorize each payload read|Autorizar cada lectura de contenido|Autorizar cada leitura do conteúdo','Identity + tenant + object version|Identidad + cliente + versión de objeto|Identidade + cliente + versão do objeto'),
 n('checkpoint','checkpoint','Record committed consumption|Registrar consumo confirmado|Registrar consumo confirmado','Include redelivery and replay windows|Incluir ventanas de reentrega y reenvío|Incluir janelas de reentrega e reenvio'),
 n('retention','retention-policy','Apply safe payload expiry|Aplicar vencimiento seguro del contenido|Aplicar expiração segura do conteúdo','Completion + replay horizon + holds|Finalización + ventana de reenvío + bloqueos|Conclusão + janela de reenvio + bloqueios')],
 'source>store:write store>claim:reference claim>broker:publish broker>consumer:deliver consumer>policy:request policy>store:control consumer>store:read store>consumer:response consumer>checkpoint:write checkpoint>broker:ack checkpoint>retention:event retention>store:control',
 'Publish the reference only after payload persistence. Opaque references do not grant access. Retention must cover pending deliveries and allowed replay; expired payloads need an explicit outcome.|Publica la referencia después de persistir el contenido. Una referencia opaca no da acceso. Retén durante entregas pendientes y reenvíos permitidos; el vencimiento exige resultado explícito.|Publique a referência após persistir o conteúdo. Uma referência opaca não dá acesso. Retenha durante entregas pendentes e reenvios permitidos; expiração exige resultado explícito.')




TITLES={slug:t(spec["title"]) for slug,spec in SCENARIOS.items()}
VIEWS={slug:spec["view"] for slug,spec in SCENARIOS.items()}

# The saga has simultaneous command, reply and compensation paths. Reserve
# central lanes and distinct card ports instead of stacking them on one margin.
SAGA_ROUTES = {
    ('coordinator','inventory'): ([(500,250),(500,610),(250,610)], (0,.2857,.5,0)),
    ('inventory','coordinator'): ([(480,690),(480,330)], (1,.1905,0,.6667)),
    ('coordinator','billing'): ([(750,470),(750,620)], (.5,1,.5,0)),
    ('billing','coordinator'): ([(982,720),(982,330)], (1,.3333,1,.6667)),
    ('coordinator','state'): ([(520,360),(520,960),(250,960)], (0,.8095,.5,0)),
    ('coordinator','compensate'): ([(974,360),(974,1115)], (1,.8095,1,.5)),
    ('compensate','inventory'): ([(500,1080),(500,780)], (0,.3333,1,.619)),
    ('inventory','compensate'): ([(250,930),(680,930)], (.5,1,.3158,0)),
    ('compensate','coordinator'): ([(990,1150),(990,260)], (1,.6667,1,.3333)),
    ('coordinator','result'): ([(966,290),(966,1450)], (1,.4762,1,.5238)),
}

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
        gutter=18+5*(index%5)
        if sr==rr and any(a==target and b==source for a,b,_,_ in spec['edges']):
            lane=sy-35 if sc<tc else sy+245
            anchor=0 if sc<tc else 1
            points=[(sx+190,lane),(tx+190,lane)]
            extra=f'exitX=0.5;exitY={anchor};entryX=0.5;entryY={anchor};'
        elif sr==rr:
            extra=f'exitX={1 if sc<tc else 0};exitY=0.5;entryX={0 if sc<tc else 1};entryY=0.5;'
        elif rr>sr and rr in scopes:
            side=gutter if tc==0 else 1000-gutter;gap=sy+235+6*(index%4)
            extra=f'exitX=0.5;exitY=1;entryX={0 if tc==0 else 1};entryY=0.5;'
            points=[(sx+190,gap),(side,gap),(side,ty+105)]
        elif rr<sr and rr in scopes and sc!=tc:
            side=gutter if sc==0 else 1000-gutter;target_side=gutter if tc==0 else 1000-gutter
            extra=f'exitX={0 if sc==0 else 1};exitY=0.5;entryX={0 if tc==0 else 1};entryY=0.5;'
            points=[(side,sy+105),(side,ty+250),(target_side,ty+250),(target_side,ty+105)]
        elif rr==sr+1:
            extra='exitX=0.5;exitY=1;entryX=0.5;entryY=0;'
            if sc!=tc:
                gap=sy+245+15*(index%4);points=[(sx+190,gap),(tx+190,gap)]
        else:
            side=gutter if sc==0 else 1000-gutter
            extra=f'exitX={0 if sc==0 else 1};exitY=0.5;entryX={0 if tc==0 else 1};entryY=0.5;'
            if sc==tc:points=[(side,sy+105),(side,ty+105)]
            else:
                gap=ty-16-4*(index%3);entry=0.3+0.2*(index%3);points=[(side,sy+105),(side,gap),(tx+380*entry,gap)]
                extra=f'exitX={0 if sc==0 else 1};exitY=0.5;entryX={entry};entryY=0;'
        if slug=='saga-orchestration' and (source,target) in SAGA_ROUTES:
            points,ports=SAGA_ROUTES[source,target]
            extra=''.join(f'{key}={value};' for key,value in zip(('exitX','exitY','entryX','entryY'),ports))
        g.edge(f'flow-{index}',source,target,kind,label,points=points,extra=extra)
    note(g,slug,y)



BUILDERS={slug:partial(build,slug) for slug in SCENARIOS}
