"""Sixteen fictional Cloud architectures with explicit scope and flow contracts."""
from build_uml import tr

def t(en,es,pt): return tr(en,es,pt)
TITLES={
 'landing-zone':t('Landing zone governance','Gobierno de la zona base','Governança da zona base'),
 'multi-zone-web':t('Multi-zone web service','Servicio web multizona','Serviço web multizona'),
 'private-service':t('Private service access','Acceso privado a servicios','Acesso privado a serviços'),
 'hub-spoke':t('Hub and spoke routing','Enrutamiento hub y radios','Roteamento hub e spokes'),
 'vm-autoscale':t('Virtual machine autoscaling','Autoescalado de máquinas','Escala automática de máquinas'),
 'container-platform':t('Container platform','Plataforma de contenedores','Plataforma de contêineres'),
 'serverless-api':t('Serverless API','API sin servidor','API sem servidor'),
 'event-processing':t('Reliable event processing','Procesamiento de eventos','Processamento de eventos'),
 'storage-tiers':t('Storage access patterns','Patrones de almacenamiento','Padrões de armazenamento'),
 'managed-database':t('Database availability','Disponibilidad de datos','Disponibilidade de dados'),
 'data-pipeline':t('Cloud data pipeline','Canal de datos en la nube','Pipeline de dados na nuvem'),
 'backup-restore':t('Backup and restore drill','Respaldo y restauración','Backup e restauração'),
 'hybrid-connectivity':t('Hybrid connectivity','Conectividad híbrida','Conectividade híbrida'),
 'edge-sync':t('Edge and cloud synchronization','Sincronización borde y nube','Sincronização borda e nuvem'),
 'multi-region-dr':t('Multi-region recovery','Recuperación multirregión','Recuperação multirregional'),
 'cloud-operations':t('Cloud operations loop','Operación de la nube','Operação da nuvem')}
VIEWS={s:v for v,slugs in {'foundations':list(TITLES)[:4],'compute':list(TITLES)[4:8],'data':list(TITLES)[8:12],'hybrid-resilience':list(TITLES)[12:]}.items() for s in slugs}

def card(g,kind,ident,name,x,y,detail='',parent='1'):
 return g.node(kind,ident,name,x,y,380,210,parent,detail)

def note(g,text,y):
 g.vertex('review-note','',40,y,920,152,f'rounded=1;arcSize=8;strokeColor={g.line};fillColor={g.fill};',kind='decoration')
 g.text('review-heading',t('DESIGN CHECKPOINT','PUNTO DE DISEÑO','PONTO DE PROJETO'),60,y+14,880,30,18,extra=f'fontStyle=1;fontColor={g.muted};')
 g.text('review-body',text,60,y+55,880,82,20)

def down(g,ident,source,target,kind='request',label=''):
 return g.edge(ident,source,target,kind,label,extra='exitX=0.5;exitY=1;entryX=0.5;entryY=0;')

def band(g,kind,ident,label,y,left,right):
 g.node(kind,ident,label,40,y,920,370)
 for item,x in ((left,20),(right,520)):
  k,i,n,d=item;card(g,k,i,n,x,130,d,ident)

def landing(g):
 card(g,'organization','org','MATIOS Retail',60,190,t('Administrative scope','Ámbito administrativo','Escopo administrativo'))
 card(g,'identity','federation',t('Workforce access','Acceso del personal','Acesso da equipe'),560,190,t('Federation + least privilege','Federación + mínimo privilegio','Federação + menor privilégio'))
 g.edge('admin-access','federation','org','control')
 band(g,'account','production',t('Production account','Cuenta de producción','Conta de produção'),530,
  ('policy','guardrails',t('Allowed locations','Ubicaciones permitidas','Locais permitidos'),t('Policy enforcement','Aplicación de políticas','Aplicação de políticas')),
  ('budget','cost',t('Cost ownership','Responsable de costos','Responsável por custos'),t('Budgets + tags','Presupuestos + etiquetas','Orçamentos + etiquetas')))
 band(g,'account','shared',t('Shared services','Servicios compartidos','Serviços compartilhados'),1040,
  ('key-management','encryption-keys',t('Encryption keys','Claves de cifrado','Chaves de criptografia'),t('Separate key access','Separar acceso a claves','Separar acesso às chaves')),
  ('telemetry','audit',t('Central audit','Auditoría central','Auditoria central'),t('Retention + access','Retención + acceso','Retenção + acesso')))
 down(g,'policy-assignment','org','guardrails','control');down(g,'cost-evidence','cost','audit','telemetry');down(g,'key-dependency','guardrails','encryption-keys','dependency')
 note(g,t('Accounts represent ownership, not network isolation.\nLocation policies, identity and budgets require explicit enforcement.','Las cuentas representan propiedad, no aislamiento de red.\nLas políticas, identidades y presupuestos requieren aplicación explícita.','Contas representam propriedade, não isolamento de rede.\nPolíticas, identidades e orçamentos exigem aplicação explícita.'),1510)

def multi_zone(g):
 card(g,'client','browser',t('Storefront users','Usuarios de la tienda','Usuários da loja'),60,190,'HTTPS')
 card(g,'cdn','cdn',t('Static assets','Recursos estáticos','Recursos estáticos'),560,190,t('Cache by policy','Caché según política','Cache por política'))
 g.edge('assets','browser','cdn');card(g,'load-balancer','lb',t('Regional ingress','Entrada regional','Entrada regional'),310,510,t('Health-aware routing','Enrutamiento por salud','Roteamento por saúde'));down(g,'https','browser','lb')
 g.node('region','region-a',t('Region A','Región A','Região A'),40,850,920,860)
 for z,x in (('a',20),('b',480)):
  parent='zone-'+z;g.node('availability-zone',parent,t('Zone '+z.upper(),'Zona '+z.upper(),'Zona '+z.upper()),x,120,420,710,'region-a')
  card(g,'app-service','app-'+z,t('Web replica '+z.upper(),'Réplica web '+z.upper(),'Réplica web '+z.upper()),20,130,t('Stateless requests','Solicitudes sin estado','Solicitações sem estado'),parent)
  card(g,'database' if z=='a' else 'replica','db-'+z,t('Writer' if z=='a' else 'Standby','Escritor' if z=='a' else 'Reserva','Gravação' if z=='a' else 'Reserva'),20,450,t('Managed replication','Replicación administrada','Replicação gerenciada'),parent)
  g.edge('route-'+z,'lb','app-'+z,points=[(500,780),(20 if z=='a' else 980,780),(20 if z=='a' else 980,1205)],extra=f'exitX=0.5;exitY=1;entryX={0 if z=="a" else 1};entryY=0.5;')
 down(g,'write-a','app-a','db-a');g.edge('write-b','app-b','db-a',points=[(730,1360),(270,1360)],extra='exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
 g.edge('sync','db-a','db-b','replication',t('Sync','Síncrona','Síncrona'))
 note(g,t('Both application replicas write through one logical writer.\nZone placement and managed failover guarantees depend on the service.','Ambas réplicas escriben mediante un único escritor lógico.\nLa ubicación por zona y las garantías de conmutación dependen del servicio.','Ambas as réplicas gravam por um único gravador lógico.\nA localização por zona e as garantias de failover dependem do serviço.'),1820)

def private_service(g):
 band(g,'virtual-network','network',t('Application network','Red de aplicación','Rede da aplicação'),190,
  ('app-service','app',t('Internal API','API interna','API interna'),'10.20.1.0/24'),
  ('dns','dns',t('Private DNS zone','Zona DNS privada','Zona DNS privada'),t('Resolve private address','Resolver dirección privada','Resolver endereço privado')))
 band(g,'subnet','private-subnet',t('Private access subnet','Subred de acceso privado','Sub-rede de acesso privado'),710,
  ('private-endpoint','endpoint',t('Service endpoint','Acceso al servicio','Acesso ao serviço'),t('Private IP + policy','IP privada + política','IP privado + política')),
  ('route-table','routes',t('Explicit routes','Rutas explícitas','Rotas explícitas'),t('No default inbound path','Sin entrada predeterminada','Sem entrada padrão')))
 card(g,'object-store','objects',t('Document objects','Objetos de documentos','Objetos de documentos'),60,1250,t('Public access disabled','Acceso público deshabilitado','Acesso público desativado'))
 card(g,'secret-store','secrets',t('Workload credentials','Credenciales de la carga','Credenciais da carga'),560,1250,t('Short-lived authorization','Autorización temporal','Autorização temporária'))
 g.edge('resolve','app','dns');down(g,'private-access','app','endpoint','private-link');down(g,'private-data','endpoint','objects','private-link');g.edge('route-policy','routes','endpoint','control');g.edge('credentials','app','secrets','dependency',points=[(20,425),(20,1510),(750,1510)],extra='exitX=0;exitY=0.5;entryX=0.5;entryY=1;')
 note(g,t('Private routing does not grant authorization.\nCheck DNS, routes, service policy and identity independently.','El enrutamiento privado no concede autorización.\nVerifica DNS, rutas, política del servicio e identidad por separado.','Roteamento privado não concede autorização.\nVerifique DNS, rotas, política do serviço e identidade separadamente.'),1580)

def hub_spoke(g):
 band(g,'virtual-network','hub',t('Connectivity hub','Centro de conectividad','Hub de conectividade'),190,
  ('router','transit',t('Transit routing','Enrutamiento de tránsito','Roteamento de trânsito'),t('Approved destinations','Destinos aprobados','Destinos aprovados')),
  ('firewall','inspection',t('Inspection tier','Capa de inspección','Camada de inspeção'),t('Stateful policy','Política con estado','Política com estado')))
 band(g,'virtual-network','spoke-a',t('Application spoke','Red de aplicación','Rede da aplicação'),710,
  ('app-service','workload',t('Order service','Servicio de pedidos','Serviço de pedidos'),'10.30.0.0/16'),
  ('route-table','app-routes',t('Route via hub','Ruta por el centro','Rota pelo hub'),t('No implicit transitivity','Sin tránsito implícito','Sem trânsito implícito')))
 band(g,'virtual-network','spoke-b',t('Egress services','Servicios de salida','Serviços de saída'),1230,
  ('nat','egress',t('Outbound translation','Traducción de salida','Tradução de saída'),t('No unsolicited inbound','Sin entrada no solicitada','Sem entrada não solicitada')),
  ('vpn','gateway',t('Remote network','Red remota','Rede remota'),t('Encrypted tunnel','Túnel cifrado','Túnel criptografado')))
 g.edge('inspection-hop','transit','inspection','private-link');down(g,'spoke-route','transit','workload','private-link');down(g,'firewall-rule','inspection','app-routes','control');down(g,'outbound','workload','egress');down(g,'tunnel','app-routes','gateway','private-link')
 note(g,t('Spoke and on-premises paths need explicit transit routes.\nNAT translates outbound traffic; it is not an inbound security gateway.','Las rutas entre redes y hacia el sitio local necesitan tránsito explícito.\nNAT traduce tráfico de salida; no es una puerta de seguridad de entrada.','Rotas entre redes e para o site local exigem trânsito explícito.\nNAT traduz tráfego de saída; não é um gateway de segurança de entrada.'),1720)

def autoscale(g):
 card(g,'load-balancer','lb',t('Regional ingress','Entrada regional','Entrada regional'),60,190,t('Healthy instances only','Solo instancias saludables','Somente instâncias saudáveis'))
 card(g,'autoscaler','scale',t('Target-based scaling','Escalado por objetivo','Escala por objetivo'),560,190,t('Min 2 / max 6','Mín. 2 / máx. 6','Mín. 2 / máx. 6'))
 band(g,'availability-zone','zone-a',t('Zone A','Zona A','Zona A'),710,
  ('virtual-machine','vm-a',t('Worker A','Procesador A','Processador A'),t('Replaceable instance','Instancia reemplazable','Instância substituível')),
  ('health-probe','health-a',t('Readiness probe','Sonda de disponibilidad','Sonda de prontidão'),t('Remove unhealthy target','Retirar destino no saludable','Remover destino não saudável')))
 band(g,'availability-zone','zone-b',t('Zone B','Zona B','Zona B'),1230,
  ('virtual-machine','vm-b',t('Worker B','Procesador B','Processador B'),t('Independent failure domain','Dominio de fallo independiente','Domínio de falha independente')),
  ('telemetry','metrics',t('Demand metrics','Métricas de demanda','Métricas de demanda'),t('Cooldown + capacity limits','Espera + límites de capacidad','Espera + limites de capacidade')))
 down(g,'traffic-a','lb','vm-a');g.edge('traffic-b','lb','vm-b',points=[(20,620),(20,1465)],extra='exitX=0;exitY=0.5;entryX=0;entryY=0.5;')
 g.edge('scaling-policy','scale','vm-a','control',points=[(750,620),(250,620)],extra='exitX=0.5;exitY=1;entryX=0.5;entryY=0;');down(g,'capacity-signal','health-a','metrics','telemetry');g.edge('scaling-b','scale','vm-b','control',points=[(500,295),(500,1465)],extra='exitX=0;exitY=0.5;entryX=1;entryY=0.5;')
 g.edge('feedback','metrics','scale','telemetry',points=[(980,1465),(980,295)],extra='exitX=1;exitY=0.5;entryX=1;entryY=0.5;')
 note(g,t('Scaling changes capacity, not application state or data durability.\nWarm-up time, quotas and replacement behavior must be tested.','El escalado cambia capacidad, no el estado ni la durabilidad de datos.\nPrueba el calentamiento, las cuotas y el reemplazo de instancias.','Escala altera capacidade, não o estado nem a durabilidade dos dados.\nTeste aquecimento, cotas e substituição de instâncias.'),1730)

def containers(g):
 card(g,'registry','images',t('Signed images','Imágenes firmadas','Imagens assinadas'),60,190,t('Immutable digest','Digest inmutable','Digest imutável'))
 card(g,'control-plane','control',t('Cluster control','Control del clúster','Controle do cluster'),560,190,t('Desired state','Estado deseado','Estado desejado'))
 band(g,'cluster','cluster',t('Application cluster','Clúster de aplicación','Cluster da aplicação'),710,
  ('container','pod-a',t('Replica A','Réplica A','Réplica A'),t('Worker pool A','Grupo de nodos A','Grupo de nós A')),
  ('container','pod-b',t('Replica B','Réplica B','Réplica B'),t('Worker pool B','Grupo de nodos B','Grupo de nós B')))
 card(g,'load-balancer','service',t('Service ingress','Entrada al servicio','Entrada do serviço'),60,1250,t('Healthy endpoints','Destinos saludables','Destinos saudáveis'))
 card(g,'block-store','volume',t('Persistent volume','Volumen persistente','Volume persistente'),560,1250,t('Access mode is explicit','Modo de acceso explícito','Modo de acesso explícito'))
 g.edge('pull','pod-a','images','dependency',extra='exitX=0.5;exitY=0;entryX=0.5;entryY=1;');down(g,'reconcile','control','pod-b','control')
 g.edge('serve','service','pod-a','request',extra='exitX=0.5;exitY=0;entryX=0.5;entryY=1;');down(g,'attach','pod-b','volume','attachment')
 note(g,t('Control-plane arrows reconcile desired state, not user traffic.\nReplicas need scheduling spread and explicit storage access constraints.','El plano de control reconcilia estado; no transporta tráfico de usuarios.\nLas réplicas requieren distribución y restricciones de almacenamiento.','O plano de controle reconcilia estado; não carrega tráfego de usuários.\nRéplicas exigem distribuição e restrições de armazenamento explícitas.'),1580)

def flow(g,rows,kinds,checkpoint):
 for i,(kind,ident,name,detail) in enumerate(rows):
  x=60 if i%2==0 else 560;y=190+i*320;card(g,kind,ident,name,x,y,detail)
  g.text('step-'+str(i),f'{i+1:02}',460,y+78,80,44,28,extra=f'fontStyle=1;fontColor={g.muted};')
  if i:
   px=250 if (i-1)%2==0 else 750
   g.edge('flow-'+str(i),rows[i-1][1],ident,kinds[i-1],points=[(px,y-55),(x+190,y-55)],extra='exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
 note(g,checkpoint,190+len(rows)*320)

def serverless(g):
 flow(g,[('client','client',t('Mobile client','Cliente móvil','Cliente móvel'),'HTTPS'),
  ('api-gateway','api',t('Authenticated API','API autenticada','API autenticada'),t('Quota + input validation','Cuota + validación de entrada','Cota + validação de entrada')),
  ('function','function',t('Create order','Crear pedido','Criar pedido'),t('Bounded concurrency','Concurrencia limitada','Concorrência limitada')),
  ('database','orders',t('Orders','Pedidos','Pedidos'),t('Idempotency key','Clave de idempotencia','Chave de idempotência'))],['request']*3,
  t('The client handles synchronous failures and bounded retries.\nA repeated request must not create a duplicate order.','El cliente gestiona fallos síncronos y reintentos limitados.\nUna solicitud repetida no debe crear un pedido duplicado.','O cliente trata falhas síncronas e tentativas limitadas.\nUma solicitação repetida não deve criar um pedido duplicado.'))

def events(g):
 card(g,'event-bus','bus',t('Order events','Eventos de pedidos','Eventos de pedidos'),60,190,t('At-least-once delivery','Entrega al menos una vez','Entrega pelo menos uma vez'))
 card(g,'queue','queue',t('Work queue','Cola de trabajo','Fila de trabalho'),560,190,t('Visibility timeout','Tiempo de visibilidad','Tempo de visibilidade'))
 card(g,'function','worker',t('Idempotent worker','Procesador idempotente','Processador idempotente'),560,610,t('Acknowledge after commit','Confirmar después de guardar','Confirmar depois de gravar'))
 card(g,'database','dedupe',t('Processing ledger','Registro de procesamiento','Registro de processamento'),60,610,t('Event ID + result','ID de evento + resultado','ID do evento + resultado'))
 card(g,'dead-letter','dlq',t('Failed messages','Mensajes fallidos','Mensagens com falha'),560,1050,t('Bounded attempts','Intentos limitados','Tentativas limitadas'))
 card(g,'alert','triage',t('Review before replay','Revisar antes de reprocesar','Revisar antes de reprocessar'),60,1050,t('Correct + authorize','Corregir + autorizar','Corrigir + autorizar'))
 g.edge('publish','bus','queue','event');down(g,'consume','queue','worker','event');g.edge('commit','worker','dedupe')
 g.edge('redrive','queue','dlq','event',points=[(980,295),(980,1155)],extra='exitX=1;exitY=0.5;entryX=1;entryY=0.5;')
 g.edge('inspect','dlq','triage','telemetry');down(g,'replay-audit','dedupe','triage','dependency')
 note(g,t('Dead-letter handling follows a redrive policy, not a success path.\nRetry, ordering, retention and replay require explicit contracts.','La cola de fallos responde a una política de reintentos, no a éxito.\nDefine contratos de orden, retención, reintentos y reprocesamiento.','A fila de falhas segue uma política de tentativas, não de sucesso.\nDefina contratos de ordem, retenção, tentativas e reprocessamento.'),1390)

def storage(g):
 clients=[('virtual-machine','block-client',t('Single writer','Escritor único','Gravador único'),t('Filesystem on a volume','Sistema de archivos en volumen','Sistema de arquivos no volume')),
  ('container','file-client',t('Shared files','Archivos compartidos','Arquivos compartilhados'),t('Protocol + permissions','Protocolo + permisos','Protocolo + permissões')),
  ('app-service','object-client',t('Object client','Cliente de objetos','Cliente de objetos'),t('Object API','API de objetos','API de objetos'))]
 stores=[('block-store','disk',t('Attached block volume','Volumen de bloques','Volume em blocos'),t('Zone + access mode','Zona + modo de acceso','Zona + modo de acesso')),
  ('file-store','files',t('Shared filesystem','Sistema compartido','Sistema compartilhado'),t('File semantics','Semántica de archivos','Semântica de arquivos')),
  ('object-store','objects',t('Document bucket','Depósito de documentos','Bucket de documentos'),t('Keys + object versions','Claves + versiones','Chaves + versões'))]
 for i,(client,store) in enumerate(zip(clients,stores)):
  y=190+i*410;card(g,*client[:3],60,y,client[3]);card(g,*store[:3],560,y,store[3]);g.edge('storage-'+str(i),client[1],store[1],'attachment' if i==0 else 'request')
 card(g,'archive','cold',t('Cold archive','Archivo de largo plazo','Arquivo de longo prazo'),560,1420,t('Retrieval delay + cost','Espera de recuperación + costo','Espera de recuperação + custo'))
 down(g,'lifecycle','objects','cold','control',t('Lifecycle','Ciclo de vida','Ciclo de vida'))
 note(g,t('Block, file and object access are different contracts.\nAn archive tier can delay retrieval; it is not an online replica.','Bloques, archivos y objetos tienen contratos de acceso distintos.\nEl archivo puede demorar la recuperación; no es una réplica en línea.','Blocos, arquivos e objetos têm contratos de acesso diferentes.\nO arquivo pode atrasar a recuperação; não é uma réplica online.'),1750)

def database(g):
 card(g,'app-service','app',t('Order API','API de pedidos','API de pedidos'),60,190,t('Logical writer endpoint','Acceso al escritor lógico','Acesso ao gravador lógico'))
 card(g,'cache','cache',t('Read cache','Caché de lectura','Cache de leitura'),560,190,t('TTL + invalidation','TTL + invalidación','TTL + invalidação'))
 band(g,'availability-zone','primary-zone',t('Writer zone','Zona del escritor','Zona do gravador'),710,
  ('database','writer',t('Single writer','Escritor único','Gravador único'),t('Transaction commit','Confirmación de transacción','Confirmação da transação')),
  ('key-management','kms',t('Key boundary','Límite de claves','Limite de chaves'),t('Managed encryption','Cifrado administrado','Criptografia gerenciada')))
 band(g,'availability-zone','replica-zone',t('Replica zone','Zona de réplica','Zona da réplica'),1230,
  ('replica','standby',t('Failover standby','Reserva para conmutación','Reserva para failover'),t('Synchronous replication','Replicación síncrona','Replicação síncrona')),
  ('replica','reader',t('Read replica','Réplica de lectura','Réplica de leitura'),t('Asynchronous; may lag','Asíncrona; posible retraso','Assíncrona; possível atraso')))
 g.edge('cached-read','app','cache');down(g,'write','app','writer');down(g,'sync','writer','standby','replication');g.edge('encryption','writer','kms','dependency')
 g.edge('async','writer','reader','replication',points=[(250,1160),(750,1160)],extra='exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
 note(g,t('Standby promotion and read replicas have different roles.\nReplication is not a backup; define lag, recovery and consistency targets.','La reserva de conmutación y las réplicas de lectura tienen roles distintos.\nLa replicación no es respaldo; define retraso, recuperación y consistencia.','Reserva de failover e réplicas de leitura têm papéis diferentes.\nReplicação não é backup; defina atraso, recuperação e consistência.'),1730)

def pipeline(g):
 flow(g,[('scheduler','schedule',t('Daily ingestion','Ingesta diaria','Ingestão diária'),t('Window + retry policy','Ventana + política de reintentos','Janela + política de tentativas')),
  ('object-store','raw',t('Raw landing data','Datos originales','Dados originais'),t('Versioned inputs','Entradas versionadas','Entradas versionadas')),
  ('container','transform',t('Validated transform','Transformación validada','Transformação validada'),t('Schema + quality checks','Esquema + calidad','Esquema + qualidade')),
  ('warehouse','warehouse',t('Analytics warehouse','Almacén analítico','Armazém analítico'),t('Governed access','Acceso gobernado','Acesso governado'))],['control','request','request'],
  t('This view shows cloud placement and execution boundaries.\nDetailed data lineage and ETL semantics belong to the Data module.','Esta vista muestra ubicación y ejecución en la nube.\nEl linaje detallado y la semántica ETL corresponden al módulo Data.','Esta visão mostra localização e execução na nuvem.\nLinhagem detalhada e semântica ETL pertencem ao módulo Data.'))

def restore(g):
 flow(g,[('database','source',t('Production database','Base de producción','Banco de produção'),t('Application-consistent copy','Copia consistente de aplicación','Cópia consistente da aplicação')),
  ('backup','vault',t('Protected recovery points','Puntos de recuperación','Pontos de recuperação'),t('Retention + immutability','Retención + inmutabilidad','Retenção + imutabilidade')),
  ('restore','restore-test',t('Isolated restore drill','Restauración aislada','Restauração isolada'),t('Measure RPO / RTO','Medir RPO / RTO','Medir RPO / RTO')),
  ('health-probe','verify',t('Verify application data','Verificar datos de aplicación','Verificar dados da aplicação'),t('Owner acceptance','Aceptación del responsable','Aceitação do responsável'))],['backup','backup','control'],
  t('A successful backup job does not prove recoverability.\nValidate restored data, dependencies, credentials and measured recovery time.','Un respaldo exitoso no demuestra capacidad de recuperación.\nValida datos, dependencias, credenciales y tiempo real de restauración.','Um backup bem-sucedido não comprova recuperação.\nValide dados, dependências, credenciais e tempo real de restauração.'))

def hybrid(g):
 band(g,'on-premises','site',t('Local data center','Centro de datos local','Centro de dados local'),190,
  ('router','local-router',t('Local routing','Enrutamiento local','Roteamento local'),'172.20.0.0/16'),
  ('dns','local-dns',t('Local resolver','Resolución local','Resolução local'),t('Conditional forwarding','Reenvío condicional','Encaminhamento condicional')))
 card(g,'interconnect','dedicated',t('Primary connectivity','Conectividad principal','Conectividade principal'),60,750,t('Private does not imply encrypted','Privado no implica cifrado','Privado não implica criptografado'))
 card(g,'vpn','vpn',t('Independent backup path','Ruta de respaldo independiente','Rota de backup independente'),560,750,t('Encrypted VPN','VPN cifrada','VPN criptografada'))
 band(g,'virtual-network','cloud-net',t('Cloud network','Red en la nube','Rede na nuvem'),1230,
  ('router','cloud-router',t('Cloud routing','Enrutamiento en nube','Roteamento na nuvem'),'10.40.0.0/16'),
  ('dns','cloud-dns',t('Private resolver','Resolución privada','Resolução privada'),t('Both directions','Ambas direcciones','Ambas as direções')))
 down(g,'primary-link','local-router','dedicated','private-link');down(g,'primary-cloud','dedicated','cloud-router','private-link')
 g.edge('backup-local','local-router','vpn','failover',points=[(250,650),(750,650)],extra='exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
 g.edge('backup-cloud','vpn','cloud-router','failover',points=[(750,1120),(250,1120)],extra='exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
 g.edge('dns-forward','local-dns','cloud-dns','dependency',points=[(980,425),(980,1465)],extra='exitX=1;exitY=0.5;entryX=1;entryY=0.5;')
 note(g,t('CIDR ranges must not overlap; test route preference and failover.\nDedicated links need their own encryption and resilience decisions.','Los CIDR no deben superponerse; prueba preferencia de rutas y conmutación.\nEl enlace dedicado requiere decisiones propias de cifrado y resiliencia.','Os CIDRs não podem se sobrepor; teste preferência de rotas e failover.\nA conexão dedicada exige decisões próprias de criptografia e resiliência.'),1730)

def edge_sync(g):
 band(g,'edge-site','edge',t('Branch edge','Borde de la sucursal','Borda da filial'),190,
  ('edge-device','device',t('Local measurements','Mediciones locales','Medições locais'),t('Operate while disconnected','Operar sin conexión','Operar desconectado')),
  ('local-buffer','buffer',t('Durable local buffer','Búfer local durable','Buffer local durável'),t('Bounded capacity + expiry','Capacidad + caducidad','Capacidade + expiração')))
 card(g,'vpn','link',t('Intermittent uplink','Enlace intermitente','Enlace intermitente'),560,750,t('Mutual identity + encryption','Identidad mutua + cifrado','Identidade mútua + criptografia'))
 band(g,'region','cloud-region',t('Cloud ingestion','Ingesta en la nube','Ingestão na nuvem'),1230,
  ('object-store','history',t('Measurement history','Historial de mediciones','Histórico de medições'),t('Event IDs + timestamps','ID de evento + fecha','ID do evento + data')),
  ('event-bus','ingest',t('Deduplicated ingestion','Ingesta sin duplicados','Ingestão sem duplicatas'),t('Replay and conflict rules','Reglas de reenvío y conflicto','Regras de reenvio e conflito')))
 g.edge('local-write','device','buffer','event');down(g,'store-forward','buffer','link','event');down(g,'uplink','link','ingest','event');g.edge('persist','ingest','history')
 note(g,t('Disconnected operation needs durable buffering and reconciliation.\nMake overflow, replay, expiry and conflicting updates explicit.','La operación sin conexión necesita búfer durable y reconciliación.\nDefine desbordamiento, reenvío, caducidad y actualizaciones en conflicto.','Operação desconectada exige buffer durável e reconciliação.\nDefina excesso, reenvio, expiração e atualizações em conflito.'),1730)

def disaster(g):
 card(g,'dns','global-dns',t('Global routing','Enrutamiento global','Roteamento global'),60,190,t('Health + operator decision','Salud + decisión operativa','Saúde + decisão operacional'))
 card(g,'health-probe','probe',t('Regional readiness','Disponibilidad regional','Prontidão regional'),560,190,t('Probe the full service','Sondear el servicio completo','Verificar o serviço completo'))
 band(g,'region','primary-region',t('Region A · active','Región A · activa','Região A · ativa'),710,
  ('app-service','active-app',t('Active service','Servicio activo','Serviço ativo'),t('Serves production traffic','Atiende tráfico productivo','Atende tráfego produtivo')),
  ('database','active-db',t('Primary data','Datos principales','Dados primários'),t('Single writer','Escritor único','Gravador único')))
 band(g,'region','recovery-region',t('Region B · warm standby','Región B · reserva activa','Região B · reserva aquecida'),1230,
  ('app-service','standby-app',t('Standby service','Servicio de reserva','Serviço de reserva'),t('Scale + promote before traffic','Escalar + promover antes de tráfico','Escalar + promover antes do tráfego')),
  ('replica','standby-db',t('Recovery replica','Réplica de recuperación','Réplica de recuperação'),t('Async replication; possible lag','Replicación asíncrona; retraso','Replicação assíncrona; atraso')))
 down(g,'active-route','global-dns','active-app');g.edge('standby-route','global-dns','standby-app','failover',points=[(20,620),(20,1465)],extra='exitX=0;exitY=0.5;entryX=0;entryY=0.5;')
 g.edge('writer','active-app','active-db');down(g,'regional-replication','active-db','standby-db','replication')
 g.edge('readiness','probe','active-app','telemetry',points=[(750,620),(250,620)],extra='exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
 note(g,t('Warm standby receives traffic only after an explicit failover decision.\nFence the old writer, measure data loss, test failback and DNS caching.','La reserva recibe tráfico después de una conmutación explícita.\nAísla al escritor anterior; mide pérdida de datos y prueba retorno y DNS.','A reserva recebe tráfego após uma decisão explícita de failover.\nIsole o gravador anterior; meça perda de dados e teste retorno e DNS.'),1730)

def operations(g):
 flow(g,[('app-service','service',t('Production service','Servicio de producción','Serviço de produção'),t('Requests + errors + latency','Solicitudes + errores + latencia','Solicitações + erros + latência')),
  ('telemetry','observe',t('Operational signals','Señales operativas','Sinais operacionais'),t('Metrics, logs and traces','Métricas, registros y trazas','Métricas, logs e rastros')),
  ('alert','decision',t('Actionable alert','Alerta accionable','Alerta acionável'),t('Owner + runbook','Responsable + procedimiento','Responsável + procedimento')),
  ('deployment','change',t('Controlled remediation','Corrección controlada','Correção controlada'),t('Approval + rollback','Aprobación + reversión','Aprovação + reversão'))],['telemetry','telemetry','control'],
  t('A signal does not prove a service objective or authorize a change.\nRecheck health after remediation and record cost/capacity effects.','Una señal no demuestra un objetivo ni autoriza un cambio.\nRevisa salud tras la corrección y registra efectos en costos y capacidad.','Um sinal não comprova um objetivo nem autoriza uma mudança.\nRevise a saúde após a correção e registre efeitos em custo e capacidade.'))
 g.edge('remediation-loop','change','service','control',points=[(980,1255),(980,155),(250,155)],extra='exitX=1;exitY=0.5;entryX=0.5;entryY=0;')

BUILDERS=dict(zip(TITLES,(landing,multi_zone,private_service,hub_spoke,autoscale,containers,serverless,events,storage,database,pipeline,restore,hybrid,edge_sync,disaster,operations)))
