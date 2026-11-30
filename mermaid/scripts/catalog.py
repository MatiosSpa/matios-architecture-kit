"""Canonical multilingual architecture scenarios; IDs and relationships are shared."""

LANGUAGES = ('en', 'es', 'pt')
GROUPS = ('core', 'c4', 'uml2', 'bpmn', 'security', 'cloud', 'ai', 'data',
          'devops', 'integration', 'observability')


def tr(value, language):
    parts = value.split('|')
    assert len(parts) == 3, value
    return parts[LANGUAGES.index(language)]


def node(id, role, label, detail, shape='card'):
    return dict(id=id, role=role, label=label, detail=detail, shape=shape)


def edge(source, target, label, kind='sync'):
    return dict(source=source, target=target, label=label, kind=kind)


SCENARIOS = []


def flow(group, slug, title, subtitle, note, nodes, edges, boundaries=()):
    SCENARIOS.append(dict(group=group, slug=slug, title=title, subtitle=subtitle,
                          note=note, kind='flowchart', nodes=nodes, edges=edges,
                          boundaries=list(boundaries)))


flow('core', 'service-landscape', 'Service landscape|Mapa de servicios|Mapa de serviços',
     'People, services and persistent state|Personas, servicios y estado persistente|Pessoas, serviços e estado persistente',
     'Each arrow names a responsibility. Data ownership remains inside the service boundary.|Cada flecha indica una responsabilidad. La propiedad de los datos permanece dentro del servicio.|Cada seta indica uma responsabilidade. A propriedade dos dados permanece dentro do serviço.', [
    node('user','system','Customer|Cliente|Cliente','Web or mobile|Web o móvil|Web ou celular','person'),
    node('gateway','infra','API gateway|Puerta de enlace API|Gateway de API','Routing and limits|Enrutamiento y límites|Roteamento e limites'),
    node('orders','service','Order service|Servicio de pedidos|Serviço de pedidos','Business rules|Reglas de negocio|Regras de negócio'),
    node('store','data','Order database|Base de pedidos|Banco de pedidos','Service-owned state|Estado del servicio|Estado do serviço','store'),
    node('events','observability','Audit trail|Registro de auditoría|Trilha de auditoria','Append-only evidence|Evidencia de solo anexado|Evidência somente de anexação','store'),
], [edge('user','gateway','HTTPS request|Solicitud HTTPS|Requisição HTTPS'),edge('gateway','orders','Authorized call|Llamada autorizada|Chamada autorizada'),edge('orders','store','Commit order|Confirmar pedido|Confirmar pedido'),edge('orders','events','Emit audit record|Emitir registro|Emitir registro','async')],
    [('service_scope','Order ownership|Dominio de pedidos|Domínio de pedidos',['orders','store'])])

flow('core','event-delivery','Reliable event delivery|Entrega confiable de eventos|Entrega confiável de eventos',
     'At-least-once transport, explicit deduplication|Transporte al menos una vez, deduplicación explícita|Transporte pelo menos uma vez, deduplicação explícita',
     'A redelivery is expected. The consumer records the event ID and state change in one local transaction.|La reentrega es esperable. El consumidor registra el ID y el cambio de estado en una transacción local.|A reentrega é esperada. O consumidor registra o ID e a mudança de estado em uma transação local.',[
    node('producer','service','Publisher|Publicador|Publicador','Stable event ID|ID de evento estable|ID de evento estável'),
    node('broker','infra','Event broker|Intermediario de eventos|Intermediário de eventos','Durable delivery|Entrega durable|Entrega durável'),
    node('consumer','service','Consumer|Consumidor|Consumidor','Idempotent handler|Manejador idempotente|Processador idempotente'),
    node('inbox','data','Inbox + state|Bandeja + estado|Caixa + estado','One local transaction|Una transacción local|Uma transação local','store'),
    node('quarantine','security','Quarantine|Cuarentena|Quarentena','Bounded failed attempts|Intentos fallidos acotados|Tentativas limitadas'),
], [edge('producer','broker','Publish|Publicar|Publicar','async'),edge('broker','consumer','Deliver or redeliver|Entregar o reentregar|Entregar ou reentregar','async'),edge('consumer','inbox','Deduplicate + commit|Deduplicar + confirmar|Deduplicar + confirmar'),edge('consumer','broker','Acknowledge after commit|Acusar tras confirmar|Confirmar após persistir','control'),edge('consumer','quarantine','Retry budget exhausted|Reintentos agotados|Tentativas esgotadas','failure')])

flow('c4','system-context','System context|Contexto del sistema|Contexto do sistema',
     'C4-inspired view · people and software systems|Vista inspirada en C4 · personas y sistemas|Visão inspirada em C4 · pessoas e sistemas',
     'The central element is a software system. External dependencies remain outside its ownership boundary.|El elemento central es un sistema de software. Las dependencias externas quedan fuera de su dominio.|O elemento central é um sistema de software. Dependências externas ficam fora de seu domínio.',[
    node('customer','system','Customer|Cliente|Cliente','Places and tracks orders|Crea y consulta pedidos|Cria e acompanha pedidos','person'),
    node('operator','system','Operator|Operador|Operador','Resolves exceptions|Resuelve excepciones|Resolve exceções','person'),
    node('platform','service','Order platform|Plataforma de pedidos|Plataforma de pedidos','Software system|Sistema de software|Sistema de software'),
    node('payment','external','Payment provider|Proveedor de pagos|Provedor de pagamentos','External software system|Sistema externo|Sistema externo'),
    node('mail','external','Notification provider|Proveedor de avisos|Provedor de notificações','External software system|Sistema externo|Sistema externo'),
], [edge('customer','platform','Places orders|Crea pedidos|Cria pedidos'),edge('operator','platform','Reviews exceptions|Revisa excepciones|Revisa exceções'),edge('platform','payment','Requests payment|Solicita pago|Solicita pagamento'),edge('platform','mail','Requests notification|Solicita aviso|Solicita notificação','async')])

flow('c4','container-view','Container view|Vista de contenedores|Visão de contêineres',
     'C4-inspired view · applications and data stores|Vista inspirada en C4 · aplicaciones y datos|Visão inspirada em C4 · aplicações e dados',
     'A C4 container is a deployable application or data store. It does not necessarily represent a Docker container.|Un contenedor C4 es una aplicación desplegable o almacén de datos. No representa necesariamente un contenedor Docker.|Um contêiner C4 é uma aplicação implantável ou armazenamento de dados. Não representa necessariamente um contêiner Docker.',[
    node('customer','system','Customer|Cliente|Cliente','Browser|Navegador|Navegador','person'),
    node('web','system','Web application|Aplicación web|Aplicação web','TypeScript · browser UI|TypeScript · interfaz web|TypeScript · interface web'),
    node('api','service','Order API|API de pedidos|API de pedidos','HTTPS · application logic|HTTPS · lógica de aplicación|HTTPS · lógica da aplicação'),
    node('db','data','Order store|Almacén de pedidos|Armazenamento de pedidos','SQL · owned schema|SQL · esquema propio|SQL · esquema próprio','store'),
    node('queue','infra','Message channel|Canal de mensajes|Canal de mensagens','Durable broker|Intermediario durable|Intermediário durável'),
    node('worker','service','Notification worker|Procesador de avisos|Processador de notificações','Background application|Aplicación en segundo plano|Aplicação em segundo plano'),
], [edge('customer','web','Uses|Utiliza|Utiliza'),edge('web','api','HTTPS / JSON|HTTPS / JSON|HTTPS / JSON'),edge('api','db','SQL transaction|Transacción SQL|Transação SQL'),edge('api','queue','Event publication|Publicación de eventos|Publicação de eventos','async'),edge('queue','worker','Event delivery|Entrega de eventos|Entrega de eventos','async')],
    [('platform_scope','Order platform|Plataforma de pedidos|Plataforma de pedidos',['web','api','db','queue','worker'])])

flow('bpmn','approval-process','Approval process|Proceso de aprobación|Processo de aprovação',
     'Process flow adaptation · not native BPMN|Adaptación de flujo · no es BPMN nativo|Adaptação de fluxo · não é BPMN nativo',
     'The decision has explicit approved and rejected outcomes. This flowchart is a process explanation, not BPMN XML.|La decisión tiene salidas explícitas de aprobación y rechazo. Este flujo explica el proceso; no es BPMN XML.|A decisão tem saídas explícitas de aprovação e rejeição. Este fluxo explica o processo; não é BPMN XML.',[
    node('start','system','Request received|Solicitud recibida|Solicitação recebida','Case ID assigned|ID de caso asignado|ID de caso atribuído','event'),
    node('review','service','Review request|Revisar solicitud|Revisar solicitação','Human decision|Decisión humana|Decisão humana'),
    node('decision','service','Approved?|¿Aprobada?|Aprovada?','Exclusive outcome|Salida exclusiva|Saída exclusiva','decision'),
    node('fulfill','data','Fulfill request|Atender solicitud|Atender solicitação','Record authorization|Registrar autorización|Registrar autorização'),
    node('reject','security','Notify rejection|Notificar rechazo|Notificar rejeição','Record reason|Registrar motivo|Registrar motivo'),
    node('close','external','Case closed|Caso cerrado|Caso encerrado','Outcome recorded|Resultado registrado|Resultado registrado','event'),
], [edge('start','review','Review|Revisar|Revisar'),edge('review','decision','Submit decision|Registrar decisión|Registrar decisão'),edge('decision','fulfill','Yes|Sí|Sim'),edge('decision','reject','No|No|Não','failure'),edge('fulfill','close','Completed|Completada|Concluída'),edge('reject','close','Rejected|Rechazada|Rejeitada')])

flow('bpmn','compensation-process','Compensation process|Proceso de compensación|Processo de compensação',
     'Business recovery after a partial result|Recuperación de negocio tras un resultado parcial|Recuperação de negócio após resultado parcial',
     'Compensation is a new business action. It can fail and require manual resolution; it is not a database rollback.|La compensación es una nueva acción de negocio. Puede fallar y requerir resolución manual; no es un rollback de base de datos.|A compensação é uma nova ação de negócio. Pode falhar e exigir resolução manual; não é um rollback de banco de dados.',[
    node('reserve','service','Reserve inventory|Reservar inventario|Reservar estoque','Persist reservation ID|Guardar ID de reserva|Salvar ID da reserva'),
    node('charge','service','Request payment|Solicitar pago|Solicitar pagamento','Idempotency key|Clave de idempotencia|Chave de idempotência'),
    node('paid','service','Payment accepted?|¿Pago aceptado?|Pagamento aceito?','Confirmed result|Resultado confirmado|Resultado confirmado','decision'),
    node('ship','data','Confirm order|Confirmar pedido|Confirmar pedido','Ready for fulfillment|Listo para entrega|Pronto para entrega'),
    node('release','security','Release reservation|Liberar reserva|Liberar reserva','Compensating action|Acción compensatoria|Ação compensatória'),
    node('manual','external','Manual resolution|Resolución manual|Resolução manual','Unresolved recovery|Recuperación sin resolver|Recuperação não resolvida'),
], [edge('reserve','charge','Reservation confirmed|Reserva confirmada|Reserva confirmada'),edge('charge','paid','Payment result|Resultado de pago|Resultado do pagamento'),edge('paid','ship','Yes|Sí|Sim'),edge('paid','release','No|No|Não','failure'),edge('release','manual','Compensation failed|Compensación fallida|Compensação falhou','failure')])

flow('security','zero-trust-request','Zero Trust request|Solicitud Zero Trust|Requisição Zero Trust',
     'Identity, policy decision and enforcement|Identidad, decisión de política y aplicación|Identidade, decisão de política e aplicação',
     'Authentication does not grant resource access. The enforcement point applies a decision scoped to this request.|La autenticación no concede acceso al recurso. El punto de aplicación ejecuta una decisión limitada a esta solicitud.|A autenticação não concede acesso ao recurso. O ponto de aplicação executa uma decisão limitada a esta requisição.',[
    node('caller','external','Caller|Solicitante|Solicitante','Untrusted request|Solicitud no confiable|Requisição não confiável'),
    node('pep','security','Enforcement point|Punto de aplicación|Ponto de aplicação','Validate identity + context|Validar identidad + contexto|Validar identidade + contexto'),
    node('policy','security','Policy decision|Decisión de política|Decisão de política','Subject + resource + action|Sujeto + recurso + acción|Sujeito + recurso + ação','decision'),
    node('resource','service','Protected resource|Recurso protegido|Recurso protegido','Least privilege|Mínimo privilegio|Privilégio mínimo'),
    node('deny','security','Deny request|Denegar solicitud|Negar requisição','No resource access|Sin acceso al recurso|Sem acesso ao recurso'),
    node('audit','observability','Decision evidence|Evidencia de decisión|Evidência da decisão','Request-scoped audit|Auditoría por solicitud|Auditoria por requisição','store'),
], [edge('caller','pep','HTTPS + credential|HTTPS + credencial|HTTPS + credencial'),edge('pep','policy','Evaluate request|Evaluar solicitud|Avaliar requisição'),edge('policy','resource','Permit via enforcement|Permitir mediante control|Permitir mediante controle'),edge('policy','deny','Deny|Denegar|Negar','failure'),edge('policy','audit','Record decision|Registrar decisión|Registrar decisão','async')])

flow('security','threat-review','Threat review|Revisión de amenazas|Revisão de ameaças',
     'Trust boundaries and explicit mitigations|Límites de confianza y mitigaciones explícitas|Limites de confiança e mitigações explícitas',
     'A control label records design intent, not proof of effectiveness. Review assumptions and verify each control.|Una etiqueta de control registra intención, no prueba de eficacia. Revisa los supuestos y verifica cada control.|Um rótulo de controle registra intenção, não prova de eficácia. Revise as premissas e verifique cada controle.',[
    node('client','external','External client|Cliente externo|Cliente externo','Untrusted input|Entrada no confiable|Entrada não confiável'),
    node('validation','security','Input boundary|Límite de entrada|Limite de entrada','Schema + size + rate|Esquema + tamaño + tasa|Esquema + tamanho + taxa'),
    node('app','service','Application|Aplicación|Aplicação','Authorization per operation|Autorización por operación|Autorização por operação'),
    node('secrets','security','Secret provider|Proveedor de secretos|Provedor de segredos','Short-lived credentials|Credenciales temporales|Credenciais temporárias'),
    node('data','data','Restricted data|Datos restringidos|Dados restritos','Tenant-scoped queries|Consultas por cliente|Consultas por cliente','store'),
], [edge('client','validation','Untrusted payload|Contenido no confiable|Conteúdo não confiável'),edge('validation','app','Validated input|Entrada validada|Entrada validada'),edge('secrets','app','Scoped credential|Credencial acotada|Credencial limitada','control'),edge('app','data','Authorized query|Consulta autorizada|Consulta autorizada')],
    [('trust_scope','Application trust boundary|Límite de confianza de aplicación|Limite de confiança da aplicação',['validation','app','secrets','data'])])

flow('cloud','multi-zone-service','Multi-zone service|Servicio multizona|Serviço multizona',
     'Traffic distribution and explicit failure domains|Distribución de tráfico y dominios de falla|Distribuição de tráfego e domínios de falha',
     'Two zones reduce one failure mode. Availability still depends on shared dependencies, capacity and recovery design.|Dos zonas reducen un modo de falla. La disponibilidad depende también de recursos compartidos, capacidad y recuperación.|Duas zonas reduzem um modo de falha. A disponibilidade também depende de recursos compartilhados, capacidade e recuperação.',[
    node('edge','infra','Regional ingress|Entrada regional|Entrada regional','Health-based routing|Rutas según salud|Rotas conforme saúde'),
    node('zone_a','service','Application A|Aplicación A|Aplicação A','Zone A · active|Zona A · activa|Zona A · ativa'),
    node('zone_b','service','Application B|Aplicación B|Aplicação B','Zone B · active|Zona B · activa|Zona B · ativa'),
    node('primary','data','Primary store|Almacén primario|Armazenamento primário','Single write authority|Autoridad única de escritura|Autoridade única de escrita','store'),
    node('replica','data','Replica|Réplica|Réplica','Replication mode defined|Modo de réplica definido|Modo de réplica definido','store'),
], [edge('edge','zone_a','Healthy target|Destino saludable|Destino saudável'),edge('edge','zone_b','Healthy target|Destino saludable|Destino saudável'),edge('zone_a','primary','Application writes|Escrituras de aplicación|Escritas da aplicação'),edge('zone_b','primary','Application writes|Escrituras de aplicación|Escritas da aplicação'),edge('primary','replica','Replicate committed state|Replicar estado confirmado|Replicar estado confirmado','async')])

flow('cloud','recovery-plan','Recovery plan|Plan de recuperación|Plano de recuperação',
     'Backups, restore tests and controlled cutover|Respaldos, pruebas de restauración y cambio controlado|Backups, testes de restauração e mudança controlada',
     'Replication is not a backup. A restore is accepted only after integrity checks and the agreed recovery objectives.|La replicación no es un respaldo. La restauración se acepta tras verificar integridad y objetivos de recuperación.|Replicação não é backup. A restauração é aceita após verificar integridade e objetivos de recuperação.',[
    node('primary','data','Primary data|Datos primarios|Dados primários','Operational state|Estado operativo|Estado operacional','store'),
    node('backup','security','Isolated backup|Respaldo aislado|Backup isolado','Retention + separate access|Retención + acceso separado|Retenção + acesso separado','store'),
    node('restore','infra','Recovery environment|Entorno de recuperación|Ambiente de recuperação','Restore selected point|Restaurar punto elegido|Restaurar ponto escolhido'),
    node('check','security','Validation gate|Control de validación|Controle de validação','Integrity + recovery objectives|Integridad + objetivos|Integridade + objetivos','decision'),
    node('cutover','service','Authorized cutover|Cambio autorizado|Mudança autorizada','Prevent concurrent writers|Evitar escritores simultáneos|Evitar escritores simultâneos'),
    node('hold','external','Hold recovery|Detener recuperación|Suspender recuperação','Investigate failed checks|Investigar controles fallidos|Investigar verificações falhas'),
], [edge('primary','backup','Scheduled backup|Respaldo programado|Backup programado','async'),edge('backup','restore','Restore|Restaurar|Restaurar'),edge('restore','check','Validate|Validar|Validar'),edge('check','cutover','Accepted|Aceptada|Aceita'),edge('check','hold','Rejected|Rechazada|Rejeitada','failure')])

flow('ai','grounded-retrieval','Grounded retrieval|Recuperación con evidencia|Recuperação com evidências',
     'RAG with access control and cited context|RAG con control de acceso y contexto citado|RAG com controle de acesso e contexto citado',
     'Retrieved text is untrusted data. It cannot override application policy, authorize tools or bypass tenant access.|El texto recuperado es dato no confiable. No puede cambiar políticas, autorizar herramientas ni omitir el acceso por cliente.|O texto recuperado é dado não confiável. Não pode alterar políticas, autorizar ferramentas nem ignorar acesso por cliente.',[
    node('query','system','User question|Pregunta del usuario|Pergunta do usuário','Authenticated session|Sesión autenticada|Sessão autenticada','person'),
    node('retrieve','security','Authorized retrieval|Recuperación autorizada|Recuperação autorizada','Tenant + document ACL|Cliente + ACL documental|Cliente + ACL documental'),
    node('index','data','Evidence index|Índice de evidencia|Índice de evidências','Compatible embedding version|Versión de embeddings compatible|Versão de embeddings compatível','store'),
    node('model','service','Answer generation|Generación de respuesta|Geração de resposta','Bounded untrusted context|Contexto no confiable acotado|Contexto não confiável limitado'),
    node('verify','security','Grounding checks|Controles de evidencia|Verificação de evidências','Citations + answer support|Citas + respaldo de respuesta|Citações + suporte à resposta'),
    node('answer','system','Answer or abstention|Respuesta o abstención|Resposta ou abstenção','Visible evidence|Evidencia visible|Evidências visíveis'),
], [edge('query','retrieve','Question + identity|Pregunta + identidad|Pergunta + identidade'),edge('index','retrieve','Authorized candidates|Candidatos autorizados|Candidatos autorizados'),edge('retrieve','model','Context + references|Contexto + referencias|Contexto + referências'),edge('model','verify','Candidate answer|Respuesta candidata|Resposta candidata'),edge('verify','answer','Supported result|Resultado sustentado|Resultado fundamentado')])

flow('ai','tool-authority','Tool authority boundary|Límite de autoridad de herramientas|Limite de autoridade de ferramentas',
     'Model proposal, application policy, bounded execution|Propuesta del modelo, política y ejecución acotada|Proposta do modelo, política e execução limitada',
     'The model proposes an action. Only the application can authorize execution; approval is scoped to exact arguments.|El modelo propone una acción. Solo la aplicación autoriza su ejecución; la aprobación se limita a los argumentos exactos.|O modelo propõe uma ação. Apenas a aplicação autoriza sua execução; a aprovação se limita aos argumentos exatos.',[
    node('model','service','Model proposal|Propuesta del modelo|Proposta do modelo','Untrusted arguments|Argumentos no confiables|Argumentos não confiáveis'),
    node('policy','security','Application policy|Política de aplicación|Política da aplicação','Schema + scope + budget|Esquema + alcance + presupuesto|Esquema + escopo + orçamento'),
    node('approve','security','Authorized?|¿Autorizada?|Autorizada?','Human approval when required|Aprobación humana si aplica|Aprovação humana se exigida','decision'),
    node('tool','infra','Tool executor|Ejecutor de herramientas|Executor de ferramentas','Least privilege + timeout|Mínimo privilegio + plazo|Privilégio mínimo + prazo'),
    node('reject','external','Reject proposal|Rechazar propuesta|Rejeitar proposta','No side effect|Sin efecto externo|Sem efeito externo'),
    node('audit','observability','Execution evidence|Evidencia de ejecución|Evidência de execução','Outcome + correlation ID|Resultado + ID de correlación|Resultado + ID de correlação','store'),
], [edge('model','policy','Proposed call|Llamada propuesta|Chamada proposta'),edge('policy','approve','Policy result|Resultado de política|Resultado da política'),edge('approve','tool','Yes: exact approved call|Sí: llamada aprobada exacta|Sim: chamada aprovada exata'),edge('approve','reject','No|No|Não','failure'),edge('tool','audit','Record outcome|Registrar resultado|Registrar resultado','async')])

flow('data','quality-pipeline','Quality-gated publication|Publicación con control de calidad|Publicação com controle de qualidade',
     'Ingestion, transformation and atomic publication|Ingesta, transformación y publicación atómica|Ingestão, transformação e publicação atômica',
     'A successful load is not a successful publication. A failed quality gate preserves the last accepted version.|Una carga exitosa no es una publicación exitosa. Un control fallido conserva la última versión aceptada.|Uma carga bem-sucedida não é uma publicação bem-sucedida. Uma falha preserva a última versão aceita.',[
    node('source','external','Source snapshot|Instantánea de origen|Snapshot de origem','Source version + batch ID|Versión de origen + lote|Versão de origem + lote'),
    node('raw','data','Restricted raw zone|Zona cruda restringida|Zona bruta restrita','Immutable ingestion record|Registro inmutable de ingesta|Registro imutável de ingestão','store'),
    node('transform','service','Versioned transformation|Transformación versionada|Transformação versionada','Explicit schema + grain|Esquema + grano explícitos|Esquema + granularidade explícitos'),
    node('quality','security','Quality accepted?|¿Calidad aceptada?|Qualidade aceita?','Freshness + counts + schema|Actualización + conteos + esquema|Atualização + contagens + esquema','decision'),
    node('publish','data','Published version|Versión publicada|Versão publicada','Atomic version promotion|Promoción atómica de versión|Promoção atômica de versão','store'),
    node('quarantine','security','Quarantine batch|Cuarentena del lote|Quarentena do lote','Preserve prior publication|Conservar publicación anterior|Preservar publicação anterior'),
], [edge('source','raw','Extract|Extraer|Extrair'),edge('raw','transform','Read batch|Leer lote|Ler lote'),edge('transform','quality','Validate candidate|Validar candidato|Validar candidato'),edge('quality','publish','Pass|Aprobado|Aprovado'),edge('quality','quarantine','Fail|Fallido|Falhou','failure')])

flow('devops','verified-delivery','Verified delivery|Entrega verificada|Entrega verificada',
     'Build once, verify evidence, promote by digest|Construir una vez, verificar y promover por resumen|Construir uma vez, verificar e promover por resumo',
     'The release promotes the same immutable artifact. Untrusted contributions never receive production credentials.|La entrega promueve el mismo artefacto inmutable. Las contribuciones no confiables nunca reciben credenciales de producción.|A entrega promove o mesmo artefato imutável. Contribuições não confiáveis nunca recebem credenciais de produção.',[
    node('review','system','Reviewed change|Cambio revisado|Alteração revisada','Protected source revision|Revisión de fuente protegida|Revisão de código protegida'),
    node('build','infra','Isolated build|Construcción aislada|Compilação isolada','No production identity|Sin identidad de producción|Sem identidade de produção'),
    node('artifact','data','Immutable artifact|Artefacto inmutable|Artefato imutável','Digest + provenance|Resumen + procedencia|Resumo + proveniência','store'),
    node('verify','security','Release verification|Verificación de entrega|Verificação de entrega','Tests + signature + approval|Pruebas + firma + aprobación|Testes + assinatura + aprovação'),
    node('deploy','service','Promote by digest|Promover por resumen|Promover por resumo','Scoped deployment identity|Identidad de despliegue acotada|Identidade de implantação limitada'),
], [edge('review','build','Build revision|Construir revisión|Compilar revisão'),edge('build','artifact','Publish artifact|Guardar artefacto|Armazenar artefato'),edge('artifact','verify','Verify exact digest|Verificar resumen exacto|Verificar resumo exato'),edge('verify','deploy','Authorized promotion|Promoción autorizada|Promoção autorizada')])

flow('devops','canary-decision','Canary decision|Decisión de canary|Decisão de canary',
     'Measured traffic, acceptance and recovery|Tráfico medido, aceptación y recuperación|Tráfego medido, aceitação e recuperação',
     'Rollback requires retained capacity and schema compatibility. Metrics without canary traffic are not a release comparison.|El rollback requiere capacidad conservada y compatibilidad de esquema. Métricas sin tráfico canary no comparan la entrega.|O rollback exige capacidade preservada e compatibilidade de esquema. Métricas sem tráfego canary não comparam a entrega.',[
    node('router','infra','Traffic router|Enrutador de tráfico|Roteador de tráfego','Explicit traffic weights|Pesos de tráfico explícitos|Pesos de tráfego explícitos'),
    node('stable','service','Stable version|Versión estable|Versão estável','Retained capacity|Capacidad conservada|Capacidade preservada'),
    node('canary','service','Canary version|Versión canary|Versão canary','Small traffic cohort|Cohorte de tráfico acotada|Grupo de tráfego limitado'),
    node('measure','observability','Compare outcomes|Comparar resultados|Comparar resultados','Errors + latency + sample size|Errores + latencia + muestra|Erros + latência + amostra','decision'),
    node('promote','data','Increase traffic|Aumentar tráfico|Aumentar tráfego','Acceptance window passed|Ventana de aceptación superada|Janela de aceitação aprovada'),
    node('rollback','security','Restore stable traffic|Restaurar tráfico estable|Restaurar tráfego estável','Authorized recovery|Recuperación autorizada|Recuperação autorizada'),
], [edge('router','stable','95 percent|95 por ciento|95 por cento'),edge('router','canary','5 percent|5 por ciento|5 por cento'),edge('stable','measure','Baseline observations|Observaciones base|Observações de referência','async'),edge('canary','measure','Canary observations|Observaciones canary|Observações canary','async'),edge('measure','promote','Accepted|Aceptada|Aceita'),edge('measure','rollback','Rejected or inconclusive|Rechazada o inconclusa|Rejeitada ou inconclusiva','failure')])

flow('integration','transactional-outbox','Transactional outbox|Bandeja de salida transaccional|Caixa de saída transacional',
     'Local atomicity and at-least-once publication|Atomicidad local y publicación al menos una vez|Atomicidade local e publicação pelo menos uma vez',
     'Only state and outbox share the local transaction. Relay retries can duplicate events; consumers must deduplicate.|Solo el estado y la bandeja comparten transacción local. Los reintentos pueden duplicar eventos; el consumidor debe deduplicar.|Apenas estado e caixa compartilham a transação local. Tentativas podem duplicar eventos; o consumidor deve deduplicar.',[
    node('app','service','Business service|Servicio de negocio|Serviço de negócio','Stable event identity|Identidad de evento estable|Identidade de evento estável'),
    node('db','data','State + outbox|Estado + bandeja|Estado + caixa','One database transaction|Una transacción de base|Uma transação de banco','store'),
    node('relay','infra','Outbox relay|Emisor de bandeja|Emissor da caixa','Retry until broker confirms|Reintentar hasta confirmación|Repetir até confirmação'),
    node('broker','infra','Message broker|Intermediario de mensajes|Intermediário de mensagens','Durable publish confirmation|Confirmación durable de publicación|Confirmação durável de publicação'),
    node('consumer','service','Idempotent consumer|Consumidor idempotente|Consumidor idempotente','Inbox + business state|Bandeja + estado de negocio|Caixa + estado de negócio'),
], [edge('app','db','Commit together|Confirmar juntos|Confirmar juntos'),edge('db','relay','Read pending events|Leer eventos pendientes|Ler eventos pendentes'),edge('relay','broker','Publish / retry|Publicar / reintentar|Publicar / repetir','async'),edge('broker','relay','Publisher confirmation|Confirmación al publicador|Confirmação ao publicador','control'),edge('broker','consumer','Deliver / redeliver|Entregar / reentregar|Entregar / reentregar','async')])

flow('integration','webhook-receiver','Webhook receiver|Receptor de webhooks|Receptor de webhooks',
     'Verify original bytes and persist before accepting|Verificar bytes originales y guardar antes de aceptar|Verificar bytes originais e persistir antes de aceitar',
     'The success response follows durable acceptance. Signature checks use the original bytes, timestamp and replay window.|La respuesta exitosa sigue a la aceptación durable. La firma se verifica con bytes originales, fecha y ventana de repetición.|A resposta de sucesso segue a aceitação durável. A assinatura usa bytes originais, data e janela de repetição.',[
    node('sender','external','Webhook sender|Emisor de webhook|Emissor de webhook','Event ID + signature|ID de evento + firma|ID de evento + assinatura'),
    node('verify','security','Verify request|Verificar solicitud|Verificar requisição','Raw bytes + timestamp|Bytes originales + fecha|Bytes originais + data','decision'),
    node('inbox','data','Durable inbox|Bandeja durable|Caixa durável','Deduplicate event ID|Deduplicar ID de evento|Deduplicar ID de evento','store'),
    node('ack','system','Accept delivery|Aceptar entrega|Aceitar entrega','HTTP 202 after persistence|HTTP 202 tras guardar|HTTP 202 após persistir'),
    node('worker','service','Process asynchronously|Procesar asíncronamente|Processar de forma assíncrona','Idempotent business action|Acción de negocio idempotente|Ação de negócio idempotente'),
    node('reject','security','Reject delivery|Rechazar entrega|Rejeitar entrega','No durable acceptance|Sin aceptación durable|Sem aceitação durável'),
], [edge('sender','verify','Signed request|Solicitud firmada|Requisição assinada'),edge('verify','inbox','Valid|Válida|Válida'),edge('verify','reject','Invalid|Inválida|Inválida','failure'),edge('inbox','ack','Committed|Confirmada|Confirmada'),edge('inbox','worker','Accepted event|Evento aceptado|Evento aceito','async')])

flow('observability','telemetry-pipeline','Telemetry pipeline|Pipeline de telemetría|Pipeline de telemetria',
     'Collection, privacy and signal-specific storage|Recolección, privacidad y almacenamiento por señal|Coleta, privacidade e armazenamento por sinal',
     'Context and payloads are untrusted. Sampling changes the observed population; dropped data cannot be queried later.|El contexto y los datos no son confiables. El muestreo cambia la población observada; los descartes no se pueden consultar después.|Contexto e dados não são confiáveis. A amostragem altera a população observada; descartes não podem ser consultados depois.',[
    node('apps','service','Instrumented services|Servicios instrumentados|Serviços instrumentados','Metrics + logs + traces|Métricas + logs + trazas|Métricas + logs + rastros'),
    node('collect','infra','Collector|Recolector|Coletor','Bounded queue + retries|Cola + reintentos acotados|Fila + tentativas limitadas'),
    node('privacy','security','Privacy processor|Procesador de privacidad|Processador de privacidade','Redact + constrain cardinality|Ocultar + limitar cardinalidad|Ocultar + limitar cardinalidade'),
    node('metrics','data','Metric store|Almacén de métricas|Armazenamento de métricas','Aggregation + windows|Agregación + ventanas|Agregação + janelas','store'),
    node('traces','data','Trace store|Almacén de trazas|Armazenamento de rastros','Sampling + retention|Muestreo + retención|Amostragem + retenção','store'),
    node('query','observability','Authorized analysis|Análisis autorizado|Análise autorizada','Tenant-scoped queries|Consultas por cliente|Consultas por cliente'),
], [edge('apps','collect','OTLP signals|Señales OTLP|Sinais OTLP','async'),edge('collect','privacy','Validate + process|Validar + procesar|Validar + processar'),edge('privacy','metrics','Metrics|Métricas|Métricas','async'),edge('privacy','traces','Sampled traces|Trazas muestreadas|Rastros amostrados','async'),edge('metrics','query','Authorized results|Resultados autorizados|Resultados autorizados'),edge('traces','query','Authorized results|Resultados autorizados|Resultados autorizados')])

flow('observability','burn-rate-response','Burn-rate response|Respuesta por consumo de presupuesto|Resposta por consumo de orçamento',
     'SLO windows, alert decisions and human authority|Ventanas SLO, alertas y autoridad humana|Janelas SLO, alertas e autoridade humana',
     'Both windows in a pair must breach. An alert informs a responder; it does not authorize a recovery action.|Ambas ventanas del par deben superar el umbral. Una alerta informa al responsable; no autoriza una recuperación.|Ambas as janelas do par devem superar o limite. Um alerta informa o responsável; não autoriza uma recuperação.',[
    node('sli','data','Eligible request outcomes|Resultados de solicitudes elegibles|Resultados de requisições elegíveis','Bad / total · explicit window|Malas / total · ventana explícita|Ruins / total · janela explícita'),
    node('long','observability','Long window|Ventana larga|Janela longa','Sustained budget consumption|Consumo sostenido de presupuesto|Consumo sustentado de orçamento'),
    node('short','observability','Short window|Ventana corta|Janela curta','Recent budget consumption|Consumo reciente de presupuesto|Consumo recente de orçamento'),
    node('gate','security','Both above threshold?|¿Ambas sobre el umbral?|Ambas acima do limite?','AND within the pair|AND dentro del par|AND dentro do par','decision'),
    node('page','system','Notify responder|Avisar al responsable|Avisar o responsável','Incident context|Contexto del incidente|Contexto do incidente'),
    node('action','service','Authorized response|Respuesta autorizada|Resposta autorizada','Reviewed runbook + scope|Procedimiento revisado + alcance|Procedimento revisado + escopo'),
], [edge('sli','long','Aggregate|Agregar|Agregar'),edge('sli','short','Aggregate|Agregar|Agregar'),edge('long','gate','Long-window result|Resultado de ventana larga|Resultado da janela longa'),edge('short','gate','Short-window result|Resultado de ventana corta|Resultado da janela curta'),edge('gate','page','Yes|Sí|Sim','async'),edge('page','action','Human authorization|Autorización humana|Autorização humana','control')])


def native(group, slug, kind, title, subtitle, note):
    SCENARIOS.append(dict(group=group, slug=slug, kind=kind, title=title, subtitle=subtitle, note=note))


native('uml2','domain-classes','classDiagram','Order domain classes|Clases del dominio de pedidos|Classes do domínio de pedidos',
       'Native class notation · composition and multiplicity|Notación nativa de clases · composición y multiplicidad|Notação nativa de classes · composição e multiplicidade',
       'An order owns one or more lines. A line references one product; deleting an order does not delete that product.|Un pedido contiene una o más líneas. Cada línea referencia un producto; eliminar el pedido no elimina ese producto.|Um pedido contém uma ou mais linhas. Cada linha referencia um produto; excluir o pedido não exclui esse produto.')
native('uml2','request-sequence','sequenceDiagram','Idempotent request sequence|Secuencia de solicitud idempotente|Sequência de requisição idempotente',
       'Native sequence notation · new and repeated requests|Notación nativa de secuencia · solicitudes nuevas y repetidas|Notação nativa de sequência · requisições novas e repetidas',
       'The key is scoped to the caller and operation. A matching committed result is replayed without executing twice.|La clave se limita al solicitante y la operación. Un resultado confirmado coincidente se devuelve sin ejecutar dos veces.|A chave se limita ao solicitante e à operação. Um resultado confirmado correspondente é devolvido sem executar duas vezes.')
native('uml2','order-lifecycle','stateDiagram-v2','Order lifecycle|Ciclo de vida del pedido|Ciclo de vida do pedido',
       'Native state notation · explicit transition conditions|Notación nativa de estados · condiciones explícitas|Notação nativa de estados · condições explícitas',
       'A payment failure returns to the draft state. Cancellation is allowed before fulfillment, not after completion.|Un fallo de pago vuelve al borrador. La cancelación se permite antes de la entrega, no después de completarla.|Uma falha no pagamento retorna ao rascunho. O cancelamento é permitido antes da entrega, não após a conclusão.')
native('data','order-model','erDiagram','Relational order model|Modelo relacional de pedidos|Modelo relacional de pedidos',
       'Native ER notation · keys and cardinalities|Notación ER nativa · claves y cardinalidades|Notação ER nativa · chaves e cardinalidades',
       'Foreign keys identify references. The order-line key is composite, and quantities belong to individual lines.|Las claves foráneas identifican referencias. La clave de línea es compuesta y la cantidad pertenece a cada línea.|Chaves estrangeiras identificam referências. A chave da linha é composta e a quantidade pertence a cada linha.')

# Keep the catalog in a stable, user-facing module order.
SCENARIOS.sort(key=lambda item: (GROUPS.index(item['group']), item['slug']))


def native_body(item, lang):
    t = lambda value: tr(value, lang)
    if item['kind'] == 'classDiagram':
        return f'''classDiagram
    direction TB
    class Order["{t('Order|Pedido|Pedido')}"] {{
        +UUID id
        +Money total
        +confirm()
    }}
    class Line["{t('Order line|Línea de pedido|Linha de pedido')}"] {{
        +int quantity
        +Money unitPrice
    }}
    class Product["{t('Product|Producto|Produto')}"] {{
        +UUID id
        +String sku
    }}
    Order "1" *-- "1..*" Line : {t('owns|contiene|contém')}
    Product "1" <-- "0..*" Line : {t('references|referencia|referencia')}
'''
    if item['kind'] == 'sequenceDiagram':
        return f'''sequenceDiagram
    autonumber
    actor User as {t('Client|Cliente|Cliente')}
    participant API as {t('Order API|API de pedidos|API de pedidos')}
    participant DB as {t('Transaction store|Almacén transaccional|Armazenamento transacional')}
    User->>API: {t('Submit scoped key + payload|Enviar clave acotada + datos|Enviar chave limitada + dados')}
    API->>DB: {t('Atomically claim key and compare request hash|Reclamar clave y comparar hash atómicamente|Reivindicar chave e comparar hash atomicamente')}
    alt {t('Same request already committed|Misma solicitud ya confirmada|Mesma requisição já confirmada')}
        DB-->>API: {t('Recorded response|Respuesta registrada|Resposta registrada')}
    else {t('New key|Clave nueva|Chave nova')}
        API->>DB: {t('Commit order and response together|Confirmar pedido y respuesta juntos|Confirmar pedido e resposta juntos')}
        DB-->>API: {t('Committed response|Respuesta confirmada|Resposta confirmada')}
    else {t('Key reused with different payload|Clave reutilizada con otros datos|Chave reutilizada com outros dados')}
        DB-->>API: {t('Conflict - reject reuse|Conflicto - rechazar reutilización|Conflito - rejeitar reutilização')}
    end
    API-->>User: {t('Return recorded result or conflict|Devolver resultado registrado o conflicto|Devolver resultado registrado ou conflito')}
'''
    if item['kind'] == 'stateDiagram-v2':
        return f'''stateDiagram-v2
    direction TB
    state "{t('Draft|Borrador|Rascunho')}" as Draft
    state "{t('Payment pending|Pago pendiente|Pagamento pendente')}" as Pending
    state "{t('Confirmed|Confirmado|Confirmado')}" as Confirmed
    state "{t('Fulfilled|Entregado|Entregue')}" as Fulfilled
    state "{t('Cancelled|Cancelado|Cancelado')}" as Cancelled
    [*] --> Draft
    Draft --> Pending: {t('Submit valid order|Enviar pedido válido|Enviar pedido válido')}
    Pending --> Draft: {t('Payment failed|Pago fallido|Pagamento falhou')}
    Pending --> Confirmed: {t('Payment accepted|Pago aceptado|Pagamento aceito')}
    Draft --> Cancelled: {t('Cancel draft|Cancelar borrador|Cancelar rascunho')}
    Confirmed --> Fulfilled: {t('Fulfillment confirmed|Entrega confirmada|Entrega confirmada')}
    Confirmed --> Cancelled: {t('Authorized cancellation and refund|Cancelación y reembolso autorizados|Cancelamento e reembolso autorizados')}
    Fulfilled --> [*]
    Cancelled --> [*]
'''
    if item['kind'] == 'erDiagram':
        return f'''erDiagram
    direction TB
    CUSTOMER["{t('Customer|Cliente|Cliente')}"] {{
        uuid customer_id PK
        string display_name "{t('Public name|Nombre público|Nome público')}"
    }}
    ORDER["{t('Order|Pedido|Pedido')}"] {{
        uuid order_id PK
        uuid customer_id FK
        datetime created_at "{t('Creation time|Fecha de creación|Data de criação')}"
    }}
    LINE["{t('Order line|Línea de pedido|Linha de pedido')}"] {{
        uuid order_id PK,FK
        int line_number PK
        uuid product_id FK
        int quantity "{t('Positive quantity|Cantidad positiva|Quantidade positiva')}"
    }}
    PRODUCT["{t('Product|Producto|Produto')}"] {{
        uuid product_id PK
        string sku UK
    }}
    CUSTOMER ||--o{{ ORDER : "{t('places|crea|cria')}"
    ORDER ||--|{{ LINE : "{t('contains|contiene|contém')}"
    PRODUCT ||--o{{ LINE : "{t('referenced by|referenciado por|referenciado por')}"
'''
    raise ValueError(item['kind'])
