"""Reusable composition blocks, not replacements for technical notations."""
from icons_catalog import tr

CATEGORIES = {
    'profiles': tr('Profiles and contracts', 'Fichas y contratos', 'Fichas e contratos'),
    'workspaces': tr('Composition workspaces', 'Espacios de composición', 'Espaços de composição'),
    'review': tr('Decisions and review', 'Decisiones y revisión', 'Decisões e revisão'),
    'presentation': tr('Presentation and technology', 'Presentación y tecnología', 'Apresentação e tecnologia'),
}

def field(en, es, pt, ven, ves, vpt):
    return (tr(en, es, pt), tr(ven, ves, vpt))

BLOCKS = {
    'technology-profile': dict(category='profiles', title=tr('Technology profile','Ficha de tecnología','Ficha de tecnologia'), icon='brand-postgresql', accent='teal', fields=[
        field('Technology','Tecnología','Tecnologia','PostgreSQL','PostgreSQL','PostgreSQL'),
        field('Purpose','Propósito','Finalidade','Transactional storage','Datos transaccionales','Dados transacionais'),
        field('Version / owner','Versión / equipo','Versão / equipe','Specify / Data team','Indicar / Equipo de datos','Informar / Equipe de dados')]),
    'service-contract': dict(category='profiles', title=tr('Service contract','Contrato de servicio','Contrato de serviço'), icon='concept-server-cog', accent='purple', fields=[
        field('Responsibility','Responsabilidad','Atribuição','Accept orders','Aceptar pedidos','Aceitar pedidos'),
        field('Interface','Interfaz','Interface','HTTP / JSON','HTTP / JSON','HTTP / JSON'),
        field('Owner','Equipo','Equipe','Commerce team','Equipo de comercio','Equipe de comércio')]),
    'data-product': dict(category='profiles', title=tr('Data product','Producto de datos','Produto de dados'), icon='concept-table-properties', accent='teal', fields=[
        field('Grain','Granularidad','Granularidade','One row per order','Una fila por pedido','Uma linha por pedido'),
        field('Refresh','Actualización','Atualização','Daily / specify cutoff','Diaria / indicar corte','Diária / informar corte'),
        field('Access','Acceso','Acesso','Approved analysts','Analistas autorizados','Analistas autorizados')]),
    'event-contract': dict(category='profiles', title=tr('Event contract','Contrato de evento','Contrato de evento'), icon='concept-webhook', accent='cyan', fields=[
        field('Event / schema','Evento / esquema','Evento / esquema','OrderAccepted / v1','PedidoAceptado / v1','PedidoAceito / v1'),
        field('Identity','Identidad','Identidade','eventId + orderId','eventId + orderId','eventId + orderId'),
        field('Delivery','Entrega','Entrega','Redelivery possible','Puede haber reentrega','Pode haver reentrega')]),
    'agent-profile': dict(category='profiles', title=tr('Agent boundaries','Límites del agente','Limites do agente'), icon='concept-bot', accent='purple', fields=[
        field('Objective','Objetivo','Objetivo','Draft a support reply','Proponer una respuesta','Propor uma resposta'),
        field('Tools','Herramientas','Ferramentas','Read approved sources','Leer fuentes autorizadas','Ler fontes autorizadas'),
        field('Stop / approval','Parada / permiso','Parada / permissão','Human approves sending','Persona aprueba el envío','Pessoa aprova o envio')]),
    'dependency-profile': dict(category='profiles', title=tr('External dependency','Dependencia externa','Dependência externa'), icon='concept-plug', accent='slate', fields=[
        field('Provider','Proveedor','Fornecedor','Delivery partner','Socio de entregas','Parceiro de entregas'),
        field('Contract','Contrato','Contrato','HTTPS / timeout defined','HTTPS / espera definida','HTTPS / espera definida'),
        field('Fallback','Alternativa','Alternativa','Queue for later review','Encolar para revisión','Enfileirar para revisão')]),
    'platform-workspace': dict(category='workspaces', title=tr('Platform workspace','Espacio de plataforma','Espaço de plataforma'), icon='concept-layers', accent='cyan', lanes=[tr('Application services','Servicios de aplicación','Serviços de aplicação'),tr('Data services','Servicios de datos','Serviços de dados')]),
    'environment-pair': dict(category='workspaces', title=tr('Environment comparison','Comparación de entornos','Comparação de ambientes'), icon='concept-git-branch', accent='blue', lanes=[tr('Current environment','Entorno actual','Ambiente atual'),tr('Target environment','Entorno objetivo','Ambiente de destino')]),
    'delivery-board': dict(category='workspaces', title=tr('Delivery board','Tablero de entrega','Quadro de entrega'), icon='concept-workflow', accent='cyan', lanes=[tr('Plan','Planificar','Planejar'),tr('Build','Construir','Construir'),tr('Verify','Verificar','Verificar')]),
    'decision-record': dict(category='review', title=tr('Architecture decision','Decisión de arquitectura','Decisão de arquitetura'), icon='concept-lightbulb', accent='purple', fields=[
        field('Context','Contexto','Contexto','Decouple order processing','Separar el procesamiento','Separar o processamento'),
        field('Decision','Decisión','Decisão','Use asynchronous events','Usar eventos asíncronos','Usar eventos assíncronos'),
        field('Trade-off','Consecuencia','Consequência','Handle duplicates','Controlar duplicados','Controlar duplicatas')]),
    'risk-card': dict(category='review', title=tr('Risk assessment','Evaluación de riesgo','Avaliação de risco'), icon='concept-shield-alert', accent='rose', fields=[
        field('Risk','Riesgo','Risco','Provider unavailable','Proveedor no disponible','Fornecedor indisponível'),
        field('Impact','Impacto','Impacto','Delayed order delivery','Entrega de pedidos tardía','Entrega de pedidos tardia'),
        field('Mitigation','Mitigación','Mitigação','Bounded retry + review','Reintentos acotados','Tentativas limitadas')]),
    'assumption-card': dict(category='review', title=tr('Assumption to validate','Supuesto por validar','Premissa a validar'), icon='concept-circle-help', accent='amber', fields=[
        field('Assumption','Supuesto','Premissa','Peak load fits capacity','El pico cabe en capacidad','O pico cabe na capacidade'),
        field('Evidence','Evidencia','Evidência','Load test pending','Prueba de carga pendiente','Teste de carga pendente'),
        field('Review date','Fecha de revisión','Data de revisão','Set owner and date','Indicar equipo y fecha','Informar equipe e data')]),
    'review-checklist': dict(category='review', title=tr('Review checklist','Lista de revisión','Lista de revisão'), icon='concept-list-checks', accent='teal', checks=[tr('Interfaces documented','Interfaces documentadas','Interfaces documentadas'),tr('Failure paths reviewed','Fallos revisados','Falhas revisadas'),tr('Ownership assigned','Responsables asignados','Responsáveis definidos')]),
    'metric-card': dict(category='review', title=tr('Measurement card','Ficha de medición','Ficha de medição'), icon='concept-gauge', accent='amber', fields=[
        field('Metric','Métrica','Métrica','Request latency p95','Latencia de petición p95','Latência de requisição p95'),
        field('Value / unit','Valor / unidad','Valor / unidade','Pending / milliseconds','Pendiente / milisegundos','Pendente / milissegundos'),
        field('Window / source','Ventana / fuente','Janela / fonte','Specify period and query','Indicar período y consulta','Informar período e consulta')]),
    'diagram-header': dict(category='presentation', title=tr('Diagram context','Contexto del diagrama','Contexto do diagrama'), icon='concept-presentation', accent='purple', layout='header'),
    'technology-strip': dict(category='presentation', title=tr('Technology stack','Tecnologías utilizadas','Tecnologias utilizadas'), icon='concept-component', accent='blue', layout='strip', technologies=['brand-dotnetcore','brand-postgresql','brand-docker']),
}

SCENARIOS = {
    'service-and-event': (tr('Service and event contracts','Contratos de servicio y evento','Contratos de serviço e evento'), ['service-contract','event-contract']),
    'data-and-technology': (tr('Data product and technology','Producto de datos y tecnología','Produto de dados e tecnologia'), ['data-product','technology-profile']),
    'agent-and-dependency': (tr('Agent scope and dependency','Alcance del agente y dependencia','Escopo do agente e dependência'), ['agent-profile','dependency-profile']),
    'platform-composition': (tr('Composing a platform','Composición de una plataforma','Composição de uma plataforma'), ['platform-workspace']),
    'environment-comparison': (tr('Comparing environments','Comparación de entornos','Comparação de ambientes'), ['environment-pair']),
    'delivery-review': (tr('Delivery and review','Entrega y revisión','Entrega e revisão'), ['delivery-board','review-checklist']),
    'decision-and-risk': (tr('Decision, risk and assumption','Decisión, riesgo y supuesto','Decisão, risco e premissa'), ['decision-record','risk-card','assumption-card']),
    'presentation-and-measurement': (tr('Context, stack and measurement','Contexto, tecnologías y medición','Contexto, tecnologias e medição'), ['diagram-header','technology-strip','metric-card']),
}
