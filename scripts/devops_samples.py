"""Sixteen fictional DevOps scenarios with explicit trust and delivery contracts."""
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


add('reviewed-merge','source','Reviewed merge queue|Integración con revisión|Integração com revisão',[
 n('author','developer','Propose a small change|Proponer un cambio pequeño|Propor uma pequena alteração','Named author + commit ID|Autor identificado + commit|Autor identificado + commit'),
 n('request','pull-request','Reviewable change set|Conjunto de cambios revisable|Conjunto de alterações revisável','Untrusted until accepted|No confiable hasta aceptar|Não confiável até aceitar'),
 n('review','reviewer','Independent code review|Revisión independiente|Revisão independente','Review the current revision|Revisar la revisión vigente|Revisar a revisão vigente'),
 n('checks','check-gate','Checks on merge candidate|Controles sobre candidato|Verificações do candidato','Tests + required policies|Pruebas + políticas requeridas|Testes + políticas obrigatórias'),
 n('queue','merge-queue','Serialize accepted candidates|Ordenar candidatos aceptados|Ordenar candidatos aceitos','Recheck combined revision|Revalidar revisión combinada|Revalidar revisão combinada'),
 n('mainline','repository','Protected mainline|Rama principal protegida|Linha principal protegida','No direct bypass|Sin omisión directa|Sem desvio direto')],
 'author>request:commit request>review:trigger review>checks:approved checks>queue:approved queue>mainline:commit',
 'Approval belongs to a specific revision. A queue candidate must pass required checks with the target branch before integration.|La aprobación corresponde a una revisión concreta. El candidato de la cola debe pasar controles con la rama destino antes de integrarse.|A aprovação corresponde a uma revisão específica. O candidato da fila deve passar nas verificações com a branch de destino antes da integração.',
 [(2,'source-scope','protected','Protected integration|Integración protegida|Integração protegida')])

add('untrusted-ci','source','Untrusted change validation|Validación de cambios no confiables|Validação de alterações não confiáveis',[
 n('fork','pull-request','External contribution|Contribución externa|Contribuição externa','Code and metadata are untrusted|Código y metadatos no confiables|Código e metadados não confiáveis'),
 n('workflow','workflow','Restricted CI definition|Definición de CI restringida|Definição de CI restrita','Read-only token; no deployment|Token de lectura; sin despliegue|Token de leitura; sem implantação'),
 n('sandbox','runner','Disposable isolated runner|Ejecutor aislado desechable|Executor isolado descartável','No production secrets or network|Sin secretos ni red productiva|Sem segredos nem rede produtiva'),
 n('tests','test-suite','Run untrusted tests|Ejecutar pruebas no confiables|Executar testes não confiáveis','CPU + time + egress limits|Límites de CPU, tiempo y salida|Limites de CPU, tempo e saída'),
 n('report','report','Untrusted test output|Salida de pruebas no confiable|Saída de testes não confiável','Never execute as privileged code|Nunca ejecutar con privilegios|Nunca executar com privilégios'),
 n('review','reviewer','Review evidence and source|Revisar evidencia y código|Revisar evidência e código','Trusted build is a separate run|Construcción confiable separada|Compilação confiável separada')],
 'fork>workflow:trigger workflow>sandbox:control sandbox>tests:trigger tests>report:evidence report>review:evidence',
 'A successful test does not make external code or artifacts trusted. Privileged workflows must not execute pull-request code or blindly consume its output.|Una prueba exitosa no vuelve confiables el código ni los artefactos externos. Los flujos privilegiados no deben ejecutar código de contribuciones ni confiar ciegamente en su salida.|Um teste bem-sucedido não torna confiáveis o código nem os artefatos externos. Fluxos privilegiados não devem executar código de contribuições nem confiar cegamente na saída.',
 [(1,'ci-scope','untrusted','Untrusted execution|Ejecución no confiable|Execução não confiável')])

add('dependency-control','source','Controlled dependency inputs|Entradas de dependencias controladas|Entradas de dependências controladas',[
 n('lock','lockfile','Reviewed dependency versions|Versiones de dependencias revisadas|Versões de dependências revisadas','Exact versions + integrity hashes|Versiones exactas + hashes|Versões exatas + hashes'),
 n('source','dependency','Approved package sources|Fuentes de paquetes aprobadas|Fontes de pacotes aprovadas','Explicit repository precedence|Precedencia explícita de fuentes|Precedência explícita das fontes'),
 n('scan','scanner','Inspect resolved dependencies|Analizar dependencias resueltas|Analisar dependências resolvidas','Vulnerabilities + licenses|Vulnerabilidades + licencias|Vulnerabilidades + licenças'),
 n('inventory','sbom','Record component inventory|Registrar inventario de componentes|Registrar inventário de componentes','Bind inventory to build output|Vincular al resultado construido|Vincular ao resultado compilado'),
 n('gate','policy','Apply acceptance policy|Aplicar política de aceptación|Aplicar política de aceitação','Review exceptions with expiry|Revisar excepciones con vigencia|Revisar exceções com validade'),
 n('blocked','quarantine','Block rejected dependencies|Bloquear dependencias rechazadas|Bloquear dependências rejeitadas','No automatic waiver|Sin excepción automática|Sem exceção automática')],
 'lock>source:read source>scan:artifact scan>inventory:evidence inventory>gate:evidence gate>blocked:rejected',
 'A lockfile identifies inputs; an inventory describes components. Neither proves that software is safe. Approval depends on current policy and reviewed exceptions.|Un archivo de bloqueo identifica entradas; el inventario describe componentes. Ninguno prueba que el software sea seguro. La aceptación depende de políticas y excepciones revisadas.|Um arquivo de bloqueio identifica entradas; o inventário descreve componentes. Nenhum comprova segurança. A aceitação depende de políticas e exceções revisadas.')

add('reusable-workflows','source','Pinned reusable workflows|Flujos reutilizables fijados|Fluxos reutilizáveis fixados',[
 n('caller','repository','Application repository|Repositorio de aplicación|Repositório de aplicação','Reviewed workflow invocation|Invocación de flujo revisada|Invocação de fluxo revisada'),
 n('template','workflow','Versioned delivery template|Plantilla de entrega versionada|Modelo de entrega versionado','Full commit SHA, not mutable tag|SHA completo, no etiqueta mutable|SHA completo, sem tag mutável'),
 n('policy','policy','Validate caller permissions|Validar permisos del invocador|Validar permissões do chamador','Explicit inputs + secret allowlist|Entradas y secretos permitidos|Entradas e segredos permitidos'),
 n('runner','runner','Run approved workflow revision|Ejecutar revisión aprobada|Executar revisão aprovada','Least privilege per job|Privilegio mínimo por trabajo|Privilégio mínimo por tarefa'),
 n('checks','test-suite','Test template upgrades|Probar mejoras de plantilla|Testar atualizações do modelo','Compatibility before adoption|Compatibilidad antes de adoptar|Compatibilidade antes de adotar'),
 n('record','release-record','Record adopted revision|Registrar revisión adoptada|Registrar revisão adotada','Caller + template + run IDs|Invocador + plantilla + ejecución|Chamador + modelo + execução')],
 'caller>template:read template>policy:control policy>runner:approved runner>checks:trigger checks>record:evidence',
 'Reusable automation is executable supply-chain input. Pin revisions, limit inherited permissions and upgrade through a reviewable change.|La automatización reutilizable es una entrada ejecutable de suministro. Fija revisiones, limita permisos heredados y actualiza mediante cambios revisables.|Automação reutilizável é uma entrada executável de suprimentos. Fixe revisões, limite permissões herdadas e atualize por alterações revisáveis.')

add('build-test-package','build','Build, test and package once|Construir, probar y empaquetar una vez|Compilar, testar e empacotar uma vez',[
 n('commit','repository','Accepted source revision|Revisión fuente aceptada|Revisão de origem aceita','Exact commit + locked inputs|Commit exacto + entradas fijadas|Commit exato + entradas fixadas'),
 n('cache','cache','Partitioned dependency cache|Caché de dependencias separada|Cache de dependências separado','Untrusted jobs cannot write here|Trabajos no confiables sin escritura|Tarefas não confiáveis sem escrita'),
 n('build','build-job','Reproducible build recipe|Receta de construcción reproducible|Receita de compilação reproduzível','Pinned toolchain + isolated job|Herramientas fijadas + aislamiento|Ferramentas fixadas + isolamento'),
 n('tests','test-suite','Validate the produced package|Validar el paquete producido|Validar o pacote produzido','Unit + integration + package tests|Pruebas unitarias, integración y paquete|Testes unitários, integração e pacote'),
 n('artifact','artifact','Accepted content digest|Digest del contenido aceptado|Digest do conteúdo aceito','Same bytes through promotion|Mismos bytes durante promoción|Mesmos bytes durante promoção'),
 n('registry','registry','Retain immutable version|Retener versión inmutable|Reter versão imutável','Digest + retention policy|Digest + política de retención|Digest + política de retenção')],
 'commit>build:read cache>build:artifact build>tests:artifact tests>artifact:approved artifact>registry:artifact',
 'Cache hits are an optimization, not evidence. Test the package that will be promoted; reproducibility requires independent comparison, not merely pinned tooling.|La caché es una optimización, no evidencia. Prueba el paquete que será promovido; la reproducibilidad exige comparación independiente, no solo herramientas fijadas.|Cache é otimização, não evidência. Teste o pacote que será promovido; reprodutibilidade exige comparação independente, não apenas ferramentas fixadas.',
 [(1,'build-scope','build-zone','Isolated build and validation|Construcción y validación aisladas|Compilação e validação isoladas')])

add('artifact-attestation','build','Artifact provenance verification|Verificación de procedencia|Verificação de proveniência',[
 n('artifact','artifact','Built application package|Paquete de aplicación construido|Pacote de aplicação compilado','Identified by content digest|Identificado por digest de contenido|Identificado por digest de conteúdo'),
 n('provenance','provenance','Builder and source evidence|Evidencia de constructor y fuente|Evidência de construtor e origem','Subject digest + source + build ID|Digest + fuente + ID de construcción|Digest + origem + ID de compilação'),
 n('signer','signer','Sign attestation envelope|Firmar evidencia de construcción|Assinar evidência da compilação','Trusted build identity|Identidad de construcción confiable|Identidade de compilação confiável'),
 n('verify','verifier','Verify against expected identity|Verificar identidad esperada|Verificar identidade esperada','Signature + digest + build policy|Firma + digest + política|Assinatura + digest + política'),
 n('registry','registry','Accepted artifact and evidence|Artefacto y evidencia aceptados|Artefato e evidência aceitos','Keep both for later verification|Conservar ambos para verificar|Preservar ambos para verificar'),
 n('blocked','quarantine','Reject mismatched evidence|Rechazar evidencia incompatible|Rejeitar evidência incompatível','No trust from signature alone|La firma sola no acredita confianza|A assinatura sozinha não basta')],
 'artifact>provenance:evidence provenance>signer:trigger signer>verify:evidence artifact>verify:artifact verify>registry:approved verify>blocked:rejected',
 'Verify the artifact digest, signer and builder against explicit expectations. Signed provenance supports a decision; it does not certify absence of vulnerabilities or a SLSA level.|Verifica digest, firmante y constructor contra expectativas explícitas. La procedencia firmada apoya la decisión; no certifica ausencia de vulnerabilidades ni nivel SLSA.|Verifique digest, assinante e construtor conforme expectativas explícitas. Proveniência assinada apoia a decisão; não certifica ausência de vulnerabilidades nem nível SLSA.')

add('oidc-delivery','build','Short-lived delivery identity|Identidad temporal de entrega|Identidade temporária de entrega',[
 n('job','workflow','Approved deployment job|Trabajo de despliegue aprobado|Tarefa de implantação aprovada','Protected environment + revision|Entorno protegido + revisión|Ambiente protegido + revisão'),
 n('issuer','issuer','Issue signed job identity|Emitir identidad firmada|Emitir identidade assinada','Issuer + audience + subject|Emisor + audiencia + sujeto|Emissor + audiência + sujeito'),
 n('trust','trust-policy','Provider validates claims|Proveedor valida atributos|Provedor valida atributos','Repository + ref + environment|Repositorio + ref + entorno|Repositório + ref + ambiente'),
 n('token','credential','Issue scoped access token|Emitir token de acceso acotado|Emitir token de acesso limitado','Short lifetime; narrow actions|Vigencia corta; acciones limitadas|Validade curta; ações limitadas'),
 n('deploy','deployer','Deploy accepted artifact|Desplegar artefacto aceptado|Implantar artefato aceito','Environment authorization required|Requiere autorización del entorno|Exige autorização do ambiente'),
 n('runtime','runtime','Authorized target environment|Entorno destino autorizado|Ambiente de destino autorizado','Audit principal + revision|Auditar identidad + revisión|Auditar identidade + revisão')],
 'job>issuer:trigger issuer>trust:credential trust>token:approved token>deploy:credential deploy>runtime:deploy',
 'OIDC exchanges a job identity for scoped access only after trust-policy validation. It does not replace deployment approval or artifact verification.|OIDC intercambia identidad por acceso acotado solo tras validar la confianza. No reemplaza la aprobación del despliegue ni la verificación del artefacto.|OIDC troca identidade por acesso limitado somente após validar a confiança. Não substitui aprovação de implantação nem verificação do artefato.')

add('iac-plan-apply','build','Reviewed infrastructure plan|Plan de infraestructura revisado|Plano de infraestrutura revisado',[
 n('source','repository','Versioned infrastructure inputs|Entradas de infraestructura versionadas|Entradas de infraestrutura versionadas','Code + variables + provider locks|Código + variables + proveedores|Código + variáveis + provedores'),
 n('plan','iac-plan','Saved execution plan|Plan de ejecución guardado|Plano de execução salvo','Sensitive artifact; limited access|Artefacto sensible; acceso limitado|Artefato sensível; acesso limitado'),
 n('approval','approver','Approve this exact plan|Aprobar este plan concreto|Aprovar este plano específico','Policy review before apply|Revisión de política antes de aplicar|Revisão de política antes de aplicar'),
 n('lock','state-lock','Acquire state lock|Adquirir bloqueo de estado|Adquirir bloqueio de estado','Backend must support locking|El backend debe soportar bloqueo|O backend deve suportar bloqueio'),
 n('apply','deployer','Apply approved saved plan|Aplicar plan guardado aprobado|Aplicar plano salvo aprovado','Abort stale or invalid plan|Abortar plan obsoleto o inválido|Abortar plano obsoleto ou inválido'),
 n('state','state-store','Persist actual resource mapping|Persistir mapa real de recursos|Persistir mapa real de recursos','Protected state + lock ownership|Estado protegido + dueño del bloqueo|Estado protegido + dono do bloqueio')],
 'source>plan:trigger plan>approval:evidence approval>lock:approved lock>apply:control apply>state:evidence',
 'The approval binds the saved plan, not a later recomputation. State locking prevents concurrent writers when supported; it does not make infrastructure changes transactional.|La aprobación corresponde al plan guardado, no a otro cálculo posterior. El bloqueo evita escritores simultáneos si está soportado; no vuelve transaccionales los cambios.|A aprovação corresponde ao plano salvo, não a outro cálculo posterior. O bloqueio evita escritores simultâneos quando suportado; não torna as alterações transacionais.',
 [(2,'iac-scope','workspace','Serialized infrastructure changes|Cambios de infraestructura serializados|Alterações de infraestrutura serializadas')])

add('immutable-promotion','delivery','Promote the same artifact|Promover el mismo artefacto|Promover o mesmo artefato',[
 n('registry','registry','Verified release candidate|Candidato de entrega verificado|Candidato de entrega verificado','Immutable digest D1|Digest inmutable D1|Digest imutável D1'),
 n('staging','runtime','Staging environment|Entorno de preproducción|Ambiente de pré-produção','Deploy digest D1|Desplegar digest D1|Implantar digest D1'),
 n('checks','smoke-check','Validate staged behavior|Validar comportamiento previo|Validar comportamento prévio','Compatibility + smoke evidence|Compatibilidad + pruebas básicas|Compatibilidade + testes básicos'),
 n('approve','approver','Authorize production promotion|Autorizar promoción a producción|Autorizar promoção à produção','Bind environment and digest D1|Vincular entorno y digest D1|Vincular ambiente e digest D1'),
 n('production','runtime','Production environment|Entorno de producción|Ambiente de produção','Deploy the same digest D1|Desplegar el mismo digest D1|Implantar o mesmo digest D1'),
 n('record','release-record','Record effective deployment|Registrar despliegue efectivo|Registrar implantação efetiva','Digest + config + observed health|Digest + configuración + salud|Digest + configuração + saúde')],
 'registry>staging:artifact staging>checks:trigger checks>approve:evidence approve>production:approved registry>production:artifact production>record:evidence',
 'Promotion changes authorization and environment configuration, not artifact bytes. A mutable tag is insufficient evidence that staging and production run the same build.|La promoción cambia autorización y configuración, no los bytes del artefacto. Una etiqueta mutable no demuestra que preproducción y producción ejecuten la misma construcción.|A promoção altera autorização e configuração, não os bytes do artefato. Uma tag mutável não comprova que pré-produção e produção executam a mesma compilação.',
 [(2,'env-scope','prod','Production authorization boundary|Límite de autorización productiva|Limite de autorização produtiva')])

add('gitops-reconciliation','delivery','Continuous GitOps reconciliation|Reconciliación continua GitOps|Reconciliação contínua GitOps',[
 n('desired','desired-state','Reviewed desired state|Estado deseado revisado|Estado desejado revisado','Versioned manifest + digest|Manifiesto versionado + digest|Manifesto versionado + digest'),
 n('controller','reconciler','Pull and reconcile continuously|Obtener y reconciliar continuamente|Obter e reconciliar continuamente','Bounded permissions + retry policy|Permisos acotados + reintentos|Permissões limitadas + tentativas'),
 n('runtime','runtime','Observed runtime state|Estado de ejecución observado|Estado de execução observado','Actual revision and health|Revisión real y salud|Revisão real e saúde'),
 n('drift','drift-detector','Compare desired and actual|Comparar deseado y real|Comparar desejado e real','Report differences and failures|Reportar diferencias y fallos|Relatar diferenças e falhas'),
 n('review','reviewer','Review recovery change|Revisar cambio de recuperación|Revisar alteração de recuperação','Revert or forward-fix in Git|Revertir o corregir en Git|Reverter ou corrigir no Git'),
 n('record','release-record','Record reconciliation result|Registrar resultado de reconciliación|Registrar resultado da reconciliação','Desired revision is not health|Revisión deseada no equivale a salud|Revisão desejada não equivale a saúde')],
 'controller>desired:read desired>controller:commit controller>runtime:reconcile runtime>drift:evidence desired>drift:read drift>controller:evidence drift>review:evidence review>desired:commit runtime>record:evidence',
 'The controller pulls desired state and observes actual state repeatedly. Recovery must update the declared source; an out-of-band edit may be undone by reconciliation.|El controlador obtiene el estado deseado y observa el real repetidamente. La recuperación debe actualizar la fuente declarada; un cambio externo puede ser deshecho por reconciliación.|O controlador obtém o estado desejado e observa o real repetidamente. A recuperação deve atualizar a fonte declarada; uma alteração externa pode ser desfeita pela reconciliação.')

add('blue-green-release','delivery','Blue-green with verified switch|Blue-green con cambio validado|Blue-green com troca validada',[
 n('router','router','Production traffic selector|Selector de tráfico productivo|Seletor de tráfego produtivo','Blue active until promotion|Azul activo hasta promoción|Azul ativo até promoção'),
 n('preview','preview','Restricted preview traffic|Tráfico de previsualización limitado|Tráfego de prévia restrito','Separate preview endpoint|Acceso de previsualización separado|Acesso de prévia separado'),
 n('blue','stable','Blue: current stable revision|Azul: revisión estable vigente|Azul: revisão estável vigente','Keep during switch propagation|Conservar durante propagación|Preservar durante propagação'),
 n('green','candidate','Green: ready candidate|Verde: candidato preparado|Verde: candidato preparado','Same production dependencies|Mismas dependencias productivas|Mesmas dependências produtivas'),
 n('check','analysis','Validate before promotion|Validar antes de promover|Validar antes de promover','Readiness + preview checks|Preparación + pruebas previas|Prontidão + testes prévios'),
 n('approve','approver','Authorize traffic switch|Autorizar cambio de tráfico|Autorizar troca de tráfego','Switch selector after acceptance|Cambiar selector tras aceptación|Alterar seletor após aceitação'),
 n('observe','metrics','Observe after promotion|Observar después de promover|Observar após promover','Health during drain window|Salud durante ventana de drenaje|Saúde durante janela de drenagem'),
 n('rollback','rollback','Restore blue when compatible|Restaurar azul si es compatible|Restaurar azul se compatível','Retain capacity + data compatibility|Conservar capacidad y compatibilidad|Preservar capacidade e compatibilidade')],
 'router>blue:traffic preview>green:traffic green>check:evidence check>approve:approved approve>router:control:Green|Verde|Verde green>observe:evidence observe>rollback:rejected rollback>router:rollback',
 'The dashed control route changes the selector; it is not application traffic. Keep the old revision during propagation and verify shared-data compatibility before rollback.|La ruta de control cambia el selector; no es tráfico de aplicación. Conserva la revisión anterior durante propagación y verifica compatibilidad de datos antes de revertir.|A rota de controle altera o seletor; não é tráfego da aplicação. Preserve a revisão anterior durante propagação e verifique compatibilidade de dados antes de reverter.',
 [(1,'rollout-scope','versions','Coexisting release revisions|Revisiones de entrega coexistentes|Revisões de entrega coexistentes')])

add('canary-analysis','delivery','Canary with explicit analysis|Canary con análisis explícito|Canary com análise explícita',[
 n('router','router','Weighted application traffic|Tráfico de aplicación ponderado|Tráfego de aplicação ponderado','Example step: stable 90%, canary 10%|Paso de ejemplo: estable 90%, canary 10%|Etapa de exemplo: estável 90%, canary 10%'),
 n('analysis','analysis','Evaluate rollout evidence|Evaluar evidencia del despliegue|Avaliar evidência da implantação','Window + minimum sample + limits|Ventana + muestra mínima + límites|Janela + amostra mínima + limites'),
 n('stable','stable','Stable application revision|Revisión estable de aplicación|Revisão estável da aplicação','Baseline for comparison|Referencia de comparación|Referência de comparação'),
 n('canary','candidate','Canary application revision|Revisión candidata canary|Revisão candidata canary','Limited exposure during analysis|Exposición limitada durante análisis|Exposição limitada durante análise'),
 n('metrics','metrics','Compare candidate and baseline|Comparar candidato y referencia|Comparar candidato e referência','Errors + latency + business signal|Errores + latencia + señal de negocio|Erros + latência + sinal de negócio'),
 n('rollback','rollback','Abort or pause rollout|Abortar o pausar despliegue|Abortar ou pausar implantação','Failure or inconclusive evidence|Fallo o evidencia inconclusa|Falha ou evidência inconclusiva')],
 'router>stable:traffic:90% router>canary:traffic:10% stable>metrics:evidence canary>metrics:evidence metrics>analysis:evidence analysis>router:approved analysis>rollback:rejected rollback>router:rollback',
 'Traffic weight needs a capable router; replica ratio is only an approximation. Advance only on accepted evidence; failures and inconclusive windows follow explicit policies.|El peso de tráfico requiere un enrutador capaz; la proporción de réplicas solo aproxima. Avanza con evidencia aceptada; fallos y ventanas inconclusas siguen políticas explícitas.|O peso de tráfego exige roteador compatível; a proporção de réplicas apenas aproxima. Avance com evidência aceita; falhas e janelas inconclusivas seguem políticas explícitas.')

add('feature-flag-release','operations','Separate deployment from exposure|Separar despliegue y exposición|Separar implantação e exposição',[
 n('runtime','runtime','Deployed application revision|Revisión de aplicación desplegada|Revisão de aplicação implantada','New behavior starts disabled|Nueva función inicia deshabilitada|Novo recurso inicia desativado'),
 n('flag','flag','Versioned feature configuration|Configuración funcional versionada|Configuração de recurso versionada','Owner + default + expiry|Responsable + valor base + vigencia|Responsável + padrão + validade'),
 n('policy','policy','Authorize exposure change|Autorizar cambio de exposición|Autorizar alteração de exposição','Reviewed scope and fallback|Alcance y alternativa revisados|Escopo e alternativa revisados'),
 n('cohort','cohort','Deterministic target cohort|Cohorte objetivo determinista|Grupo alvo determinístico','Stable assignment per subject|Asignación estable por sujeto|Atribuição estável por sujeito'),
 n('metrics','metrics','Measure exposed behavior|Medir comportamiento expuesto|Medir comportamento exposto','Compare control and exposed cohort|Comparar control y cohorte expuesta|Comparar controle e grupo exposto'),
 n('rollback','rollback','Disable the new behavior|Deshabilitar la nueva función|Desativar o novo recurso','Does not undo data side effects|No deshace efectos sobre datos|Não desfaz efeitos sobre dados')],
 'policy>flag:approved flag>runtime:control runtime>cohort:traffic cohort>metrics:evidence metrics>rollback:rejected rollback>flag:rollback',
 'Deployment and feature exposure are separate decisions. A flag is not an authorization boundary; disabling it does not reverse data already written.|Despliegue y exposición funcional son decisiones separadas. Una bandera no es un límite de autorización; deshabilitarla no revierte datos ya escritos.|Implantação e exposição de recurso são decisões separadas. Um sinalizador não é limite de autorização; desativá-lo não reverte dados já gravados.')

add('expand-contract-schema','operations','Expand, migrate and contract|Expandir, migrar y contraer|Expandir, migrar e contrair',[
 n('expand','migration','Expand schema compatibly|Expandir esquema compatible|Expandir esquema compatível','Add fields before removing old ones|Agregar campos antes de retirar|Adicionar campos antes de remover'),
 n('compatible','schema-check','Validate old and new readers|Validar lectores antiguos y nuevos|Validar leitores antigos e novos','Backward-compatible rollout window|Ventana de despliegue compatible|Janela de implantação compatível'),
 n('deploy','deployer','Roll out compatible application|Desplegar aplicación compatible|Implantar aplicação compatível','Support both schema versions|Soportar ambas versiones de esquema|Suportar ambas as versões de esquema'),
 n('backfill-job','backfill','Migrate retained records|Migrar registros existentes|Migrar registros existentes','Bounded batches + progress markers|Lotes acotados + marcas de avance|Lotes limitados + marcas de avanço'),
 n('validate','check-gate','Verify migration completion|Verificar migración completa|Verificar migração completa','Reconcile data + retire old readers|Conciliar datos + retirar lectores|Conciliar dados + retirar leitores'),
 n('contract','migration','Contract after safe window|Contraer tras ventana segura|Contrair após janela segura','Remove obsolete schema last|Retirar esquema obsoleto al final|Remover esquema obsoleto por último')],
 'expand>compatible:trigger compatible>deploy:approved deploy>backfill-job:trigger backfill-job>validate:evidence validate>contract:approved',
 'Application rollback is valid only while the old schema contract remains supported. Destructive contraction requires separate approval and a recovery plan.|Revertir la aplicación solo es válido mientras el contrato de esquema anterior siga soportado. La contracción destructiva requiere aprobación y plan de recuperación separados.|Reverter a aplicação só é válido enquanto o contrato anterior de esquema for suportado. A contração destrutiva exige aprovação e plano de recuperação separados.')

add('ephemeral-preview','operations','Bounded preview environments|Entornos de previsualización acotados|Ambientes de prévia limitados',[
 n('request','pull-request','Request an isolated preview|Solicitar previsualización aislada|Solicitar prévia isolada','Approved revision + owner|Revisión aprobada + responsable|Revisão aprovada + responsável'),
 n('ttl','ttl','Bound lifetime and resource use|Limitar vigencia y recursos|Limitar duração e recursos','Quota + expiry + cleanup owner|Cuota + vigencia + responsable|Cota + validade + responsável'),
 n('runtime','runtime','Isolated disposable environment|Entorno aislado desechable|Ambiente isolado descartável','Synthetic data; scoped identity|Datos sintéticos; identidad acotada|Dados sintéticos; identidade limitada'),
 n('preview','preview','Authenticated preview endpoint|Acceso de previsualización autenticado|Acesso de prévia autenticado','No public production secrets|Sin secretos productivos expuestos|Sem segredos produtivos expostos'),
 n('tests','test-suite','Validate candidate behavior|Validar comportamiento candidato|Validar comportamento candidato','Record results before teardown|Registrar resultados antes de retirar|Registrar resultados antes de remover'),
 n('cleanup','cleanup','Reconcile cleanup to completion|Conciliar limpieza hasta terminar|Conciliar limpeza até concluir','Expiry or closed request; retry|Vigencia o cierre; reintentar|Validade ou fechamento; repetir')],
 'request>runtime:deploy ttl>runtime:control runtime>preview:traffic preview>tests:trigger tests>cleanup:evidence ttl>cleanup:control cleanup>runtime:control',
 'Preview environments have bounded identities, data and lifetime. Closing a request is a cleanup trigger, not proof that resources were removed; verify completion.|Los entornos previos tienen identidad, datos y vigencia acotados. Cerrar una solicitud inicia limpieza, pero no demuestra eliminación; verifica que termine.|Ambientes de prévia têm identidade, dados e duração limitados. Fechar uma solicitação inicia limpeza, mas não comprova remoção; verifique a conclusão.')

add('release-recovery','operations','Audited release recovery|Recuperación de entrega auditada|Recuperação de entrega auditada',[
 n('alert','alert','Detect release regression|Detectar regresión de entrega|Detectar regressão de entrega','Correlate deployment and symptoms|Correlacionar despliegue y síntomas|Correlacionar implantação e sintomas'),
 n('incident','incident','Assign incident ownership|Asignar responsable del incidente|Atribuir responsável pelo incidente','Timeline + impact + decision log|Cronología + impacto + decisiones|Cronologia + impacto + decisões'),
 n('runbook','runbook','Select compatible recovery path|Elegir recuperación compatible|Escolher recuperação compatível','Rollback or forward-fix|Reversión o corrección hacia adelante|Reversão ou correção adiante'),
 n('approval','approver','Authorize bounded recovery|Autorizar recuperación acotada|Autorizar recuperação limitada','Check data and config compatibility|Verificar compatibilidad de datos|Verificar compatibilidade de dados'),
 n('artifact','artifact','Retained known-good version|Versión válida anterior retenida|Versão válida anterior preservada','Verified digest + configuration|Digest verificado + configuración|Digest verificado + configuração'),
 n('recover','recovery','Execute selected recovery|Ejecutar recuperación elegida|Executar recuperação escolhida','Reconcile desired state if GitOps|Conciliar estado deseado si GitOps|Conciliar estado desejado se GitOps'),
 n('smoke','smoke-check','Verify effective restoration|Verificar restauración efectiva|Verificar restauração efetiva','Health + business checks|Salud + controles de negocio|Saúde + verificações de negócio'),
 n('record','release-record','Record recovered state|Registrar estado recuperado|Registrar estado recuperado','Evidence before incident closure|Evidencia antes de cerrar incidente|Evidência antes de fechar incidente')],
 'alert>incident:evidence incident>runbook:trigger runbook>approval:control approval>recover:approved artifact>recover:artifact recover>smoke:rollback smoke>record:evidence',
 'A rollback command is not proof of recovery. Check effective state and user-facing behavior; preserve evidence and follow up on the underlying cause.|Una orden de reversión no prueba recuperación. Verifica estado efectivo y comportamiento para usuarios; conserva evidencia y revisa la causa de fondo.|Um comando de reversão não comprova recuperação. Verifique estado efetivo e comportamento para usuários; preserve evidência e revise a causa original.')


TITLES={slug:t(spec["title"]) for slug,spec in SCENARIOS.items()}
VIEWS={slug:spec["view"] for slug,spec in SCENARIOS.items()}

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
                gap=sy+210+(ty-sy-210)*0.5;points=[(sx+190,gap),(tx+190,gap)]
                if slug=='gitops-reconciliation':
                    # Opposing observations need separate lanes and card ports.
                    anchor=0.35 if sc else 0.65
                    gap=sy+260+(25 if sc==0 else 0)
                    points=[(sx+380*anchor,gap),(tx+380*anchor,gap)]
                    extra=f'exitX={anchor};exitY=1;entryX={anchor};entryY=0;'
        else:
            side=gutter if sc==0 else 1000-gutter
            extra=f'exitX={0 if sc==0 else 1};exitY=0.5;entryX={0 if tc==0 else 1};entryY=0.5;'
            if sc==tc:points=[(side,sy+105),(side,ty+105)]
            else:
                gap=ty-20-7*(index%4);entry=0.3+0.2*(index%3);points=[(side,sy+105),(side,gap),(tx+380*entry,gap)]
                extra=f'exitX={0 if sc==0 else 1};exitY=0.5;entryX={entry};entryY=0;'
        g.edge(f'flow-{index}',source,target,kind,label,points=points,extra=extra)
    note(g,slug,y)



BUILDERS={slug:partial(build,slug) for slug in SCENARIOS}
