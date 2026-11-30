"""Sixteen fictional observability scenarios with explicit signal and response contracts."""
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

add('trace-context','instrumentation','Trace a distributed request|Trazar una solicitud distribuida|Rastrear uma solicitação distribuída',[
 n('front','application','Frontend request|Solicitud del frontend|Solicitação do frontend','No credentials in attributes|Sin credenciales en atributos|Sem credenciais nos atributos'),
 n('sdk','sdk','Create the entry span|Crear span de entrada|Criar span de entrada','Parent-based recording policy|Política basada en padre|Política baseada no pai'),
 n('context','context','Inject validated trace context|Inyectar contexto validado|Injetar contexto validado','Trace ID is not authorization|ID de traza no autoriza|ID de rastreamento não autoriza'),
 n('child','span','Record downstream execution|Registrar ejecución dependiente|Registrar execução dependente','Same trace, new span ID|Misma traza, nuevo ID de span|Mesmo rastreamento, novo ID de span'),
 n('resource','resource','Identify service and environment|Identificar servicio y entorno|Identificar serviço e ambiente','Stable service identity|Identidad estable de servicio|Identidade estável do serviço'),
 n('collector','collector','Receive ended spans|Recibir spans finalizados|Receber spans finalizados','Asynchronous bounded export|Exportación asíncrona acotada|Exportação assíncrona limitada'),
 n('store','trace-store','Store sampled traces|Guardar trazas muestreadas|Guardar rastreamentos amostrados','Sampling may leave gaps|El muestreo puede dejar vacíos|Amostragem pode deixar lacunas'),
 n('view','dashboard','Inspect causal evidence|Inspeccionar evidencia causal|Inspecionar evidência causal','Clock skew affects timing|Desfase de reloj afecta tiempos|Desvio de relógio afeta tempos')],
 'front>sdk:request sdk>context:context context>child:context sdk>collector:telemetry child>collector:telemetry resource>collector:control collector>store:export store>view:response',
 'Context joins spans; it grants no permissions. Instrumented spans describe observed work, not every request. Keep sensitive baggage out and account for missing spans and clock skew.|El contexto relaciona spans; no concede permisos. Los spans describen trabajo observado, no toda solicitud. Excluye datos sensibles y considera spans ausentes y desfase de reloj.|O contexto relaciona spans; não concede permissões. Spans descrevem trabalho observado, não toda solicitação. Exclua dados sensíveis e considere spans ausentes e desvio de relógio.',
 [(1,'instrumentation-scope','boundary','Instrumented call boundary|Límite de llamada instrumentada|Limite de chamada instrumentada')])

add('metric-histograms','instrumentation','Aggregate compatible latency histograms|Agregar histogramas de latencia compatibles|Agregar histogramas de latência compatíveis',[
 n('app','application','Observe every eligible request|Observar cada solicitud elegible|Observar cada solicitação elegível','Duration in seconds|Duración en segundos|Duração em segundos'),
 n('instrument','metric','Record duration observations|Registrar observaciones de duración|Registrar observações de duração','Stable unit and meaning|Unidad y significado estables|Unidade e significado estáveis'),
 n('labels','cardinality','Bound metric dimensions|Acotar dimensiones de métricas|Limitar dimensões de métricas','Route template, no user IDs|Ruta plantilla, sin ID de usuario|Rota modelo, sem ID de usuário'),
 n('histogram','histogram','Accumulate compatible buckets|Acumular buckets compatibles|Acumular buckets compatíveis','Count + sum + distribution|Conteo + suma + distribución|Contagem + soma + distribuição'),
 n('store','metrics-store','Store time series|Guardar series temporales|Guardar séries temporais','Explicit reset and time semantics|Reinicios y tiempos explícitos|Reinícios e tempos explícitos'),
 n('rule','rule','Aggregate before estimating p95|Agregar antes de estimar p95|Agregar antes de estimar p95','Never average instance percentiles|No promediar percentiles por instancia|Não calcular média de percentis'),
 n('query','query','Select a comparable population|Seleccionar población comparable|Selecionar população comparável','Same unit and bucket schema|Misma unidad y esquema de buckets|Mesma unidade e esquema de buckets'),
 n('view','dashboard','Show estimate and request count|Mostrar estimación y conteo|Mostrar estimativa e contagem','Quantile accuracy depends on buckets|Precisión depende de buckets|Precisão depende dos buckets')],
 'app>instrument:telemetry labels>histogram:control instrument>histogram:process histogram>store:export store>rule:process query>rule:query rule>view:response',
 'A percentile is not additive. Aggregate compatible histogram observations before estimating a quantile; do not average p95 values. Bound label cardinality and show sparse populations.|Un percentil no es aditivo. Agrega observaciones compatibles antes de estimar un cuantil; no promedies valores p95. Acota cardinalidad y muestra poblaciones escasas.|Um percentil não é aditivo. Agregue observações compatíveis antes de estimar um quantil; não calcule a média de p95. Limite cardinalidade e mostre populações escassas.')

add('structured-logs','instrumentation','Correlate minimized structured logs|Correlacionar registros estructurados mínimos|Correlacionar logs estruturados mínimos',[
 n('app','application','Emit structured events|Emitir eventos estructurados|Emitir eventos estruturados','Do not log tokens or raw bodies|No registrar tokens ni cuerpos|Não registrar tokens nem corpos'),
 n('record','log-record','Record event and observed time|Registrar tiempo de evento y recepción|Registrar tempo de evento e recepção','Severity + event identity|Severidad + identidad del evento|Severidade + identidade do evento'),
 n('redact','redactor','Apply an attribute allowlist|Aplicar lista de atributos permitidos|Aplicar lista de atributos permitidos','Minimize before durable storage|Minimizar antes de persistir|Minimizar antes de persistir'),
 n('context','context','Attach safe correlation IDs|Adjuntar IDs de correlación seguros|Anexar IDs de correlação seguros','Trace ID and span ID only|Solo ID de traza y span|Somente ID de rastreamento e span'),
 n('store','log-store','Persist approved log records|Persistir registros aprobados|Persistir logs aprovados','Restricted query and retention|Consulta y retención restringidas|Consulta e retenção restritas'),
 n('trace','trace-store','Resolve retained trace evidence|Resolver evidencia de traza retenida|Resolver evidência de rastreamento','Trace may not have been sampled|La traza puede no estar muestreada|Rastreamento pode não ter sido amostrado'),
 n('query','query','Search authorized log scope|Buscar en ámbito autorizado|Buscar no escopo autorizado','Tenant and time constraints|Restricciones de cliente y tiempo|Restrições de cliente e tempo'),
 n('view','dashboard','Show correlated observations|Mostrar observaciones relacionadas|Mostrar observações relacionadas','Correlation is not proof of cause|Correlación no prueba causalidad|Correlação não prova causalidade')],
 'app>record:telemetry record>redact:process context>redact:correlate redact>store:write query>store:query store>view:response trace>view:correlate',
 'Prevent sensitive collection at the source; redaction is a second boundary. Correlation is useful even when the referenced trace is missing, and never replaces authorization to query either store.|Evita recolectar datos sensibles en origen; la minimización es un segundo límite. La correlación sirve aunque falte la traza y no reemplaza autorización para consultar los almacenes.|Evite coletar dados sensíveis na origem; minimização é um segundo limite. A correlação serve mesmo sem o rastreamento e não substitui autorização para consultar os armazenamentos.')

add('synthetic-probes','instrumentation','Observe a bounded external journey|Observar un recorrido externo acotado|Observar uma jornada externa limitada',[
 n('schedule','scheduler','Schedule independent probes|Programar sondas independientes|Agendar sondas independentes','Frequency + timeout + location|Frecuencia + plazo + ubicación|Frequência + prazo + local'),
 n('probe','probe','Run with a synthetic identity|Ejecutar con identidad sintética|Executar com identidade sintética','Restricted account, no real orders|Cuenta limitada, sin pedidos reales|Conta limitada, sem pedidos reais'),
 n('journey','journey','Exercise the critical journey|Ejercitar recorrido crítico|Exercitar jornada crítica','Isolated test data and cleanup|Datos de prueba y limpieza|Dados de teste e limpeza'),
 n('check','check','Validate response semantics|Validar semántica de respuesta|Validar semântica da resposta','Status alone is insufficient|El estado por sí solo no basta|O status sozinho não basta'),
 n('metric','metric','Record success and duration|Registrar éxito y duración|Registrar sucesso e duração','By bounded location and journey|Por ubicación y recorrido acotados|Por local e jornada limitados'),
 n('heartbeat','heartbeat','Report probe execution freshness|Informar vigencia de ejecución|Informar atualização da execução','Missing run is not a success|Ejecución ausente no es éxito|Execução ausente não é sucesso'),
 n('view','dashboard','Compare external observations|Comparar observaciones externas|Comparar observações externas','Synthetic population is separate|Población sintética separada|População sintética separada'),
 n('alert','alert-rule','Detect failed or absent probes|Detectar sondas fallidas o ausentes|Detectar sondas falhas ou ausentes','Timeout and no-data handling|Tratar tiempo agotado y ausencia|Tratar tempo esgotado e ausência')],
 'schedule>probe:control probe>journey:request journey>check:response check>metric:telemetry probe>heartbeat:telemetry metric>view:response metric>alert:process heartbeat>alert:process',
 'Synthetic checks measure selected journeys from selected locations. Keep their population separate from real-user SLIs, and distinguish endpoint failure from a probe that never ran.|Las sondas miden recorridos y ubicaciones seleccionados. Separa su población de los SLI de usuarios reales y distingue un fallo del servicio de una sonda que no se ejecutó.|Sondas medem jornadas e locais selecionados. Separe sua população dos SLIs de usuários reais e diferencie falha do serviço de uma sonda que não executou.')

add('collector-pipeline','pipelines','Process telemetry through explicit stages|Procesar telemetría por etapas explícitas|Processar telemetria por etapas explícitas',[
 n('sdk','sdk','Emit bounded telemetry batches|Emitir lotes de telemetría acotados|Emitir lotes de telemetria limitados','Nonblocking application budget|Límite de carga en aplicación|Limite de carga na aplicação'),
 n('receiver','receiver','Authenticate telemetry ingress|Autenticar entrada de telemetría|Autenticar entrada de telemetria','Transport security + size limits|Transporte seguro + límite de tamaño|Transporte seguro + limite de tamanho'),
 n('redact','redactor','Remove disallowed attributes|Quitar atributos no permitidos|Remover atributos não permitidos','Before persistent queues|Antes de colas persistentes|Antes de filas persistentes'),
 n('process','processor','Normalize resource and batch|Normalizar recurso y agrupar|Normalizar recurso e agrupar','Signal-specific ordered processors|Procesadores ordenados por señal|Processadores ordenados por sinal'),
 n('exporter','exporter','Export to approved backend|Exportar al almacén aprobado|Exportar ao destino aprovado','Bounded time and queue capacity|Tiempo y capacidad acotados|Tempo e capacidade limitados'),
 n('store','metrics-store','Persist accepted metrics|Persistir métricas aceptadas|Persistir métricas aceitas','Backend acknowledgement semantics|Semántica de acuse del almacén|Semântica de confirmação do destino'),
 n('loss','loss','Expose refused or dropped data|Exponer datos rechazados o perdidos|Expor dados rejeitados ou perdidos','Counters plus pipeline identity|Contadores e identidad del flujo|Contadores e identidade do fluxo'),
 n('health','heartbeat','Monitor collector health externally|Monitorear recolector externamente|Monitorar coletor externamente','Independent visibility path|Ruta de visibilidad independiente|Rota de visibilidade independente')],
 'sdk>receiver:telemetry receiver>redact:process redact>process:process process>exporter:process exporter>store:export receiver>loss:reject exporter>loss:reject loss>health:telemetry',
 'Receivers, ordered processors and exporters form a configured signal pipeline. Sanitization precedes persistence. A healthy process does not prove that telemetry reaches its destination.|Receptores, procesadores ordenados y exportadores forman un flujo por señal. La limpieza precede a la persistencia. Un proceso saludable no prueba entrega al destino.|Receptores, processadores ordenados e exportadores formam um fluxo por sinal. A limpeza precede a persistência. Um processo saudável não prova entrega ao destino.',
 [(1,'pipeline-scope','pipeline','Ordered processing stages|Etapas ordenadas de procesamiento|Etapas ordenadas de processamento')])

add('tail-sampling','pipelines','Make bounded tail-sampling decisions|Decidir muestreo diferido con límites|Decidir amostragem tardia com limites',[
 n('spans','span','Emit eligible spans|Emitir spans elegibles|Emitir spans elegíveis','Earlier head drops are irreversible|Descartes previos no se recuperan|Descartes anteriores não se recuperam'),
 n('router','trace-router','Route by stable trace identity|Enrutar por identidad de traza|Rotear por identidade de rastreamento','Same trace to one decision owner|Misma traza al mismo responsable|Mesmo rastreamento ao mesmo responsável'),
 n('buffer','buffer','Buffer pending trace fragments|Retener fragmentos pendientes|Reter fragmentos pendentes','Capacity + decision wait|Capacidad + espera de decisión|Capacidade + espera de decisão'),
 n('sampler','tail-sampler','Select traces by declared policy|Seleccionar trazas según política|Selecionar rastreamentos por política','Error and latency bias is explicit|Sesgo por error y latencia explícito|Viés por erro e latência explícito'),
 n('policy','sampling','Bound wait and late-span handling|Acotar espera y spans tardíos|Limitar espera e spans tardios','Late fragments may be incomplete|Fragmentos tardíos incompletos|Fragmentos tardios incompletos'),
 n('store','trace-store','Store selected trace evidence|Guardar evidencia seleccionada|Guardar evidência selecionada','Not an unbiased SLI population|No es población imparcial del SLI|Não é população imparcial do SLI'),
 n('loss','loss','Count eviction and policy drops|Contar desalojos y descartes|Contar remoções e descartes','Separate overload from selection|Separar sobrecarga de selección|Separar sobrecarga de seleção'),
 n('view','dashboard','Show sampling and completeness|Mostrar muestreo y completitud|Mostrar amostragem e completude','Rates, capacity and late arrivals|Tasas, capacidad y tardíos|Taxas, capacidade e atrasos')],
 'spans>router:telemetry router>buffer:process buffer>sampler:process policy>sampler:control sampler>store:export buffer>loss:reject sampler>loss:reject store>view:response loss>view:telemetry',
 'Tail sampling requires trace affinity and bounded memory/time. Late or evicted spans can leave incomplete traces. Selected error-heavy traces must not become the denominator of an availability SLI.|El muestreo diferido requiere afinidad por traza y límites de memoria y tiempo. Spans tardíos o desalojados dejan trazas incompletas. Las trazas sesgadas no son denominador de disponibilidad.|A amostragem tardia exige afinidade e limites de memória e tempo. Spans atrasados ou removidos deixam rastreamentos incompletos. Rastreamentos enviesados não são denominador de disponibilidade.')

add('resilient-export','pipelines','Bound telemetry buffering and retries|Acotar búferes y reintentos de telemetría|Limitar buffers e tentativas de telemetria',[
 n('processor','processor','Prepare minimized telemetry|Preparar telemetría mínima|Preparar telemetria mínima','Persist only approved attributes|Persistir solo atributos aprobados|Persistir apenas atributos aprovados'),
 n('queue','queue','Persist bounded pending exports|Persistir envíos pendientes acotados|Persistir envios pendentes limitados','Disk capacity + retention horizon|Capacidad de disco + retención|Capacidade de disco + retenção'),
 n('exporter','exporter','Attempt backend delivery|Intentar entrega al almacén|Tentar entrega ao destino','Retryable versus permanent failure|Fallo temporal o permanente|Falha temporária ou permanente'),
 n('store','log-store','Accept telemetry batches|Aceptar lotes de telemetría|Aceitar lotes de telemetria','Response can be partial or lost|Respuesta parcial o perdida|Resposta parcial ou perdida'),
 n('retry','retry','Retry within time and size budgets|Reintentar dentro de límites|Tentar novamente dentro dos limites','Backoff + jitter + maximum elapsed|Espera gradual + variación + plazo|Espera gradual + variação + prazo'),
 n('loss','loss','Expose exhaustion and rejection|Exponer agotamiento y rechazo|Expor esgotamento e rejeição','Loss remains possible|La pérdida sigue siendo posible|A perda continua possível'),
 n('view','dashboard','Track queue age and capacity|Seguir antigüedad y capacidad|Acompanhar idade e capacidade','Duplicates may reach the backend|Pueden llegar duplicados al almacén|Duplicatas podem chegar ao destino'),
 n('alert','alert-rule','Alert before capacity is exhausted|Alertar antes de agotar capacidad|Alertar antes de esgotar capacidade','Independent operational channel|Canal operativo independiente|Canal operacional independente')],
 'processor>queue:write queue>exporter:export exporter>store:export store>exporter:response retry>exporter:control exporter>loss:reject queue>view:telemetry loss>alert:alert view>alert:process',
 'A persistent queue improves restart recovery, not unlimited retention or exactly-once delivery. Permanent errors, full disks and expired retries can lose data; lost responses can cause duplicates.|Una cola persistente mejora recuperación tras reinicio, no retención ilimitada ni entrega única. Errores permanentes, disco lleno y plazos causan pérdidas; respuestas perdidas pueden duplicar datos.|Uma fila persistente melhora recuperação após reinício, não retenção ilimitada nem entrega única. Erros permanentes, disco cheio e prazos causam perdas; respostas perdidas podem duplicar dados.')

add('tenant-isolation','pipelines','Authorize telemetry by tenant|Autorizar telemetría por cliente|Autorizar telemetria por cliente',[
 n('identity','identity','Authenticate the sending workload|Autenticar carga emisora|Autenticar carga emissora','Trusted identity, not body labels|Identidad confiable, no etiquetas|Identidade confiável, não rótulos'),
 n('authorize','authorizer','Bind identity to tenant scope|Vincular identidad al cliente|Vincular identidade ao cliente','Reject tenant mismatches|Rechazar cliente inconsistente|Rejeitar cliente inconsistente'),
 n('quota','quota','Apply scoped ingest limits|Aplicar límites de entrada por cliente|Aplicar limites de entrada por cliente','Rate + series + payload budget|Tasa + series + tamaño|Taxa + séries + tamanho'),
 n('router','tenant-router','Route only authorized telemetry|Enrutar solo telemetría autorizada|Rotear apenas telemetria autorizada','No caller-selected destination|Sin destino elegido por emisor|Sem destino escolhido pelo emissor'),
 n('store','trace-store','Store partitioned tenant evidence|Guardar evidencia por cliente|Guardar evidência por cliente','Isolation at storage and query|Aislamiento en almacén y consulta|Isolamento em armazenamento e consulta'),
 n('query','query','Authorize every read separately|Autorizar cada lectura por separado|Autorizar cada leitura separadamente','Trace ID is not a capability|ID de traza no concede acceso|ID de rastreamento não concede acesso'),
 n('audit','audit','Audit policy decisions|Auditar decisiones de política|Auditar decisões de política','Identity + scope + outcome|Identidad + ámbito + resultado|Identidade + escopo + resultado'),
 n('reject','loss','Record bounded rejection metadata|Registrar metadatos de rechazo|Registrar metadados de rejeição','No raw rejected payload|Sin contenido rechazado en bruto|Sem conteúdo rejeitado bruto')],
 'identity>authorize:request authorize>quota:control quota>router:control router>store:export query>store:query authorize>audit:write query>audit:write authorize>reject:reject quota>reject:reject',
 'Tenant attributes supplied by a sender are untrusted until bound to authenticated identity. Ingest and query authorization are separate controls; do not use trace IDs or metric labels as access tokens.|Los atributos enviados no son confiables hasta vincularlos con identidad autenticada. Entrada y consulta requieren controles separados; los IDs de traza o etiquetas no son permisos.|Atributos enviados não são confiáveis até vinculá-los à identidade autenticada. Entrada e consulta exigem controles separados; IDs de rastreamento ou rótulos não são permissões.',
 [(2,'tenant-scope','tenant','Authorized tenant storage and reads|Almacenamiento y lectura autorizados|Armazenamento e leitura autorizados')])

add('availability-slo','objectives','Define an availability SLI population|Definir población del SLI de disponibilidad|Definir população do SLI de disponibilidade',[
 n('journey','journey','Choose a user-visible outcome|Elegir resultado visible al usuario|Escolher resultado visível ao usuário','Document eligible requests|Documentar solicitudes elegibles|Documentar solicitações elegíveis'),
 n('metric','metric','Count good and eligible events|Contar eventos buenos y elegibles|Contar eventos bons e elegíveis','Same boundary and exclusions|Mismo límite y exclusiones|Mesmo limite e exclusões'),
 n('sli','sli','Compute good / eligible|Calcular buenos / elegibles|Calcular bons / elegíveis','Zero denominator is undefined|Denominador cero es indefinido|Denominador zero é indefinido'),
 n('slo','slo','Set target 99.9% over 30 days|Fijar meta 99,9% en 30 días|Definir meta 99,9% em 30 dias','Illustrative request-based objective|Objetivo ilustrativo por solicitudes|Objetivo ilustrativo por solicitações'),
 n('window','window','Evaluate one rolling window|Evaluar una ventana móvil|Avaliar uma janela móvel','Consistent eligible population|Población elegible consistente|População elegível consistente'),
 n('budget','budget','Allow 0.1% bad eligible events|Permitir 0,1% de eventos malos|Permitir 0,1% de eventos ruins','Budget is not an uptime guarantee|Presupuesto no garantiza disponibilidad|Orçamento não garante disponibilidade'),
 n('missing','no-data','Mark absent evidence as unknown|Marcar evidencia ausente desconocida|Marcar evidência ausente desconhecida','Never synthesize healthy samples|No inventar muestras saludables|Não inventar amostras saudáveis'),
 n('view','dashboard','Show SLI, volume and coverage|Mostrar SLI, volumen y cobertura|Mostrar SLI, volume e cobertura','Include exclusions and missingness|Incluir exclusiones y ausencias|Incluir exclusões e ausências')],
 'journey>metric:control metric>sli:telemetry slo>budget:control window>sli:control sli>budget:process sli>view:response budget>view:response missing>view:control',
 'Good and total counts must share the same eligible population and time window. Zero traffic is not 100% success; absent telemetry is unknown. The example target is a design choice, not a guarantee.|Conteos buenos y totales comparten población elegible y ventana. Cero tráfico no es éxito del 100%; telemetría ausente es desconocida. La meta ilustrativa es una decisión, no garantía.|Contagens boas e totais compartilham população elegível e janela. Tráfego zero não é sucesso de 100%; telemetria ausente é desconhecida. A meta ilustrativa é uma decisão, não garantia.',
 [(1,'objective-scope','population','One request-based objective|Un objetivo por solicitudes|Um objetivo por solicitações')])

add('latency-slo','objectives','Measure threshold-based latency success|Medir éxito por umbral de latencia|Medir sucesso por limite de latência',[
 n('histogram','histogram','Observe all eligible durations|Observar duraciones elegibles|Observar durações elegíveis','Seconds; include failures by policy|Segundos; fallos según política|Segundos; falhas conforme política'),
 n('threshold','slo','Target 99% at or below 300 ms|Meta 99% hasta 300 ms|Meta 99% até 300 ms','Illustrative 30-day objective|Objetivo ilustrativo de 30 días|Objetivo ilustrativo de 30 dias'),
 n('rule','rule','Count durations at or below 0.3 s|Contar duraciones hasta 0,3 s|Contar durações até 0,3 s','Bucket boundary includes equality|Umbral incluye igualdad|Limite inclui igualdade'),
 n('sli','sli','Divide good by eligible count|Dividir buenos entre elegibles|Dividir bons por elegíveis','Same request and time scope|Mismas solicitudes y ventana|Mesmas solicitações e janela'),
 n('window','window','Keep the 30-day population|Mantener población de 30 días|Manter população de 30 dias','Reset-aware counter evaluation|Evaluar reinicios de contadores|Avaliar reinícios de contadores'),
 n('budget','budget','Track slow-event budget|Seguir presupuesto de eventos lentos|Acompanhar orçamento de eventos lentos','1% allowed bad fraction|Fracción mala permitida de 1%|Fração ruim permitida de 1%'),
 n('missing','no-data','Expose gaps and zero traffic|Exponer vacíos y tráfico cero|Expor lacunas e tráfego zero','Unknown is distinct from good|Desconocido es distinto de bueno|Desconhecido é distinto de bom'),
 n('view','dashboard','Show threshold ratio and volume|Mostrar proporción y volumen|Mostrar proporção e volume','A p95 is not this SLI|Un p95 no es este SLI|Um p95 não é este SLI')],
 'histogram>rule:telemetry threshold>rule:control rule>sli:process histogram>sli:telemetry window>sli:control sli>budget:process budget>view:response missing>view:control',
 'For a threshold SLO, count qualifying events rather than comparing averaged percentiles. Align histogram boundaries with 0.3 seconds and keep errors, timeouts and missing data explicit.|Para un SLO por umbral, cuenta eventos elegibles en vez de comparar percentiles promediados. Alinea buckets con 0,3 segundos y explicita errores, tiempos agotados y datos ausentes.|Para um SLO por limite, conte eventos elegíveis em vez de comparar percentis médios. Alinhe buckets com 0,3 segundos e explicite erros, tempos esgotados e dados ausentes.')

add('burn-rate-alerts','objectives','Alert on sustained budget consumption|Alertar por consumo sostenido del presupuesto|Alertar por consumo sustentado do orçamento',[
 n('sli','sli','Measure bad / eligible events|Medir eventos malos / elegibles|Medir eventos ruins / elegíveis','Use unsampled outcome counters|Usar contadores sin muestreo|Usar contadores sem amostragem'),
 n('slo','slo','Use 99.9% target over 30 days|Usar meta 99,9% en 30 días|Usar meta 99,9% em 30 dias','Allowed bad fraction = 0.001|Fracción mala permitida = 0,001|Fração ruim permitida = 0,001'),
 n('burn','burn','Divide bad ratio by 0.001|Dividir proporción mala por 0,001|Dividir proporção ruim por 0,001','1x consumes budget at planned rate|1x consume al ritmo previsto|1x consome no ritmo previsto'),
 n('window','window','Evaluate paired time windows|Evaluar pares de ventanas|Avaliar pares de janelas','1 h + 5 min; 6 h + 30 min|1 h + 5 min; 6 h + 30 min|1 h + 5 min; 6 h + 30 min'),
 n('fast','alert-rule','Fast pair: both exceed 14.4x|Par rápido: ambos superan 14,4x|Par rápido: ambos superam 14,4x','AND within the 1 h / 5 min pair|AND dentro del par 1 h / 5 min|AND dentro do par 1 h / 5 min'),
 n('slow','alert-rule','Slow pair: both exceed 6x|Par lento: ambos superan 6x|Par lento: ambos superam 6x','AND within the 6 h / 30 min pair|AND dentro del par 6 h / 30 min|AND dentro do par 6 h / 30 min'),
 n('router','alert-router','Page if either pair is true|Notificar si cualquier par se cumple|Notificar se qualquer par for verdadeiro','OR across pairs; deduplicate|OR entre pares; deduplicar|OR entre pares; deduplicar'),
 n('missing','no-data','Handle insufficient evidence|Tratar evidencia insuficiente|Tratar evidência insuficiente','Missing series are not zero errors|Series ausentes no son cero errores|Séries ausentes não são zero erros')],
 'sli>burn:telemetry slo>burn:control burn>window:process window>fast:process window>slow:process fast>router:alert slow>router:alert missing>router:control',
 'The example pairs use AND inside each pair and OR across pairs. Thresholds depend on the 30-day 99.9% objective; they are not universal. Sparse traffic and missing series need explicit handling.|Los pares usan AND dentro de cada par y OR entre pares. Los umbrales dependen de la meta 99,9% a 30 días; no son universales. Tráfico escaso y series ausentes requieren tratamiento explícito.|Os pares usam AND dentro de cada par e OR entre pares. Limites dependem da meta 99,9% em 30 dias; não são universais. Tráfego escasso e séries ausentes exigem tratamento explícito.')

add('telemetry-health','objectives','Detect observability blind spots|Detectar puntos ciegos de observabilidad|Detectar pontos cegos de observabilidade',[
 n('collector','collector','Expose pipeline self-metrics|Exponer métricas del recolector|Expor métricas do coletor','Received, refused, sent and failed|Recibidos, rechazados, enviados y fallidos|Recebidos, rejeitados, enviados e falhos'),
 n('heartbeat','heartbeat','Send an end-to-end canary|Enviar señal testigo de extremo a extremo|Enviar sinal de teste ponta a ponta','Known sequence and bounded delay|Secuencia conocida y demora acotada|Sequência conhecida e atraso limitado'),
 n('store','metrics-store','Observe arrivals at the backend|Observar llegadas al almacén|Observar chegadas ao destino','Process up does not mean delivered|Proceso activo no implica entrega|Processo ativo não implica entrega'),
 n('loss','loss','Track drop counts and queue age|Seguir descartes y edad de cola|Acompanhar descartes e idade da fila','Distinguish selection from failure|Distinguir selección de fallo|Distinguir seleção de falha'),
 n('probe','probe','Check from an independent path|Comprobar por ruta independiente|Verificar por rota independente','Separate failure domain|Dominio de fallo separado|Domínio de falha separado'),
 n('missing','no-data','Detect stale or absent canaries|Detectar señales testigo ausentes|Detectar sinais de teste ausentes','Timeout is an explicit unknown|Tiempo agotado es desconocido|Tempo esgotado é desconhecido'),
 n('alert','alert-rule','Alert on pipeline blindness|Alertar por pérdida de visibilidad|Alertar por perda de visibilidade','Do not infer service health|No inferir salud del servicio|Não inferir saúde do serviço'),
 n('oncall','oncall','Receive independent notification|Recibir notificación independiente|Receber notificação independente','Test the notification path|Probar ruta de notificación|Testar rota de notificação')],
 'collector>store:telemetry heartbeat>store:telemetry collector>loss:telemetry probe>store:query store>probe:response probe>missing:process missing>alert:alert loss>alert:alert alert>oncall:alert',
 'A missing signal can mean a broken observation path, not a healthy or failed service. Check both pipeline self-metrics and end-to-end arrival through an independent notification path.|Una señal ausente puede indicar un fallo de observación, no un servicio sano o fallido. Comprueba métricas del flujo y llegada de extremo a extremo con notificación independiente.|Um sinal ausente pode indicar falha de observação, não serviço saudável ou falho. Verifique métricas do fluxo e chegada ponta a ponta com notificação independente.')

add('alert-routing','response','Route actionable grouped alerts|Enrutar alertas agrupadas y accionables|Rotear alertas agrupados e acionáveis',[
 n('rule','alert-rule','Evaluate service symptoms|Evaluar síntomas del servicio|Avaliar sintomas do serviço','Alert state is not a notification|Estado de alerta no es notificación|Estado de alerta não é notificação'),
 n('group','group','Group by service and incident|Agrupar por servicio e incidente|Agrupar por serviço e incidente','Bounded labels and grouping delay|Etiquetas y demora acotadas|Rótulos e atraso limitados'),
 n('silence','silence','Authorize a temporary silence|Autorizar silencio temporal|Autorizar silêncio temporário','Owner, reason and expiry|Responsable, motivo y vencimiento|Responsável, motivo e expiração'),
 n('inhibit','inhibition','Suppress dependent notifications|Suprimir notificaciones dependientes|Suprimir notificações dependentes','Only while a matching cause fires|Solo con causa coincidente activa|Somente com causa correspondente ativa'),
 n('router','alert-router','Deduplicate and route notifications|Deduplicar y enrutar notificaciones|Deduplicar e rotear notificações','Severity + service owner|Severidad + responsable|Severidade + responsável'),
 n('oncall','oncall','Notify the responsible responder|Notificar responsable de guardia|Notificar responsável de plantão','Escalation if not acknowledged|Escalar si no hay acuse|Escalar sem confirmação'),
 n('audit','audit','Retain routing and silence history|Guardar historial de rutas y silencios|Guardar histórico de rotas e silêncios','Suppression does not resolve cause|Suprimir no resuelve la causa|Suprimir não resolve a causa'),
 n('incident','incident','Track acknowledged incident|Seguir incidente con acuse|Acompanhar incidente confirmado','Acknowledged is not resolved|Acusado no es resuelto|Confirmado não é resolvido')],
 'rule>group:alert group>router:alert silence>router:control inhibit>router:control router>oncall:alert silence>audit:write router>audit:write oncall>incident:write',
 'Grouping reduces noise; silences and inhibition suppress notifications rather than repairing service health. Keep ownership and expiry explicit, and distinguish fired, notified, acknowledged and resolved.|Agrupar reduce ruido; silencios e inhibición suprimen notificaciones, no reparan el servicio. Define responsable y vencimiento; distingue alerta activa, notificada, acusada y resuelta.|Agrupar reduz ruído; silêncios e inibição suprimem notificações, não reparam o serviço. Defina responsável e expiração; diferencie alerta ativo, notificado, confirmado e resolvido.')

add('incident-response','response','Authorize mitigation and verify recovery|Autorizar mitigación y verificar recuperación|Autorizar mitigação e verificar recuperação',[
 n('oncall','oncall','Assess user impact|Evaluar impacto al usuario|Avaliar impacto ao usuário','Severity and incident owner|Severidad y responsable|Severidade e responsável'),
 n('incident','incident','Open an evidence-backed incident|Abrir incidente con evidencia|Abrir incidente com evidência','Record uncertainty and hypotheses|Registrar incertidumbre e hipótesis|Registrar incerteza e hipóteses'),
 n('runbook','runbook','Choose a bounded response|Elegir respuesta acotada|Escolher resposta limitada','Preconditions and stop criteria|Precondiciones y criterios de parada|Precondições e critérios de parada'),
 n('approval','approval','Authorize the actual action|Autorizar la acción concreta|Autorizar a ação concreta','Scope, identity and rollback plan|Ámbito, identidad y plan de reversión|Escopo, identidade e plano de reversão'),
 n('mitigation','mitigation','Apply approved mitigation|Aplicar mitigación aprobada|Aplicar mitigação aprovada','Least privilege and bounded changes|Privilegio mínimo y cambio acotado|Privilégio mínimo e mudança limitada'),
 n('verify','check','Verify sustained user recovery|Verificar recuperación sostenida|Verificar recuperação sustentada','Independent signals and observation|Señales independientes y observación|Sinais independentes e observação'),
 n('timeline','timeline','Record actions and outcomes|Registrar acciones y resultados|Registrar ações e resultados','Timestamps, owners and evidence|Tiempos, responsables y evidencia|Tempos, responsáveis e evidência'),
 n('review','postmortem','Assign measurable follow-ups|Asignar acciones verificables|Atribuir ações verificáveis','Learning review after stabilization|Revisión tras estabilización|Revisão após estabilização')],
 'oncall>incident:write incident>runbook:correlate runbook>approval:control approval>mitigation:control mitigation>verify:recover mitigation>timeline:write verify>timeline:write timeline>review:correlate',
 'An alert never grants authority to change production. Verify recovery before closing the incident and preserve failed actions in the timeline. Follow-ups have owners and evidence of completion.|Una alerta no autoriza cambios en producción. Verifica recuperación antes de cerrar el incidente y conserva acciones fallidas en la cronología. Las acciones posteriores tienen responsable y evidencia.|Um alerta não autoriza mudanças em produção. Verifique recuperação antes de encerrar o incidente e preserve ações falhas na cronologia. Ações posteriores têm responsável e evidência.',
 [(2,'response-scope','response','Approved action and verification|Acción aprobada y verificación|Ação aprovada e verificação')])

add('recovery-verification','response','Measure recovery with an isolated restore|Medir recuperación con restauración aislada|Medir recuperação com restauração isolada',[
 n('targets','recovery-target','Declare RTO and RPO targets|Declarar objetivos RTO y RPO|Declarar objetivos RTO e RPO','Targets are not measured results|Objetivos no son resultados medidos|Objetivos não são resultados medidos'),
 n('backup','backup','Select an authorized recovery copy|Elegir copia de recuperación autorizada|Escolher cópia de recuperação autorizada','Known checkpoint + integrity|Punto conocido + integridad|Ponto conhecido + integridade'),
 n('fence','fence','Isolate test traffic and writes|Aislar tráfico y escrituras de prueba|Isolar tráfego e gravações de teste','No production side effects|Sin efectos sobre producción|Sem efeitos sobre produção'),
 n('restore','restore','Restore into an isolated target|Restaurar en destino aislado|Restaurar em destino isolado','Validate access and dependencies|Validar acceso y dependencias|Validar acesso e dependências'),
 n('probe','probe','Run semantic recovery checks|Ejecutar pruebas de recuperación|Executar testes de recuperação','Data consistency and user journey|Consistencia y recorrido de usuario|Consistência e jornada do usuário'),
 n('measure','check','Measure elapsed time and data gap|Medir tiempo y brecha de datos|Medir tempo e lacuna de dados','Compare actual results to targets|Comparar resultados con objetivos|Comparar resultados com objetivos'),
 n('timeline','timeline','Record exercise evidence|Registrar evidencia del ejercicio|Registrar evidência do exercício','Start, ready time and checkpoint|Inicio, disponibilidad y punto|Início, disponibilidade e ponto'),
 n('review','postmortem','Track unmet recovery objectives|Seguir objetivos no alcanzados|Acompanhar objetivos não atingidos','Owner, remediation and next exercise|Responsable, corrección y nuevo ensayo|Responsável, correção e novo ensaio')],
 'targets>measure:control backup>restore:recover fence>restore:control restore>probe:request probe>measure:response measure>timeline:write timeline>review:correlate',
 'A successful backup job does not demonstrate recoverability. Measure time and recovered data against explicit objectives in an isolated exercise. Passing an exercise does not authorize live failover.|Un respaldo exitoso no demuestra recuperación. Mide tiempo y datos recuperados contra objetivos explícitos en un ejercicio aislado. Aprobar el ejercicio no autoriza conmutación en producción.|Um backup bem-sucedido não demonstra recuperação. Meça tempo e dados recuperados contra objetivos explícitos em exercício isolado. Aprovar o exercício não autoriza failover em produção.',
 [(1,'recovery-scope','isolated','Isolated recovery environment|Entorno de recuperación aislado|Ambiente de recuperação isolado')])

add('retention-governance','response','Govern telemetry access and expiry|Gobernar acceso y vencimiento de telemetría|Governar acesso e expiração da telemetria',[
 n('policy','retention','Define purpose and retention horizon|Definir propósito y plazo de retención|Definir finalidade e prazo de retenção','Separate policies by signal|Políticas separadas por señal|Políticas separadas por sinal'),
 n('minimize','redactor','Collect only necessary attributes|Recolectar solo atributos necesarios|Coletar apenas atributos necessários','Hashing is not guaranteed anonymity|Hash no garantiza anonimato|Hash não garante anonimato'),
 n('store','log-store','Keep scoped operational evidence|Conservar evidencia operativa acotada|Manter evidência operacional limitada','Encryption and access boundaries|Cifrado y límites de acceso|Criptografia e limites de acesso'),
 n('query','query','Apply least-privilege queries|Aplicar consultas con privilegio mínimo|Aplicar consultas com privilégio mínimo','Tenant, purpose and time scope|Cliente, propósito y período|Cliente, finalidade e período'),
 n('hold','hold','Check authorized retention holds|Comprobar bloqueos autorizados|Verificar bloqueios autorizados','Review owner and expiration|Responsable de revisión y vencimiento|Responsável pela revisão e expiração'),
 n('expire','deletion','Verify eligible expiry completion|Verificar vencimiento elegible|Verificar expiração elegível','Copies, indexes and cache scope|Ámbito de copias, índices y caché|Escopo de cópias, índices e cache'),
 n('audit','audit','Audit access and lifecycle actions|Auditar acceso y ciclo de vida|Auditar acesso e ciclo de vida','Minimal durable evidence|Evidencia durable mínima|Evidência durável mínima'),
 n('review','postmortem','Review retention exceptions|Revisar excepciones de retención|Revisar exceções de retenção','Bounded exceptions, no silent forever|Excepciones acotadas, no indefinidas|Exceções limitadas, não indefinidas')],
 'policy>minimize:control minimize>store:write query>store:query query>audit:write policy>expire:control hold>expire:control expire>store:control expire>audit:write audit>review:correlate',
 'Telemetry minimization, retention and access are separate controls. Verify expiry across declared copies and honor approved holds; an expired query window alone does not prove physical deletion.|Minimización, retención y acceso son controles separados. Verifica vencimiento en copias declaradas y respeta bloqueos aprobados; una ventana de consulta vencida no prueba eliminación física.|Minimização, retenção e acesso são controles separados. Verifique expiração nas cópias declaradas e respeite bloqueios aprovados; uma janela de consulta expirada não prova exclusão física.')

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
        g.edge(f'flow-{index}',source,target,kind,label,points=points,extra=extra)
    note(g,slug,y)



BUILDERS={slug:partial(build,slug) for slug in SCENARIOS}
