"""Sixteen fictional security design reviews; native cells remain editable."""
from build_uml import tr

TITLES = {
    "threat-model": tr("Data and trust boundaries", "Datos y límites de confianza", "Dados e limites de confiança"),
    "stride-analysis": tr("STRIDE threat review", "Revisión de amenazas STRIDE", "Revisão de ameaças STRIDE"),
    "attack-tree": tr("Attack tree", "Árbol de ataque", "Árvore de ataque"),
    "risk-treatment": tr("Risk treatment", "Tratamiento del riesgo", "Tratamento de risco"),
    "identity-lifecycle": tr("Identity lifecycle", "Ciclo de vida de identidad", "Ciclo de vida da identidade"),
    "authorization-code": tr("OAuth code with PKCE", "Código OAuth con PKCE", "Código OAuth com PKCE"),
    "passkey-authentication": tr("Passkey authentication", "Autenticación con passkey", "Autenticação com passkey"),
    "access-policy": tr("Contextual authorization", "Autorización contextual", "Autorização contextual"),
    "zero-trust": tr("Zero Trust control plane", "Plano de control Zero Trust", "Plano de controle Zero Trust"),
    "service-mtls": tr("Service identity and mTLS", "Identidad de servicio y mTLS", "Identidade de serviço e mTLS"),
    "network-segmentation": tr("Layered segmentation", "Segmentación por capas", "Segmentação em camadas"),
    "secret-rotation": tr("Secret rotation", "Rotación de secretos", "Rotação de segredos"),
    "detection-pipeline": tr("Detection and triage", "Detección y clasificación", "Detecção e triagem"),
    "incident-response": tr("Incident response", "Respuesta a incidentes", "Resposta a incidentes"),
    "recovery-assurance": tr("Recovery assurance", "Verificación de recuperación", "Verificação de recuperação"),
    "software-supply-chain": tr("Software supply chain", "Cadena de suministro de software", "Cadeia de suprimentos de software"),
}
VIEWS = {slug: view for view, slugs in {
    "threats": list(TITLES)[:4], "identity": list(TITLES)[4:8],
    "zero-trust": list(TITLES)[8:12], "operations": list(TITLES)[12:],
}.items() for slug in slugs}


def note(g, text, y, title=None):
    g.vertex("review-note", "", 40,y,920,130,f"rounded=1;arcSize=8;strokeColor={g.line};fillColor={g.fill};",kind="decoration")
    g.text("review-title",title or tr("REVIEW CHECKPOINT", "PUNTO DE REVISIÓN", "PONTO DE REVISÃO"),60,y+14,880,30,18,extra=f"fontStyle=1;fontColor={g.muted};")
    g.text("review-body",text,60,y+50,880,62,20)


def card(g, kind, ident, name, x,y,detail="",w=380,parent="1"):
    return g.node(kind,ident,name,x,y,w,190,parent,detail)


def chain(g, rows, legend):
    """Alternating review rows keep native arrows readable at README width."""
    for i,(kind,ident,name,detail) in enumerate(rows):
        y=190+i*285
        x=80 if i%2==0 else 540
        card(g,kind,ident,name,x,y,detail)
        g.text(f"step-{i}",f"{i+1:02}",460 if i%2==0 else 480,y+65,60,50,28,extra=f"fontStyle=1;fontColor={g.muted};")
        if i:
            before=rows[i-1][1];prevx=270 if (i-1)%2==0 else 730
            newx=x+190
            g.edge(f"flow-{i}",before,ident,"control-flow",points=[(prevx,y-48),(newx,y-48)],
                   extra="exitX=0.5;exitY=1;entryX=0.5;entryY=0;")
    note(g,legend,190+len(rows)*285)


def threat_model(g):
    g.node("trust-boundary","internet",tr("Untrusted client", "Cliente no confiable", "Cliente não confiável"),60,185,880,270)
    g.node("dfd-entity","customer",tr("Customer browser", "Navegador del cliente", "Navegador do cliente"),355,115,280,120,"internet")
    g.node("trust-boundary","platform",tr("Application boundary", "Límite de aplicación", "Limite da aplicação"),60,585,880,570)
    g.node("dfd-process","api",tr("Validate order", "Validar pedido", "Validar pedido"),330,120,220,150,"platform")
    g.node("dfd-store","orders",tr("Orders", "Pedidos", "Pedidos"),300,380,280,110,"platform")
    g.edge("crossing","customer","api","data-flow",tr("Order data · HTTPS\nValidate identity + input", "Datos del pedido · HTTPS\nValidar identidad + entrada", "Dados do pedido · HTTPS\nValidar identidade + entrada"),extra="exitX=0.5;exitY=1;entryX=0.5;entryY=0;")
    g.get("crossing").set("trustCrossing","internet/platform")
    g.edge("store-write","api","orders","data-flow",tr("Authorized write", "Escritura autorizada", "Escrita autorizada"))
    card(g,"threat","spoof",tr("Identity spoofing", "Suplantación de identidad", "Falsificação de identidade"),60,1255,tr("Review assumption A1", "Revisar supuesto A1", "Revisar premissa A1"))
    card(g,"control","verify",tr("Validate issuer + audience", "Validar emisor + audiencia", "Validar emissor + público"),560,1255,tr("Enforce at the API", "Aplicar en la API", "Aplicar na API"))
    g.edge("mitigation","verify","spoof","mitigates",tr("reduces", "reduce", "reduz"))
    note(g,tr("Dashed borders are trust boundaries. Arrows carry data, not implicit trust.\nA control is a design intention until its behavior is tested.","Los bordes discontinuos delimitan confianza. Las flechas transportan datos.\nUn control representa una intención hasta que se pruebe su comportamiento.","Bordas tracejadas delimitam confiança. Setas transportam dados.\nUm controle representa uma intenção até seu comportamento ser testado."),1545)


def stride(g):
    rows=[
        (tr("S · Spoofing", "S · Suplantación", "S · Falsificação"),tr("False user identity", "Identidad de usuario falsa", "Identidade de usuário falsa"),tr("Verify authentication", "Verificar autenticación", "Verificar autenticação"),"mfa"),
        (tr("T · Tampering", "T · Manipulación", "T · Adulteração"),tr("Altered order fields", "Campos del pedido alterados", "Campos do pedido alterados"),tr("Validate integrity", "Validar integridad", "Validar integridade"),"control"),
        (tr("R · Repudiation", "R · Repudio", "R · Repúdio"),tr("Disputed transaction", "Transacción disputada", "Transação contestada"),tr("Protect audit evidence", "Proteger evidencia de auditoría", "Proteger evidência de auditoria"),"evidence"),
        (tr("I · Disclosure", "I · Divulgación", "I · Divulgação"),tr("Exposed customer data", "Datos de clientes expuestos", "Dados de clientes expostos"),tr("Minimize + restrict data", "Minimizar + restringir datos", "Minimizar + restringir dados"),"control"),
        (tr("D · Denial of service", "D · Denegación de servicio", "D · Negação de serviço"),tr("Exhausted API capacity", "Capacidad de API agotada", "Capacidade da API esgotada"),tr("Quotas + capacity plan", "Cuotas + plan de capacidad", "Cotas + plano de capacidade"),"api-gateway"),
        (tr("E · Privilege elevation", "E · Elevación de privilegios", "E · Elevação de privilégio"),tr("Unauthorized admin action", "Acción administrativa indebida", "Ação administrativa indevida"),tr("Check each permission", "Verificar cada permiso", "Verificar cada permissão"),"permission"),
    ]
    for i,(name,detail,control,kind) in enumerate(rows):
        y=185+i*265
        card(g,"threat",f"threat-{i}",name,40,y,detail)
        card(g,kind,f"control-{i}",control,580,y,tr("Candidate mitigation", "Mitigación propuesta", "Mitigação proposta"))
        g.edge(f"mitigate-{i}",f"control-{i}",f"threat-{i}","mitigates",tr("mitigates", "mitiga", "mitiga"))
    note(g,tr("STRIDE classifies threats; it does not calculate risk or prove coverage.\nReview each component, flow and trust crossing in its actual context.","STRIDE clasifica amenazas; no calcula riesgo ni demuestra cobertura.\nRevisa cada componente, flujo y cruce de confianza en su contexto real.","STRIDE classifica ameaças; não calcula risco nem comprova cobertura.\nRevise cada componente, fluxo e limite de confiança no contexto real."),1800)


def attack_tree(g):
    card(g,"threat","goal",tr("Unauthorized order change", "Cambio de pedido no autorizado", "Alteração de pedido indevida"),310,185,w=380)
    g.node("or-gate","any-path",tr("OR · any path", "O · cualquier ruta", "OU · qualquer rota"),410,460)
    card(g,"threat","stolen-session",tr("Abused active session", "Sesión activa utilizada mal", "Sessão ativa usada indevidamente"),40,675)
    card(g,"threat","access-bypass",tr("Broken access control", "Falla de control de acceso", "Falha de controle de acesso"),580,675)
    g.node("and-gate","all-conditions",tr("AND · both", "Y · ambas", "E · ambas"),680,950)
    card(g,"vulnerability","missing-check",tr("Missing ownership check", "Sin verificación de propietario", "Sem verificação de proprietário"),40,1170)
    card(g,"threat","reachable",tr("Sensitive action reachable", "Acción sensible accesible", "Ação sensível acessível"),580,1170)
    for ident,source,target in [("goal-any","goal","any-path"),("option-one","any-path","stolen-session"),("option-two","any-path","access-bypass"),("requires-all","access-bypass","all-conditions"),("condition-one","all-conditions","missing-check"),("condition-two","all-conditions","reachable")]:
        g.edge(ident,source,target,"depends-on")
    note(g,tr("Read top to bottom: a goal depends on its children. OR needs any child;\nAND needs every child. This qualitative tree has no probability scores.","Lee de arriba abajo: la meta depende de sus hijos. O requiere cualquiera;\nY requiere todos. Este árbol cualitativo no asigna probabilidades.","Leia de cima para baixo: a meta depende dos filhos. OU exige qualquer um;\nE exige todos. Esta árvore qualitativa não atribui probabilidades."),1475)


def risk_treatment(g):
    chain(g,[
        ("resource","asset",tr("Order history", "Historial de pedidos", "Histórico de pedidos"),tr("Owner: commerce team", "Responsable: equipo comercial", "Responsável: equipe comercial")),
        ("vulnerability","finding",tr("Missing ownership check", "Sin verificación de propietario", "Sem verificação de proprietário"),tr("Evidence: review R-17", "Evidencia: revisión R-17", "Evidência: revisão R-17")),
        ("risk","assessment",tr("Unauthorized disclosure", "Divulgación no autorizada", "Divulgação não autorizada"),tr("Impact + likelihood review", "Revisar impacto + probabilidad", "Revisar impacto + probabilidade")),
        ("control","treatment",tr("Enforce resource ownership", "Verificar propiedad del recurso", "Verificar propriedade do recurso"),tr("Owner + due date required", "Requiere responsable + fecha", "Exige responsável + prazo")),
        ("evidence","test-evidence",tr("Cross-account negative test", "Prueba negativa entre cuentas", "Teste negativo entre contas"),tr("Record scope and result", "Registrar alcance y resultado", "Registrar escopo e resultado")),
        ("residual-risk","residual",tr("Owner reviews residual risk", "Responsable revisa riesgo residual", "Responsável revisa risco residual"),tr("Accept, improve or avoid", "Aceptar, mejorar o evitar", "Aceitar, melhorar ou evitar")),
    ],tr("The example does not assign a numeric risk score or record acceptance.\nThe accountable owner must assess evidence and revisit assumptions.","El ejemplo no asigna un puntaje de riesgo ni registra una aceptación.\nEl responsable debe evaluar la evidencia y revisar los supuestos.","O exemplo não atribui pontuação de risco nem registra uma aceitação.\nO responsável deve avaliar as evidências e revisar as premissas."))


def identity_lifecycle(g):
    chain(g,[
        ("person","joiner",tr("Joiner request", "Solicitud de alta", "Solicitação de admissão"),tr("Verified HR source", "Fuente de RR. HH. verificada", "Fonte de RH verificada")),
        ("role","approve",tr("Approve minimum access", "Aprobar acceso mínimo", "Aprovar acesso mínimo"),tr("Manager + resource owner", "Jefatura + dueño del recurso", "Gestor + dono do recurso")),
        ("identity-provider","provision",tr("Provision identity + MFA", "Crear identidad + MFA", "Criar identidade + MFA"),tr("No shared accounts", "Sin cuentas compartidas", "Sem contas compartilhadas")),
        ("permission","mover",tr("Role change: recalculate", "Cambio de rol: recalcular", "Mudança de papel: recalcular"),tr("Remove obsolete grants", "Retirar permisos obsoletos", "Remover permissões obsoletas")),
        ("session","leaver",tr("Leaver: revoke access", "Baja: revocar acceso", "Saída: revogar acesso"),tr("Sessions, tokens, grants", "Sesiones, tokens, permisos", "Sessões, tokens, permissões")),
        ("evidence","review",tr("Verify deprovisioning", "Verificar retiro de acceso", "Verificar remoção de acesso"),tr("Audit every target system", "Auditar cada sistema destino", "Auditar cada sistema de destino")),
    ],tr("Identity disablement alone may leave active sessions or cached grants.\nUse bounded session lifetimes and verify downstream revocation.","Deshabilitar la identidad puede dejar sesiones o permisos en caché.\nLimita la duración de las sesiones y verifica la revocación en cada sistema.","Desabilitar a identidade pode deixar sessões ou permissões em cache.\nLimite a duração das sessões e verifique a revogação em cada sistema."))


def sequence(g, actors, messages, checkpoint):
    """Protocol message terminals attach to editable lifelines, not pictures."""
    centers=[175,500,825]
    for (kind,ident,label),cx in zip(actors,centers):
        card(g,kind,ident,label,cx-135,190,w=270)
        g.vertex(ident+"-lifeline","",cx-2,405,4,len(messages)*135+25,
                 f"fillColor=none;strokeColor={g.muted};dashed=1;",kind="lifeline")
    for i,(source,target,kind,label) in enumerate(messages):
        y=450+i*135
        sx=centers[[a[1] for a in actors].index(source)];tx=centers[[a[1] for a in actors].index(target)]
        # Relative connection points keep messages attached when a lifeline moves.
        pos=(y-405)/(len(messages)*135+25)
        edge=g.edge(f"message-{i+1}",source+"-lifeline",target+"-lifeline",kind,"",extra=f"edgeStyle=none;exitX=0.5;exitY={pos};entryX=0.5;entryY={pos};exitPerimeter=0;entryPerimeter=0;")
        g.get(edge).set("protocolStep",str(i+1))
        g.text(f"message-label-{i+1}",{l:f"{i+1}. {s}" for l,s in label.items()},min(sx,tx)+10,y-63,abs(tx-sx)-20,56,18,extra=f"fillColor={g.bg};")
    note(g,checkpoint,480+len(messages)*135)


def authorization_code(g):
    sequence(g,[("application","client",tr("Public client", "Cliente público", "Cliente público")),("service","as",tr("Authorization server", "Servidor de autorización", "Servidor de autorização")),("resource","api",tr("Resource API", "API de recursos", "API de recursos"))],[
        ("client","as","request",tr("Authorize: challenge S256\n+ state; user consent", "Autorizar: challenge S256\n+ state; consentimiento", "Autorizar: challenge S256\n+ state; consentimento")),
        ("as","client","response",tr("Redirect: code + state\nValidate state + issuer", "Redirección: code + state\nValidar state + emisor", "Redireção: code + state\nValidar state + emissor")),
        ("client","as","request",tr("Token endpoint: POST\ncode + code_verifier", "Endpoint de token: POST\ncode + code_verifier", "Endpoint de token: POST\ncode + code_verifier")),
        ("as","client","response",tr("Verify PKCE; issue\nscoped access token", "Verificar PKCE; emitir\ntoken de acceso limitado", "Verificar PKCE; emitir\ntoken de acesso limitado")),
        ("client","api","request",tr("HTTPS: access token in Authorization header", "HTTPS: token de acceso en cabecera Authorization", "HTTPS: token de acesso no cabeçalho Authorization")),
        ("api","client","response",tr("Validate token + permission; return authorized data", "Validar token + permiso; devolver datos autorizados", "Validar token + permissão; retornar dados autorizados")),
    ],tr("All messages use TLS. Exact redirect matching; verifier stays with the client\nuntil token exchange. No tokens in URLs. OAuth alone is not user login.","Todos los mensajes usan TLS. Redirección exacta; el verifier queda en el cliente\nhasta el intercambio. Sin tokens en URL. OAuth por sí solo no es inicio de sesión.","Todas as mensagens usam TLS. Redireção exata; o verifier fica no cliente\naté a troca. Sem tokens em URL. OAuth sozinho não é login de usuário."))


def passkey(g):
    sequence(g,[("application","rp",tr("Relying party", "Parte de confianza", "Parte confiável")),("device","browser",tr("Browser / OS", "Navegador / SO", "Navegador / SO")),("authenticator","auth",tr("Authenticator", "Autenticador", "Autenticador"))],[
        ("rp","browser","request",tr("Fresh challenge + RP ID\nRequire user verification", "Reto nuevo + RP ID\nExigir verificación de usuario", "Desafio novo + RP ID\nExigir verificação de usuário")),
        ("browser","auth","request",tr("getAssertion\nRP ID hash + client hash", "getAssertion\nHash de RP ID + cliente", "getAssertion\nHash de RP ID + cliente")),
        ("auth","browser","response",tr("User verification +\nsigned assertion", "Verificación de usuario +\naserción firmada", "Verificação de usuário +\nasserção assinada")),
        ("browser","rp","response",tr("Assertion + client data\nPrivate key not sent", "Aserción + datos de cliente\nNo se envía clave privada", "Asserção + dados do cliente\nChave privada não enviada")),
        ("rp","browser","response",tr("Validate; create session\nReject invalid assertions", "Validar; crear sesión\nRechazar aserción inválida", "Validar; criar sessão\nRejeitar asserção inválida")),
    ],tr("RP validates challenge, origin, RP ID hash, signature and required flags.\nRegistration and account recovery are separate flows. UV is required here.","La parte de confianza valida reto, origen, hash de RP ID, firma y banderas.\nRegistro y recuperación son flujos separados. Aquí se exige verificación de usuario.","A parte confiável valida desafio, origem, hash de RP ID, assinatura e flags.\nCadastro e recuperação são fluxos separados. A verificação do usuário é exigida."))


def access_policy(g):
    card(g,"person","subject",tr("Support operator", "Operador de soporte", "Operador de suporte"),60,190,tr("Subject + session context", "Sujeto + contexto de sesión", "Sujeito + contexto de sessão"))
    card(g,"policy-input","attributes",tr("Role + tenant + ownership", "Rol + tenant + propiedad", "Papel + tenant + propriedade"),560,190,tr("Trusted attribute sources", "Fuentes de atributos confiables", "Fontes de atributos confiáveis"))
    card(g,"policy-enforcement","pep",tr("Check every request", "Verificar cada solicitud", "Verificar cada solicitação"),60,525,tr("Resource, action, context", "Recurso, acción, contexto", "Recurso, ação, contexto"))
    card(g,"policy-engine","decision",tr("RBAC + contextual rules", "RBAC + reglas contextuales", "RBAC + regras contextuais"),560,525,tr("Deny by default", "Denegar por defecto", "Negar por padrão"))
    card(g,"resource","allowed",tr("Authorized order only", "Solo el pedido autorizado", "Somente o pedido autorizado"),60,920,tr("Allow after decision", "Permitir tras la decisión", "Permitir após a decisão"))
    card(g,"alert","denied",tr("Denied / evaluation error", "Denegado / error al evaluar", "Negado / erro de avaliação"),560,920,tr("No resource access", "Sin acceso al recurso", "Sem acesso ao recurso"))
    for ident,s,t,k,label in [
        ("request","subject","pep","request",tr("request","solicitud","solicitação")),
        ("input","attributes","decision","control-flow",tr("attributes","atributos","atributos")),
        ("evaluate","pep","decision","control-flow",tr("evaluate","evaluar","avaliar")),
        ("permit","pep","allowed","data-flow",tr("permit","permitir","permitir")),
        ("reject","decision","denied","control-flow",tr("deny / error","denegar / error","negar / erro")),
    ]: g.edge(ident,s,t,k,label)
    g.edge("decision-return","decision","pep","response",tr("decision", "decisión", "decisão"),points=[(750,820),(250,820)],extra="exitX=0.5;exitY=1;entryX=1;entryY=0.9;")
    note(g,tr("Roles identify possible privileges; contextual rules narrow each grant.\nA failed or missing decision never creates an allow path.","Los roles definen privilegios posibles; las reglas contextuales los restringen.\nUna decisión ausente o fallida nunca crea una ruta de acceso permitido.","Papéis definem privilégios possíveis; regras contextuais os restringem.\nUma decisão ausente ou com falha nunca cria uma rota de acesso permitido."),1240)


def zero_trust(g):
    g.node("security-zone","control-plane",tr("Control plane", "Plano de control", "Plano de controle"),40,185,920,690)
    card(g,"policy-input","signals",tr("Identity + device + risk", "Identidad + dispositivo + riesgo", "Identidade + dispositivo + risco"),270,110,parent="control-plane")
    card(g,"policy-engine","pe",tr("Decide access", "Decidir acceso", "Decidir acesso"),30,425,tr("Policy decision point", "Punto de decisión de políticas", "Ponto de decisão de políticas"),parent="control-plane")
    card(g,"policy-admin","pa",tr("Establish / end session", "Establecer / cerrar sesión", "Estabelecer / encerrar sessão"),510,425,tr("Policy decision point", "Punto de decisión de políticas", "Ponto de decisão de políticas"),parent="control-plane")
    g.edge("signals-pe","signals","pe","control-flow",parent="control-plane")
    g.edge("pe-pa","pe","pa","control-flow",tr("decision", "decisión", "decisão"),parent="control-plane")
    card(g,"device","subject",tr("Subject + device", "Sujeto + dispositivo", "Sujeito + dispositivo"),60,1040,w=380)
    card(g,"policy-enforcement","pep",tr("Enforce + monitor", "Aplicar + monitorear", "Aplicar + monitorar"),560,1040,tr("Open / close data path", "Abrir / cerrar ruta de datos", "Abrir / fechar rota de dados"))
    card(g,"resource","resource",tr("Enterprise resource", "Recurso empresarial", "Recurso empresarial"),560,1410)
    g.edge("pa-pep","pa","pep","control-flow",tr("configure / revoke", "configurar / revocar", "configurar / revogar"))
    g.edge("subject-pep","subject","pep","data-flow",tr("request", "solicitud", "solicitação"))
    g.edge("pep-resource","pep","resource","data-flow",tr("allowed session", "sesión permitida", "sessão permitida"))
    g.edge("pep-feedback","pep","signals","telemetry",points=[(980,1120),(980,370),(910,370)],extra="exitX=1;exitY=0.5;entryX=1;entryY=0.5;")
    g.text("feedback-label",tr("Session signals", "Señales de sesión", "Sinais de sessão"),790,920,170,70,18,extra=f"fontColor={g.muted};")
    note(g,tr("PE + PA form the logical policy decision point. PEP controls the data path.\nNetwork location alone grants no trust; reassess and revoke when needed.","PE + PA forman el punto lógico de decisión. PEP controla la ruta de datos.\nLa ubicación de red no concede confianza; reevalúa y revoca cuando corresponda.","PE + PA formam o ponto lógico de decisão. PEP controla a rota de dados.\nA localização de rede não concede confiança; reavalie e revogue quando necessário."),1740)


def service_mtls(g):
    chain(g,[
        ("workload","identity",tr("Attest workload identity", "Verificar identidad de carga", "Verificar identidade da carga"),tr("Bootstrap trust explicitly", "Definir confianza inicial", "Definir confiança inicial")),
        ("certificate-authority","ca",tr("Issue short-lived certificate", "Emitir certificado de vida corta", "Emitir certificado de curta vida"),tr("Bind identity to public key", "Vincular identidad a clave pública", "Vincular identidade à chave pública")),
        ("service","caller",tr("Calling service", "Servicio solicitante", "Serviço solicitante"),tr("Private key stays local", "La clave privada queda local", "A chave privada fica local")),
        ("service","receiver",tr("Receiving service", "Servicio receptor", "Serviço receptor"),tr("Validate both peers via mTLS", "Validar ambos pares con mTLS", "Validar ambos os pares com mTLS")),
        ("policy-enforcement","authorize",tr("Authorize workload action", "Autorizar acción de la carga", "Autorizar ação da carga"),tr("Identity is not permission", "Identidad no equivale a permiso", "Identidade não é permissão")),
        ("certificate","rotate",tr("Renew / revoke / expire", "Renovar / revocar / expirar", "Renovar / revogar / expirar"),tr("Handle compromised identity", "Gestionar identidad comprometida", "Gerenciar identidade comprometida")),
    ],tr("mTLS protects the connection and authenticates peers; application policy\nstill decides actions. The arrows show review steps, not key distribution.","mTLS protege la conexión y autentica pares; la política de aplicación decide\nlas acciones. Las flechas muestran pasos de revisión, no distribución de claves.","mTLS protege a conexão e autentica pares; a política da aplicação decide\nas ações. As setas mostram etapas de revisão, não distribuição de chaves."))


def segmentation(g):
    zones=[("edge-zone",tr("01 · Public edge", "01 · Borde público", "01 · Borda pública"),"waf","edge",tr("Inspect web requests", "Inspeccionar solicitudes web", "Inspecionar solicitações web")),
           ("app-zone",tr("02 · Application segment", "02 · Segmento de aplicación", "02 · Segmento de aplicação"),"service","service",tr("Order service", "Servicio de pedidos", "Serviço de pedidos")),
           ("data-zone",tr("03 · Restricted data", "03 · Datos restringidos", "03 · Dados restritos"),"database","db",tr("Orders database", "Base de datos de pedidos", "Banco de dados de pedidos"))]
    for i,(zone,label,kind,ident,name) in enumerate(zones):
        g.node("trust-boundary",zone,label,60,190+i*445,880,340)
        card(g,kind,ident,name,250,120,tr("Explicit allow rules", "Reglas explícitas de permiso", "Regras explícitas de permissão"),parent=zone)
        if i:
            edge=g.edge(f"segment-{i}",zones[i-1][3],ident,"data-flow",tr("Allow listed service / port", "Permitir servicio / puerto listado", "Permitir serviço / porta listado"))
            g.get(edge).set("trustCrossing",zones[i-1][0]+"/"+zone)
    note(g,tr("No public-to-database route. A network allow rule does not replace\nauthentication, per-resource authorization, egress controls or monitoring.","Sin ruta pública directa a la base de datos. Una regla de red no reemplaza\nautenticación, autorización por recurso, control de salida ni monitoreo.","Sem rota pública direta ao banco. Uma regra de rede não substitui\nautenticação, autorização por recurso, controle de saída ou monitoramento."),1550)


def secret_rotation(g):
    chain(g,[
        ("workload","workload",tr("Authenticate workload", "Autenticar carga de trabajo", "Autenticar carga de trabalho"),tr("Short-lived identity", "Identidad de vida corta", "Identidade de curta duração")),
        ("secret-vault","vault",tr("Request scoped secret", "Solicitar secreto limitado", "Solicitar segredo limitado"),tr("Policy + TLS + audit", "Política + TLS + auditoría", "Política + TLS + auditoria")),
        ("service","use",tr("Use in memory", "Usar en memoria", "Usar em memória"),tr("Never log secret values", "Nunca registrar valores secretos", "Nunca registrar valores secretos")),
        ("key","new-version",tr("Create new credential", "Crear credencial nueva", "Criar credencial nova"),tr("Register at target system", "Registrar en sistema destino", "Registrar no sistema de destino")),
        ("control","switch",tr("Switch + verify consumers", "Cambiar + verificar consumidores", "Trocar + verificar consumidores"),tr("Bounded overlap if supported", "Solapamiento limitado si aplica", "Sobreposição limitada se aplicável")),
        ("evidence","revoke",tr("Revoke old credential", "Revocar credencial anterior", "Revogar credencial anterior"),tr("Verify rejection + audit", "Verificar rechazo + auditoría", "Verificar rejeição + auditoria")),
    ],tr("Normal rotation may use a bounded overlap. Suspected compromise needs\nits own urgent revocation plan. All credentials here are conceptual.","La rotación normal puede tener solapamiento limitado. Una sospecha de\ncompromiso requiere su propio plan urgente de revocación. Sin credenciales reales.","A rotação normal pode ter sobreposição limitada. Suspeita de comprometimento\nexige seu próprio plano urgente de revogação. Sem credenciais reais."))


def detection(g):
    chain(g,[
        ("application","source",tr("Application audit events", "Eventos de auditoría", "Eventos de auditoria"),tr("Actor, action, outcome, time", "Actor, acción, resultado, hora", "Ator, ação, resultado, hora")),
        ("audit-collector","collector",tr("Redact + normalize", "Ocultar secretos + normalizar", "Ocultar segredos + normalizar"),tr("Protect event transport", "Proteger transporte de eventos", "Proteger transporte de eventos")),
        ("siem","siem",tr("Correlate signals", "Correlacionar señales", "Correlacionar sinais"),tr("Retention + access policy", "Retención + política de acceso", "Retenção + política de acesso")),
        ("alert","alert",tr("Suspicious access pattern", "Patrón de acceso sospechoso", "Padrão de acesso suspeito"),tr("Rule + evidence references", "Regla + referencias de evidencia", "Regra + referências de evidência")),
        ("soc","analyst",tr("Analyst triage", "Clasificación por analista", "Triagem pelo analista"),tr("Validate before escalation", "Validar antes de escalar", "Validar antes de escalar")),
        ("playbook","case",tr("Create incident if justified", "Crear incidente si corresponde", "Criar incidente se necessário"),tr("Feedback improves detections", "Mejorar reglas con resultados", "Melhorar regras com resultados")),
    ],tr("An alert is not a confirmed incident. Minimize personal data and exclude\npasswords, tokens and secret values. Protect evidence integrity and access.","Una alerta no confirma un incidente. Minimiza datos personales y excluye\ncontraseñas, tokens y secretos. Protege la integridad y el acceso a la evidencia.","Um alerta não confirma um incidente. Minimize dados pessoais e exclua\nsenhas, tokens e segredos. Proteja a integridade e o acesso às evidências."))
    for i in range(1,4):
        cell=g.get(f"flow-{i}");cell.set("securityKind","telemetry")
        cell.set("style",cell.get("style").replace("dashPattern=7 4","dashPattern=2 4"))


def incident(g):
    chain(g,[
        ("playbook","prepare",tr("Prepare roles + playbooks", "Preparar roles + guías", "Preparar papéis + guias"),tr("Exercise before an incident", "Practicar antes del incidente", "Praticar antes do incidente")),
        ("soc","validate",tr("Validate and scope incident", "Validar y delimitar incidente", "Validar e delimitar incidente"),tr("Severity + affected assets", "Severidad + activos afectados", "Severidade + ativos afetados")),
        ("evidence","preserve",tr("Preserve evidence", "Preservar evidencia", "Preservar evidências"),tr("Record provenance + access", "Registrar origen + acceso", "Registrar origem + acesso")),
        ("quarantine","contain",tr("Approve containment", "Aprobar contención", "Aprovar contenção"),tr("Owner + operational impact", "Responsable + impacto operativo", "Responsável + impacto operacional")),
        ("recovery","restore",tr("Eradicate and recover", "Erradicar y recuperar", "Erradicar e recuperar"),tr("Validate safe restoration", "Validar restauración segura", "Validar restauração segura")),
        ("control","improve",tr("Learn and improve", "Aprender y mejorar", "Aprender e melhorar"),tr("Track corrective actions", "Seguir acciones correctivas", "Acompanhar ações corretivas")),
    ],tr("This is a fictional review workflow, not the official NIST lifecycle diagram.\nEvidence work and containment may run concurrently under the response plan.","Este flujo de revisión ficticio no es el ciclo oficial de NIST. La evidencia\ny la contención pueden trabajarse en paralelo según el plan de respuesta.","Este fluxo de revisão fictício não é o ciclo oficial do NIST. Evidências\ne contenção podem ser tratadas em paralelo conforme o plano de resposta."))


def recovery(g):
    chain(g,[
        ("database","production",tr("Production data", "Datos de producción", "Dados de produção"),tr("Define RPO + RTO with owner", "Definir RPO + RTO con dueño", "Definir RPO + RTO com dono")),
        ("backup","backup",tr("Isolated immutable backup", "Respaldo aislado e inmutable", "Backup isolado e imutável"),tr("Separate access + retention", "Acceso + retención separados", "Acesso + retenção separados")),
        ("kms","keys",tr("Protect recovery keys", "Proteger claves de recuperación", "Proteger chaves de recuperação"),tr("Recovery access procedure", "Procedimiento de recuperación", "Procedimento de recuperação")),
        ("recovery","sandbox",tr("Restore to isolated target", "Restaurar en destino aislado", "Restaurar em destino isolado"),tr("Check malware + integrity", "Revisar malware + integridad", "Verificar malware + integridade")),
        ("evidence","measure",tr("Measure actual recovery", "Medir recuperación real", "Medir recuperação real"),tr("Compare with RPO + RTO", "Comparar con RPO + RTO", "Comparar com RPO + RTO")),
        ("control","approve",tr("Approve service return", "Aprobar retorno del servicio", "Aprovar retorno do serviço"),tr("Owner signs off evidence", "Responsable aprueba evidencia", "Responsável aprova evidências")),
    ],tr("A successful backup job is not a successful restore test. Test key access,\ndata integrity and dependencies; record measured recovery, not guarantees.","Un respaldo exitoso no equivale a una restauración probada. Verifica claves,\nintegridad y dependencias; registra tiempos medidos, no garantías.","Um backup bem-sucedido não equivale a uma restauração testada. Verifique\nchaves, integridade e dependências; registre tempos medidos, não garantias."))


def supply_chain(g):
    chain(g,[
        ("pipeline","build",tr("Controlled build", "Compilación controlada", "Compilação controlada"),tr("Pinned inputs + least privilege", "Entradas fijas + acceso mínimo", "Entradas fixas + acesso mínimo")),
        ("sbom","inventory",tr("Produce component inventory", "Crear inventario de componentes", "Criar inventário de componentes"),tr("SBOM linked to artifact", "SBOM vinculado al artefacto", "SBOM vinculado ao artefato")),
        ("scanner","scan",tr("Assess known findings", "Evaluar hallazgos conocidos", "Avaliar achados conhecidos"),tr("Policy + exception review", "Política + revisión de excepciones", "Política + revisão de exceções")),
        ("attestation","sign",tr("Sign provenance + digest", "Firmar procedencia + resumen", "Assinar procedência + resumo"),tr("Protect signing identity", "Proteger identidad de firma", "Proteger identidade de assinatura")),
        ("artifact","registry",tr("Store immutable artifact", "Guardar artefacto inmutable", "Guardar artefato imutável"),tr("Preserve evidence association", "Preservar asociación de evidencia", "Preservar associação de evidências")),
        ("policy-enforcement","deploy",tr("Verify before deployment", "Verificar antes de desplegar", "Verificar antes de implantar"),tr("Reject untrusted or altered input", "Rechazar entrada alterada o ajena", "Rejeitar entrada alterada ou alheia")),
    ],tr("An SBOM is an inventory, and a signature proves origin/integrity under its\ntrust assumptions. Neither guarantees that software is free of vulnerabilities.","Un SBOM es un inventario; una firma acredita origen e integridad bajo sus\nsupuestos de confianza. Ninguno garantiza software libre de vulnerabilidades.","Um SBOM é um inventário; uma assinatura comprova origem e integridade sob\nsuas premissas de confiança. Nenhum garante software sem vulnerabilidades."))


BUILDERS=dict(zip(TITLES,[threat_model,stride,attack_tree,risk_treatment,identity_lifecycle,authorization_code,passkey,access_policy,zero_trust,service_mtls,segmentation,secret_rotation,detection,incident,recovery,supply_chain]))
