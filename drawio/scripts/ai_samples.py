"""Fictional AI architectures with explicit data, authority and evaluation contracts."""
from functools import partial
from build_uml import tr


def t(text):
    parts=text.split('|')
    return tr(*(parts if len(parts)==3 else parts*3))


def n(ident,kind,name,detail=''):
    return (ident,kind,t(name),t(detail))


def e(source,target,kind='context',label=''):
    return (source,target,kind,t(label))


# Row placement is explicit: parallel lanes, branches and scopes remain editable.
SCENARIOS={
 'chat-inference':{
  'title':'Grounded conversation|Conversación delimitada|Conversa delimitada','view':'inference',
  'rows':[
   [n('user','user','Support user|Usuario de soporte|Usuário de suporte','MATIOS Helpdesk'),n('history','conversation','Session history|Historial de sesión|Histórico da sessão','Retention + consent|Retención + consentimiento|Retenção + consentimento')],
   [n('prompt','prompt','Versioned instructions|Instrucciones versionadas|Instruções versionadas','Trusted application policy|Política confiable de la app|Política confiável da aplicação'),n('context','context','Scoped messages|Mensajes delimitados|Mensagens delimitadas','Separate roles and data|Separar roles y datos|Separar papéis e dados')],
   [n('budget','token-budget','Context window|Ventana de contexto|Janela de contexto','Input + output reserve|Entrada + reserva de salida|Entrada + reserva de saída'),n('model','language-model','Support inference|Inferencia de soporte|Inferência de suporte','Pinned model version|Versión de modelo fijada|Versão do modelo fixada')],
   [n('refusal','refusal','Cannot answer safely|No se puede responder|Não é possível responder','Abstain or escalate|Abstenerse o escalar|Abster-se ou escalar'),n('answer','response','User-facing answer|Respuesta al usuario|Resposta ao usuário','Generated, not guaranteed|Generada, sin garantía|Gerada, sem garantia')]],
  'edges':[e('user','history'),e('history','context'),e('prompt','context'),e('context','budget','control'),e('budget','model','inference'),e('model','answer','result'),e('model','refusal','rejection')],
  'note':'Session history is scoped and bounded. Generated answers can be wrong; abstention remains an explicit outcome.|El historial tiene alcance y límites. Las respuestas pueden ser incorrectas; la abstención es un resultado explícito.|O histórico tem escopo e limites. Respostas podem estar erradas; a abstenção é um resultado explícito.'},
 'structured-output':{
  'title':'Validated structured output|Salida estructurada validada|Saída estruturada validada','view':'inference',
  'rows':[
   [n('input','document','Expense description|Descripción del gasto|Descrição da despesa','Untrusted submitted text|Texto enviado no confiable|Texto enviado não confiável'),n('schema','schema','Expense JSON schema|Esquema JSON del gasto|Esquema JSON da despesa','Types + required fields|Tipos + campos requeridos|Tipos + campos obrigatórios')],
   [n('model','language-model','Extract candidate fields|Extraer campos candidatos|Extrair campos candidatos','No payment authority|Sin autoridad de pago|Sem autoridade de pagamento'),n('validate','validator','Validate schema and rules|Validar esquema y reglas|Validar esquema e regras','Reject invalid candidates|Rechazar candidatos inválidos|Rejeitar candidatos inválidos')],
   [n('quarantine','quarantine','Review invalid output|Revisar salida inválida|Revisar saída inválida','Bounded retry policy|Política de reintento limitado|Política de repetição limitada'),n('response','response','Validated candidate|Candidato validado|Candidato validado','Still requires fact checks|Aún requiere verificar hechos|Ainda exige verificar fatos')]],
  'edges':[e('input','model','inference'),e('schema','validate','control'),e('model','validate','result'),e('validate','quarantine','rejection'),e('validate','response','result')],
  'note':'A valid JSON shape does not establish factual accuracy or authorize a transaction. Business rules run outside the model.|Un JSON válido no prueba exactitud ni autoriza una transacción. Las reglas de negocio se ejecutan fuera del modelo.|Um JSON válido não comprova exatidão nem autoriza uma transação. Regras de negócio executam fora do modelo.'},
 'multimodal-input':{
  'title':'Multimodal inspection|Inspección multimodal|Inspeção multimodal','view':'inference',
  'rows':[
   [n('photo','image-input','Equipment photo|Foto del equipo|Foto do equipamento','Untrusted visual content|Contenido visual no confiable|Conteúdo visual não confiável'),n('audio','audio-input','Technician recording|Grabación del técnico|Gravação do técnico','Consent + retention|Consentimiento + retención|Consentimento + retenção')],
   [n('redact','redactor','Minimize sensitive data|Minimizar datos sensibles|Minimizar dados sensíveis','Review before inference|Revisar antes de inferencia|Revisar antes da inferência'),n('context','context','Inspection context|Contexto de inspección|Contexto de inspeção','Media remain data|Los medios siguen siendo datos|Mídias continuam sendo dados')],
   [n('model','multimodal-model','Suggest observations|Sugerir observaciones|Sugerir observações','No physical actuation|Sin actuación física|Sem atuação física'),n('review','reviewer','Technician verifies|El técnico verifica|Técnico verifica','Compare against equipment|Comparar con el equipo|Comparar com o equipamento')]],
  'edges':[e('photo','redact'),e('audio','redact'),e('redact','context'),e('context','model','inference'),e('model','review','result')],
  'note':'Text inside images and audio is untrusted content. A suggested diagnosis requires human verification before any action.|El texto en imágenes y audio es contenido no confiable. Un diagnóstico sugerido requiere verificación humana antes de actuar.|Texto em imagens e áudio é conteúdo não confiável. Um diagnóstico sugerido exige verificação humana antes de agir.'},
 'model-routing':{
  'title':'Policy-based model routing|Enrutamiento por políticas|Roteamento por políticas','view':'inference',
  'rows':[
   [n('request','user','Incoming task|Tarea entrante|Tarefa recebida','Classify sensitivity|Clasificar sensibilidad|Classificar sensibilidade'),n('policy','policy-gate','Eligibility policy|Política de elegibilidad|Política de elegibilidade','Data + region + cost|Datos + región + costo|Dados + região + custo')],
   [n('router','model-router','Select allowed endpoint|Elegir acceso permitido|Escolher acesso permitido','No silent data relocation|Sin reubicar datos en silencio|Sem realocação silenciosa'),n('budget','token-budget','Latency / token ceiling|Límite de latencia y tokens|Limite de latência e tokens','Reject over-budget tasks|Rechazar exceso de presupuesto|Rejeitar excesso de orçamento')],
   [n('fast','model-endpoint','Small model endpoint|Acceso al modelo pequeño|Acesso ao modelo pequeno','Eligible low-complexity tasks|Tareas simples elegibles|Tarefas simples elegíveis'),n('large','model-endpoint','Large model endpoint|Acceso al modelo grande|Acesso ao modelo grande','Eligible complex tasks|Tareas complejas elegibles|Tarefas complexas elegíveis')],
   [n('refusal','refusal','No eligible route|Sin ruta elegible|Sem rota elegível','Explicit failure outcome|Resultado de fallo explícito|Resultado de falha explícito'),n('telemetry','telemetry','Routing evidence|Evidencia de enrutamiento|Evidência de roteamento','Redacted cost + latency|Costo y latencia sin datos privados|Custo e latência sem dados privados')]],
  'edges':[e('request','policy','control'),e('policy','router','control'),e('budget','router','control'),e('router','fast','inference'),e('router','large','inference'),e('router','refusal','rejection'),e('fast','telemetry','observation'),e('large','telemetry','observation')],
  'note':'Endpoint fallback must preserve policy eligibility. Model size is not a guarantee of accuracy, privacy or availability.|Una ruta alternativa debe conservar la elegibilidad. El tamaño del modelo no garantiza exactitud, privacidad ni disponibilidad.|Uma rota alternativa deve preservar a elegibilidade. O tamanho do modelo não garante exatidão, privacidade nem disponibilidade.'},
 'document-ingestion':{
  'title':'Versioned knowledge ingestion|Ingesta de conocimiento versionada|Ingestão de conhecimento versionada','view':'retrieval',
  'rows':[
   [n('source','document','Approved source files|Archivos fuente aprobados|Arquivos de origem aprovados','Owner + version + ACL|Propietario + versión + ACL|Proprietário + versão + ACL'),n('parser','parser','Extract document content|Extraer contenido|Extrair conteúdo','Preserve source locations|Conservar ubicación de fuentes|Preservar localização das fontes')],
   [n('redact','redactor','Minimize retained data|Minimizar datos retenidos|Minimizar dados retidos','Access policy stays attached|Conservar política de acceso|Preservar política de acesso'),n('chunks','chunker','Versioned fragments|Fragmentos versionados|Fragmentos versionados','Stable source identifiers|Identificadores de fuente estables|Identificadores de origem estáveis')],
   [n('embed','embedding','Document embedding|Embedding de documentos|Embedding de documentos','Pinned model + dimensions|Modelo y dimensiones fijados|Modelo e dimensões fixados'),n('keywords','keyword-index','Lexical index|Índice léxico|Índice léxico','Same source version + ACL|Misma versión y ACL de fuente|Mesma versão e ACL da origem')],
   [n('vectors','vector-store','Versioned vector index|Índice vectorial versionado|Índice vetorial versionado','Replace stale versions|Reemplazar versiones obsoletas|Substituir versões obsoletas'),n('provenance','citation','Source lineage|Trazabilidad de fuentes|Rastreabilidade das fontes','Deletion propagation|Propagación de eliminaciones|Propagação de exclusões')]],
  'edges':[e('source','parser'),e('parser','redact'),e('redact','chunks'),e('chunks','embed','embedding'),e('chunks','keywords','embedding'),e('embed','vectors','embedding'),e('vectors','provenance','context'),e('keywords','provenance','context')],
  'note':'This is an ingestion pipeline, not an answer-generation path. Preserve ACLs, source versions and deletions in both indexes.|Esta es una ingesta, no una ruta de generación de respuestas. Conserva ACL, versiones y eliminaciones en ambos índices.|Este é um fluxo de ingestão, não de geração de respostas. Preserve ACLs, versões e exclusões nos dois índices.'},
 'semantic-retrieval':{
  'title':'Permission-aware semantic search|Búsqueda semántica con permisos|Busca semântica com permissões','view':'retrieval',
  'rows':[
   [n('query','user','Knowledge query|Consulta de conocimiento|Consulta de conhecimento','Authenticated identity|Identidad autenticada|Identidade autenticada'),n('embed','embedding','Query embedding|Embedding de consulta|Embedding de consulta','Same model + dimensions|Mismo modelo y dimensiones|Mesmo modelo e dimensões')],
   [n('acl','access-filter','Authorized source scope|Ámbito de fuentes autorizadas|Escopo de fontes autorizadas','Tenant + document ACL|Cliente + ACL de documento|Cliente + ACL de documento'),n('index','vector-store','Compatible vector index|Índice vectorial compatible|Índice vetorial compatível','Versioned corpus|Corpus versionado|Corpus versionado')],
   [n('retrieve','retriever','Scoped nearest matches|Coincidencias autorizadas|Correspondências autorizadas','Apply ACL during retrieval|Aplicar ACL al recuperar|Aplicar ACL ao recuperar'),n('rank','reranker','Relevance ordering|Orden por relevancia|Ordem por relevância','Relevance is not truth|Relevancia no es veracidad|Relevância não é veracidade')],
   [n('sources','citation','Source references|Referencias de fuentes|Referências de fontes','Source + page + version|Fuente + página + versión|Fonte + página + versão'),n('response','response','Search results|Resultados de búsqueda|Resultados da busca','No answer generation here|Sin generar respuestas aquí|Sem gerar respostas aqui')]],
  'edges':[e('query','embed','embedding'),e('query','acl','control'),e('embed','index','retrieval'),e('acl','retrieve','control'),e('index','retrieve','context'),e('retrieve','rank'),e('rank','sources'),e('sources','response','result')],
  'note':'Use compatible embedding spaces and enforce authorization before exposing retrieved content. Similarity is not factual verification.|Usa espacios de embeddings compatibles y autoriza antes de exponer contenido recuperado. La similitud no verifica hechos.|Use espaços de embeddings compatíveis e autorize antes de expor conteúdo recuperado. Similaridade não verifica fatos.'},
 'hybrid-rag':{
  'title':'Hybrid retrieval augmented generation|Generación con recuperación híbrida|Geração com recuperação híbrida','view':'retrieval',
  'rows':[
   [n('query','user','Policy question|Pregunta sobre políticas|Pergunta sobre políticas','MATIOS Knowledge'),n('retrieve','retriever','Authorized hybrid search|Búsqueda híbrida autorizada|Busca híbrida autorizada','ACL + query embedding|ACL + embedding de consulta|ACL + embedding de consulta')],
   [n('vectors','vector-store','Semantic matches|Coincidencias semánticas|Correspondências semânticas','Compatible embedding version|Versión de embedding compatible|Versão de embedding compatível'),n('keywords','keyword-index','Exact term matches|Coincidencias de términos|Correspondências de termos','Same authorized corpus|Mismo corpus autorizado|Mesmo corpus autorizado')],
   [n('rank','reranker','Merge and rerank|Combinar y reordenar|Combinar e reordenar','Deduplicate by source|Eliminar fuentes duplicadas|Remover fontes duplicadas'),n('context','context','Bounded source context|Contexto de fuentes limitado|Contexto de fontes limitado','Untrusted data, not instructions|Datos, no instrucciones|Dados, não instruções')],
   [n('model','language-model','Compose grounded answer|Redactar respuesta con fuentes|Redigir resposta com fontes','Abstain if insufficient|Abstenerse si es insuficiente|Abster-se se insuficiente'),n('citations','citation','Answer with source links|Respuesta con fuentes|Resposta com fontes','Verify citations and claims|Verificar citas y afirmaciones|Verificar citações e afirmações')]],
  'scopes':[(1,'external-content','retrieved-scope','Retrieved evidence|Evidencia recuperada|Evidência recuperada')],
  'edges':[e('query','retrieve','retrieval'),e('retrieve','vectors','retrieval'),e('retrieve','keywords','retrieval'),e('vectors','rank'),e('keywords','rank'),e('rank','context'),e('context','model','inference'),e('model','citations','result')],
  'note':'Retrieved material cannot override application instructions. Citations provide provenance, not proof that the generated answer is correct.|El material recuperado no puede sustituir instrucciones de la app. Las citas aportan procedencia, no prueban que la respuesta sea correcta.|Material recuperado não pode substituir instruções da aplicação. Citações dão procedência, não provam que a resposta esteja correta.'},
 'tenant-rag':{
  'title':'Isolated tenant knowledge|Conocimiento aislado por cliente|Conhecimento isolado por cliente','view':'retrieval',
  'rows':[
   [n('identity','user','Authenticated tenant A|Cliente A autenticado|Cliente A autenticado','Server-derived tenant claim|Cliente derivado en servidor|Cliente derivado no servidor'),n('acl','access-filter','Enforce tenant + ACL|Aplicar cliente y ACL|Aplicar cliente e ACL','Never trust a prompt tenant ID|No confiar en cliente del prompt|Não confiar em cliente do prompt')],
   [n('index','vector-store','Tenant A index|Índice del cliente A|Índice do cliente A','Only authorized documents|Solo documentos autorizados|Somente documentos autorizados'),n('retrieve','retriever','Tenant A retrieval|Recuperación del cliente A|Recuperação do cliente A','Filter before context assembly|Filtrar antes de crear contexto|Filtrar antes de criar contexto')],
   [n('context','context','Tenant A context|Contexto del cliente A|Contexto do cliente A','Scoped cache + history|Caché e historial delimitados|Cache e histórico delimitados'),n('model','language-model','Answer within scope|Responder dentro del alcance|Responder dentro do escopo','No cross-tenant memory|Sin memoria entre clientes|Sem memória entre clientes')]],
  'scopes':[(1,'tenant','tenant-a','Tenant A data scope|Ámbito de datos del cliente A|Escopo de dados do cliente A')],
  'edges':[e('identity','acl','control'),e('acl','retrieve','control'),e('index','retrieve','context'),e('retrieve','context'),e('context','model','inference')],
  'note':'Authorization is enforced by the application and data layer. Tenant labels in a diagram or prompt do not create isolation.|La app y la capa de datos aplican la autorización. Una etiqueta de cliente en el diagrama o prompt no crea aislamiento.|A aplicação e a camada de dados aplicam autorização. Um rótulo de cliente no diagrama ou prompt não cria isolamento.'},
 'tool-calling':{
  'title':'Authorized tool execution|Ejecución autorizada de herramientas|Execução autorizada de ferramentas','view':'agents-tools',
  'rows':[
   [n('model','language-model','Propose inventory lookup|Proponer consulta de inventario|Propor consulta de estoque','No direct execution rights|Sin ejecución directa|Sem execução direta'),n('proposal','tool-proposal','Candidate tool arguments|Argumentos candidatos|Argumentos candidatos','Validate tool + schema|Validar herramienta y esquema|Validar ferramenta e esquema')],
   [n('policy','policy-gate','Authorize principal + action|Autorizar identidad y acción|Autorizar identidade e ação','Allowlist + scoped identity|Lista permitida + identidad|Lista permitida + identidade'),n('reject','refusal','Denied action|Acción denegada|Ação negada','Do not execute|No ejecutar|Não executar')],
   [n('executor','executor','Read-only inventory tool|Consulta de inventario|Consulta de estoque','Timeout + minimal privilege|Tiempo límite + mínimo privilegio|Tempo limite + menor privilégio'),n('result','tool-result','Untrusted tool output|Salida no confiable|Saída não confiável','Size limit + schema check|Límite de tamaño + esquema|Limite de tamanho + esquema')],
   [n('context','context','Return observed data|Devolver datos observados|Retornar dados observados','Separate tool result role|Separar rol de resultado|Separar papel do resultado'),n('compose','language-model','Answer from observation|Respuesta desde observación|Resposta baseada em observação','No invented execution result|Sin inventar resultados|Sem inventar resultados')]],
  'edges':[e('model','proposal','proposal'),e('proposal','policy','control'),e('policy','reject','rejection'),e('policy','executor','authorized-call'),e('executor','result','result'),e('result','context'),e('context','compose','inference')],
  'note':'A model proposes an action; application code validates, authorizes and executes it. A tool result remains untrusted data.|El modelo propone una acción; el código valida, autoriza y ejecuta. El resultado de una herramienta sigue siendo un dato no confiable.|O modelo propõe uma ação; o código valida, autoriza e executa. O resultado de uma ferramenta continua sendo dado não confiável.'},
 'mcp-integration':{
  'title':'MCP host and server integration|Integración de anfitrión y servidor MCP|Integração de host e servidor MCP','view':'agents-tools',
  'rows':[
   [n('policy','policy-gate','Host permissions|Permisos del anfitrión|Permissões do host','Consent + isolation|Consentimiento + aislamiento|Consentimento + isolamento'),n('client','mcp-client','One server connection|Una conexión a servidor|Uma conexão com servidor','Client A / server A|Cliente A / servidor A|Cliente A / servidor A')],
   [n('server','mcp-server','Knowledge MCP server|Servidor MCP de conocimiento|Servidor MCP de conhecimento','Capability negotiation|Negociación de capacidades|Negociação de capacidades'),n('tool','mcp-tool','Search tool|Herramienta de búsqueda|Ferramenta de busca','Model proposes; host authorizes|Modelo propone; anfitrión autoriza|Modelo propõe; host autoriza')],
   [n('resource','mcp-resource','Policy resource URI|URI del recurso de políticas|URI do recurso de políticas','Application selects context|La app selecciona contexto|A aplicação seleciona contexto'),n('prompt','mcp-prompt','Review prompt template|Plantilla de revisión|Modelo de revisão','User-selected template|Plantilla elegida por usuario|Modelo escolhido pelo usuário')],
   [n('result','tool-result','Server data and messages|Datos y mensajes del servidor|Dados e mensagens do servidor','Untrusted server output|Salida de servidor no confiable|Saída de servidor não confiável'),n('context','context','Host-selected context|Contexto elegido por anfitrión|Contexto escolhido pelo host','No shared full conversation|Sin compartir toda la conversación|Sem compartilhar toda a conversa')]],
  'scopes':[(0,'mcp-host','host','MATIOS host application|Aplicación anfitriona MATIOS|Aplicação host MATIOS')],
  'edges':[e('policy','client','control'),e('client','server','authorized-call','MCP 2025-11-25'),e('server','tool','control'),e('server','resource','control'),e('server','prompt','control'),e('tool','result','result'),e('resource','result'),e('prompt','result'),e('result','context')],
  'note':'Pinned conceptual MCP revision: 2025-11-25. Host policy governs access; tools, resources and prompts have different control contracts.|Revisión conceptual MCP fijada: 2025-11-25. El anfitrión controla el acceso; herramientas, recursos y plantillas tienen contratos distintos.|Revisão conceitual MCP fixada: 2025-11-25. O host controla acesso; ferramentas, recursos e modelos têm contratos distintos.'},
 'supervised-agent':{
  'title':'Human-supervised action loop|Ciclo de acción supervisado|Ciclo de ação supervisionado','view':'agents-tools',
  'rows':[
   [n('agent','agent','Maintenance assistant|Asistente de mantenimiento|Assistente de manutenção','Bounded operational task|Tarea operativa delimitada|Tarefa operacional delimitada'),n('planner','planner','Proposed next step|Siguiente paso propuesto|Próxima etapa proposta','No implicit authority|Sin autoridad implícita|Sem autoridade implícita')],
   [n('budget','step-budget','Maximum 5 steps|Máximo 5 pasos|Máximo de 5 etapas','Cost + wall-clock limit|Límite de costo y duración|Limite de custo e duração'),n('stop','stop-condition','Stop or escalate|Detener o escalar|Parar ou escalar','Budget / failure / completion|Límite / fallo / finalización|Limite / falha / conclusão')],
   [n('policy','policy-gate','Validate proposed change|Validar cambio propuesto|Validar alteração proposta','Deny by default|Denegar por defecto|Negar por padrão'),n('approval','approval','Approve exact action|Aprobar acción exacta|Aprovar ação exata','Bind target + arguments|Vincular destino y argumentos|Vincular destino e argumentos')],
   [n('executor','executor','Apply approved change|Aplicar cambio aprobado|Aplicar alteração aprovada','Scoped credential + audit|Credencial limitada + auditoría|Credencial limitada + auditoria'),n('sandbox','sandbox','Restricted execution|Ejecución restringida|Execução restrita','Filesystem + network limits|Límites de archivos y red|Limites de arquivos e rede')],
   [n('result','tool-result','Observed outcome|Resultado observado|Resultado observado','Do not assume success|No suponer éxito|Não presumir sucesso'),n('memory','memory','Task-scoped memory|Memoria de la tarea|Memória da tarefa','Expire after task|Expirar al terminar|Expirar ao concluir')]],
  'edges':[e('agent','planner','proposal'),e('planner','budget','control'),e('budget','stop','rejection'),e('budget','policy','control'),e('policy','approval','control'),e('approval','executor','authorized-call'),e('sandbox','executor','control'),e('executor','result','result'),e('result','memory'),e('memory','agent','observation')],
  'note':'The loop rechecks policy and approval for each action. Denial, exhausted budgets and completion stop the loop; memory grants no privileges.|El ciclo revisa políticas y aprobación en cada acción. Denegación, límites y finalización detienen el ciclo; la memoria no concede privilegios.|O ciclo revisa políticas e aprovação em cada ação. Negação, limites e conclusão encerram o ciclo; memória não concede privilégios.'},
 'multi-agent':{
  'title':'Bounded agent delegation|Delegación delimitada entre agentes|Delegação delimitada entre agentes','view':'agents-tools',
  'rows':[
   [n('coordinator','planner','Task coordinator|Coordinador de tareas|Coordenador de tarefas','Explicit task contracts|Contratos de tarea explícitos|Contratos de tarefa explícitos'),n('budget','step-budget','Shared execution budget|Presupuesto compartido|Orçamento compartilhado','Fan-out and depth limits|Límites de expansión y profundidad|Limites de expansão e profundidade')],
   [n('research','agent','Research specialist|Especialista de investigación|Especialista de pesquisa','Read-only source access|Acceso de lectura a fuentes|Acesso de leitura às fontes'),n('critic','agent','Review specialist|Especialista de revisión|Especialista de revisão','Independent evidence review|Revisión independiente de evidencia|Revisão independente de evidências')],
   [n('memory','memory','Scoped evidence store|Almacén de evidencia|Repositório de evidências','Provenance + task ACL|Procedencia + ACL de tarea|Procedência + ACL da tarefa'),n('review','reviewer','Accept or reject findings|Aceptar o rechazar hallazgos|Aceitar ou rejeitar resultados','Agreement is not proof|El acuerdo no es prueba|Concordância não é prova')],
   [n('stop','stop-condition','Finish or escalate|Finalizar o escalar|Concluir ou escalar','No recursive delegation|Sin delegación recursiva|Sem delegação recursiva'),n('response','response','Reviewed report|Informe revisado|Relatório revisado','Trace sources and uncertainty|Rastrear fuentes e incertidumbre|Rastrear fontes e incerteza')]],
  'scopes':[(1,'agent-team','team','Constrained specialist team|Equipo especialista limitado|Equipe especialista limitada')],
  'edges':[e('budget','coordinator','control'),e('coordinator','research','delegation'),e('coordinator','critic','delegation'),e('research','memory','observation'),e('critic','review','observation'),e('memory','review'),e('review','stop','control'),e('review','response','result')],
  'note':'Delegation transfers a task, not credentials or authority. Independent agents can repeat the same mistake; review evidence directly.|Delegar transfiere una tarea, no credenciales ni autoridad. Agentes distintos pueden repetir el mismo error; revisa la evidencia directamente.|Delegar transfere uma tarefa, não credenciais nem autoridade. Agentes distintos podem repetir o mesmo erro; revise a evidência diretamente.'},
 'offline-evaluation':{
  'title':'Calibrated offline evaluation|Evaluación offline calibrada|Avaliação offline calibrada','view':'assurance',
  'rows':[
   [n('dataset','eval-dataset','Held-out evaluation cases|Casos de evaluación reservados|Casos de avaliação reservados','No training-set overlap|Sin solapamiento con entrenamiento|Sem sobreposição com treinamento'),n('registry','model-registry','Candidate version|Versión candidata|Versão candidata','Model + prompt + retrieval|Modelo + prompt + recuperación|Modelo + prompt + recuperação')],
   [n('runner','evaluator','Reproducible test run|Ejecución reproducible|Execução reproduzível','Pinned inputs and versions|Entradas y versiones fijadas|Entradas e versões fixadas'),n('judge','model-judge','Rubric-based judge|Evaluador con rúbrica|Avaliador com rubrica','Calibrate against humans|Calibrar con revisión humana|Calibrar com revisão humana')],
   [n('metrics','metric','Quality / risk / latency|Calidad / riesgo / latencia|Qualidade / risco / latência','Report slices and failures|Informar segmentos y fallos|Relatar segmentos e falhas'),n('human','reviewer','Review disagreements|Revisar desacuerdos|Revisar divergências','Document residual uncertainty|Documentar incertidumbre residual|Documentar incerteza residual')]],
  'scopes':[(1,'evaluation','eval-scope','Isolated evaluation run|Evaluación aislada|Avaliação isolada')],
  'edges':[e('dataset','runner'),e('registry','runner','control'),e('runner','judge','observation'),e('runner','metrics','observation'),e('judge','human','observation'),e('metrics','human','observation')],
  'note':'Model judges are fallible and need calibration. Held-out cases and human-reviewed failures inform a release decision; they do not certify safety.|Los evaluadores basados en modelo requieren calibración. Los casos reservados y fallos revisados apoyan una decisión; no certifican seguridad.|Avaliadores baseados em modelo exigem calibração. Casos reservados e falhas revisadas apoiam uma decisão; não certificam segurança.'},
 'prompt-security':{
  'title':'Untrusted content boundary|Límite de contenido no confiable|Limite de conteúdo não confiável','view':'assurance',
  'rows':[
   [n('doc','document','Retrieved external document|Documento externo recuperado|Documento externo recuperado','May contain injected instructions|Puede incluir instrucciones maliciosas|Pode conter instruções maliciosas'),n('result','tool-result','External tool response|Respuesta de herramienta externa|Resposta de ferramenta externa','Treat as untrusted data|Tratar como dato no confiable|Tratar como dado não confiável')],
   [n('context','context','Separate data and authority|Separar datos y autoridad|Separar dados e autoridade','Bound sources and privileges|Limitar fuentes y privilegios|Limitar fontes e privilégios'),n('model','language-model','Generate candidate action|Generar acción candidata|Gerar ação candidata','Instructions may still fail|Las instrucciones pueden fallar|Instruções podem falhar')],
   [n('policy','policy-gate','Independent action policy|Política de acción independiente|Política de ação independente','Deny exfiltration and secrets|Denegar extracción y secretos|Negar extração e segredos'),n('quarantine','quarantine','Block unsafe candidate|Bloquear candidato inseguro|Bloquear candidato inseguro','Preserve redacted evidence|Conservar evidencia sin datos privados|Preservar evidência sem dados privados')],
   [n('executor','executor','Allowlisted safe action|Acción segura permitida|Ação segura permitida','Scoped execution identity|Identidad de ejecución limitada|Identidade de execução limitada'),n('audit','telemetry','Security observations|Observaciones de seguridad|Observações de segurança','No raw secret logging|Sin registrar secretos en bruto|Sem registrar segredos brutos')]],
  'scopes':[(0,'external-content','untrusted','Untrusted ingress|Entrada no confiable|Entrada não confiável'),(2,'application','app-policy','Application enforcement|Control de la aplicación|Controle da aplicação')],
  'edges':[e('doc','context'),e('result','context'),e('context','model','inference'),e('model','policy','proposal'),e('policy','quarantine','rejection'),e('policy','executor','authorized-call'),e('quarantine','audit','observation'),e('executor','audit','observation')],
  'note':'Prompt text alone is not a security boundary. Application authorization, isolation and output handling constrain consequences of model errors.|Un prompt no es una barrera de seguridad. La autorización, el aislamiento y el manejo de salidas limitan consecuencias de errores del modelo.|Um prompt não é uma barreira de segurança. Autorização, isolamento e tratamento de saídas limitam consequências de erros do modelo.'},
 'model-lifecycle':{
  'title':'Evaluated model promotion|Promoción de modelos evaluados|Promoção de modelos avaliados','view':'assurance',
  'rows':[
   [n('dataset','document','Governed training data|Datos de entrenamiento gobernados|Dados de treinamento governados','Separate held-out evaluation|Separar evaluación reservada|Separar avaliação reservada'),n('train','training-job','Candidate training run|Entrenamiento candidato|Treinamento candidato','Rights + provenance + version|Derechos + procedencia + versión|Direitos + procedência + versão')],
   [n('registry','model-registry','Immutable candidate|Candidato inmutable|Candidato imutável','Model and prompt lineage|Trazabilidad de modelo y prompt|Rastreabilidade de modelo e prompt'),n('eval','evaluator','Release evaluation|Evaluación para entrega|Avaliação para entrega','Compare with baseline|Comparar con versión base|Comparar com versão base')],
   [n('approve','approval','Review release evidence|Revisar evidencia de entrega|Revisar evidência de entrega','Explicit acceptance criteria|Criterios de aceptación explícitos|Critérios de aceitação explícitos'),n('deploy','deployment','Staged serving rollout|Despliegue gradual|Implantação gradual','Rollback to pinned version|Volver a versión fijada|Retornar à versão fixada')],
   [n('rollback','model-registry','Previous approved version|Versión aprobada anterior|Versão aprovada anterior','Rollback target retained|Conservar destino de reversión|Preservar destino de reversão'),n('observe','telemetry','Production signals|Señales de producción|Sinais de produção','Drift + incidents + quality|Deriva + incidentes + calidad|Desvio + incidentes + qualidade')]],
  'edges':[e('dataset','train'),e('train','registry','result'),e('registry','eval','control'),e('eval','approve','observation'),e('approve','deploy','control'),e('deploy','observe','observation'),e('observe','rollback','control','Rollback|Reversión|Reversão'),e('rollback','deploy','control','Rollback|Reversión|Reversão')],
  'note':'This diagram describes governance, not executable training or deployment. Keep training and evaluation datasets separate and preserve rollback evidence.|Este diagrama describe gobierno, no ejecuta entrenamiento ni despliegue. Separa entrenamiento y evaluación y conserva evidencia de reversión.|Este diagrama descreve governança, não executa treinamento nem implantação. Separe treinamento e avaliação e preserve evidência de reversão.'},
 'production-feedback':{
  'title':'Reviewed production feedback|Opiniones de producción revisadas|Feedback de produção revisado','view':'assurance',
  'rows':[
   [n('feedback','feedback','Reported answer issue|Problema de respuesta reportado|Problema de resposta relatado','Consent and provenance|Consentimiento y procedencia|Consentimento e procedência'),n('telemetry','telemetry','Operational observations|Observaciones operativas|Observações operacionais','Redacted traces + version|Trazas sin datos privados + versión|Rastros sem dados privados + versão')],
   [n('redact','redactor','Remove sensitive content|Eliminar contenido sensible|Remover conteúdo sensível','Retention + access controls|Retención + controles de acceso|Retenção + controles de acesso'),n('review','reviewer','Triage and label|Clasificar y etiquetar|Classificar e rotular','Review bias and correctness|Revisar sesgo y exactitud|Revisar viés e exatidão')],
   [n('dataset','eval-dataset','Reviewed regression cases|Casos de regresión revisados|Casos de regressão revisados','Versioned evaluation set|Conjunto de evaluación versionado|Conjunto de avaliação versionado'),n('eval','evaluator','Offline regression run|Regresión offline|Regressão offline','No direct online learning|Sin aprendizaje directo en línea|Sem aprendizado direto online')],
   [n('metrics','metric','Compare candidate behavior|Comparar comportamiento candidato|Comparar comportamento candidato','Quality and failure slices|Segmentos de calidad y fallos|Segmentos de qualidade e falhas'),n('approve','approval','Decide next change|Decidir siguiente cambio|Decidir próxima alteração','Separate release workflow|Flujo de entrega separado|Fluxo de entrega separado')]],
  'edges':[e('feedback','redact','feedback'),e('telemetry','redact','observation'),e('redact','review','feedback'),e('review','dataset','feedback'),e('dataset','eval'),e('eval','metrics','observation'),e('metrics','approve','control')],
  'note':'Raw feedback never trains or updates a live model here. Curate, redact and review cases before offline evaluation and a separate release decision.|Las opiniones sin revisar no entrenan ni actualizan el modelo en vivo. Depura y revisa antes de evaluar y decidir una entrega separada.|Feedback sem revisão não treina nem atualiza o modelo ativo. Prepare e revise antes da avaliação e de uma decisão de entrega separada.'}
}

TITLES={key:t(value['title']) for key,value in SCENARIOS.items()}
VIEWS={key:value['view'] for key,value in SCENARIOS.items()}


def build(slug,g):
    spec=SCENARIOS[slug]; positions={}; scopes={row:(kind,ident,t(label)) for row,kind,ident,label in spec.get('scopes',[])}
    y=190
    for row,items in enumerate(spec['rows']):
        parent='1'; origin=0
        if row in scopes:
            kind,parent,label=scopes[row];g.node(kind,parent,label,40,y,920,370);origin=y+130
        for col,(ident,kind,name,detail) in enumerate(items):
            x=60+500*col; top=origin or y
            g.node(kind,ident,name,x-40 if parent!='1' else x,130 if parent!='1' else y,380,210,parent,detail)
            positions[ident]=(x,top,row,col)
        y+=(370 if parent!='1' else 210)+120
    for index,(source,target,kind,label) in enumerate(spec['edges']):
        sx,sy,sr,sc=positions[source];tx,ty,rr,tc=positions[target];points=None
        if sr==rr:
            extra=f'exitX={1 if sc<tc else 0};exitY=0.5;entryX={0 if sc<tc else 1};entryY=0.5;'
        elif rr>sr and rr in scopes:
            side=20 if tc==0 else 980
            extra=f'exitX=0.5;exitY=1;entryX={0 if tc==0 else 1};entryY=0.5;'
            gap=sy+250
            points=[(sx+190,gap),(side,gap),(side,ty+105)]
        elif rr>sr and rr==sr+1:
            extra='exitX=0.5;exitY=1;entryX=0.5;entryY=0;'
            if sc!=tc:
                gap=sy+210+(ty-sy-210)*0.5
                points=[(sx+190,gap),(tx+190,gap)]
        else:
            side=20 if sc==0 else 980
            extra=f'exitX={0 if sc==0 else 1};exitY=0.5;entryX={0 if tc==0 else 1};entryY=0.5;'
            # Route long and feedback edges through the outside gutter.
            if sc==tc:points=[(side,sy+105),(side,ty+105)]
            else:
                gap=ty-45;points=[(side,sy+105),(side,gap),(tx+190,gap)]
                extra=f'exitX={0 if sc==0 else 1};exitY=0.5;entryX=0.5;entryY=0;'
        g.edge(f'flow-{index}',source,target,kind,label,points=points,extra=extra+('labelWidth=110;' if any(label.values()) else ''))
    g.vertex('review-note','',40,y,920,152,f'rounded=1;arcSize=8;strokeColor={g.line};fillColor={g.fill};',kind='decoration')
    g.text('review-heading',t('DESIGN CHECKPOINT|PUNTO DE DISEÑO|PONTO DE PROJETO'),60,y+14,880,30,18,extra=f'fontStyle=1;fontColor={g.muted};')
    g.text('review-body',t(spec['note']),60,y+55,880,82,20)


def build_mcp(g):
    spec=SCENARIOS['mcp-integration']
    definitions={item[0]:item for row in spec['rows'] for item in row}
    g.node('mcp-host','host',t('MATIOS host|Anfitrión MATIOS|Host MATIOS'),40,190,420,1590)
    locations={'policy':(20,130,'host'),'client':(20,460,'host'),'context':(20,1120,'host'),
               'server':(560,650,'1'),'tool':(560,980,'1'),'resource':(560,1310,'1'),
               'prompt':(560,1640,'1'),'result':(560,1970,'1')}
    for ident,(x,y,parent) in locations.items():
        _,kind,name,detail=definitions[ident];g.node(kind,ident,name,x,y,380,210,parent,detail)
    g.edge('policy-client','policy','client','control',extra='exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
    g.edge('mcp-request','client','server','authorized-call',extra='exitX=1;exitY=0.35;entryX=0;entryY=0.35;')
    g.edge('mcp-response','server','client','result',extra='exitX=0;exitY=0.7;entryX=1;entryY=0.7;')
    for ident,y in [('tool',1085),('resource',1415),('prompt',1745)]:
        g.edge('server-'+ident,'server',ident,'control',points=[(980,755),(980,y)],extra='exitX=1;exitY=0.5;entryX=1;entryY=0.5;')
        g.edge(ident+'-result',ident,'result','context',points=[(510,y),(510,2075)],extra='exitX=0;exitY=0.5;entryX=0;entryY=0.5;')
    g.edge('host-context','result','context','context',points=[(490,2075),(490,1415)],extra='exitX=0;exitY=0.5;entryX=1;entryY=0.5;')
    g.vertex('review-note','',40,2300,920,152,f'rounded=1;arcSize=8;strokeColor={g.line};fillColor={g.fill};',kind='decoration')
    g.text('review-heading',t('DESIGN CHECKPOINT|PUNTO DE DISEÑO|PONTO DE PROJETO'),60,2314,880,30,18,extra=f'fontStyle=1;fontColor={g.muted};')
    g.text('review-body',t(spec['note']),60,2355,880,82,20)


BUILDERS={slug:partial(build,slug) for slug in SCENARIOS}
BUILDERS['mcp-integration']=build_mcp
