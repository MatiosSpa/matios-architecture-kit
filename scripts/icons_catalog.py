"""Curated independent icons: files, concepts and identifiable technology marks."""

def tr(en, es, pt):
    return {'en': en, 'es': es, 'pt': pt}

CATEGORIES = {
    'files': (tr('Files and formats','Archivos y formatos','Arquivos e formatos'), '#7951C6', '#B69AFF'),
    'languages': (tr('Programming languages','Lenguajes de programación','Linguagens de programação'), '#2563EB', '#80AAFF'),
    'frameworks': (tr('Frameworks and runtimes','Frameworks y entornos','Frameworks e ambientes'), '#7951C6', '#B69AFF'),
    'data': (tr('Databases and analytics','Bases de datos y analítica','Bancos de dados e análise'), '#008C77', '#5EE3CC'),
    'cloud': (tr('Cloud and platforms','Nube y plataformas','Nuvem e plataformas'), '#007A9E', '#72D8F2'),
    'devops': (tr('Delivery and operations','Entrega y operaciones','Entrega e operações'), '#2563EB', '#80AAFF'),
    'tools': (tr('Editors and collaboration','Editores y colaboración','Editores e colaboração'), '#7951C6', '#B69AFF'),
    'testing': (tr('Testing and quality','Pruebas y calidad','Testes e qualidade'), '#008C77', '#5EE3CC'),
    'ai': (tr('AI and machine learning','IA y aprendizaje automático','IA e aprendizado de máquina'), '#7951C6', '#B69AFF'),
    'security': (tr('Security and identity','Seguridad e identidad','Segurança e identidade'), '#B77900', '#F6C766'),
    'integration': (tr('APIs and integration','API e integración','API e integração'), '#007A9E', '#72D8F2'),
    'observability': (tr('Observability','Observabilidad','Observabilidade'), '#B34056', '#FFA1B3'),
    'infrastructure': (tr('Infrastructure and devices','Infraestructura y dispositivos','Infraestrutura e dispositivos'), '#2563EB', '#80AAFF'),
    'work': (tr('People and workflows','Personas y flujos','Pessoas e fluxos'), '#008C77', '#5EE3CC'),
}

# One selected mark per technology; never count upstream style aliases as new icons.
BRANDS = {
 'languages': 'c=C|cplusplus=C++|csharp=C#|java=Java|python=Python|javascript=JavaScript|typescript=TypeScript|go=Go|rust=Rust|ruby=Ruby|php=PHP|swift=Swift|kotlin=Kotlin|dart=Dart|scala=Scala|fsharp=F#|elixir=Elixir|erlang=Erlang|haskell=Haskell|clojure=Clojure|lua=Lua|r=R|julia=Julia|perl=Perl|bash=Bash|powershell=PowerShell|zig=Zig|ocaml=OCaml|groovy=Groovy|fortran=Fortran|cobol=COBOL|wasm=WebAssembly|html5=HTML5|css3=CSS3|sass=Sass|less=Less|solidity=Solidity',
 'frameworks': 'dotnetcore=.NET Core|blazor=Blazor|entityframeworkcore=Entity Framework Core|aspire=.NET Aspire|spring=Spring|quarkus=Quarkus|hibernate=Hibernate|react=React|vuejs=Vue.js|angular=Angular|svelte=Svelte|nextjs=Next.js|nuxt=Nuxt|astro=Astro|nodejs=Node.js|denojs=Deno|bun=Bun|express=Express|nestjs=NestJS|fastify=Fastify|django=Django|fastapi=FastAPI|flask=Flask|rails=Ruby on Rails|laravel=Laravel|symfony=Symfony|phoenix=Phoenix|flutter=Flutter|reactnative=React Native|electron=Electron|tauri=Tauri|qt=Qt|bootstrap=Bootstrap|tailwindcss=Tailwind CSS|materialui=Material UI|jquery=jQuery|redux=Redux|rxjs=RxJS',
 'data': 'postgresql=PostgreSQL|mysql=MySQL|microsoftsqlserver=SQL Server|oracle=Oracle Database|sqlite=SQLite|mariadb=MariaDB|mongodb=MongoDB|redis=Redis|cassandra=Apache Cassandra|couchdb=Apache CouchDB|couchbase=Couchbase|neo4j=Neo4j|elasticsearch=Elasticsearch|influxdb=InfluxDB|clickhouse=ClickHouse|duckdb=DuckDB|dynamodb=DynamoDB|cosmosdb=Azure Cosmos DB|azuresqldatabase=Azure SQL Database|supabase=Supabase|firebase=Firebase|memcached=Memcached|ravendb=RavenDB|rocksdb=RocksDB|apachespark=Apache Spark|apacheairflow=Apache Airflow|hadoop=Apache Hadoop|pandas=pandas|numpy=NumPy|metabase=Metabase|liquibase=Liquibase|flyway=Flyway',
 'cloud': 'amazonwebservices=AWS|azure=Microsoft Azure|googlecloud=Google Cloud|digitalocean=DigitalOcean|cloudflare=Cloudflare|cloudflareworkers=Cloudflare Workers|heroku=Heroku|vercel=Vercel|netlify=Netlify|openstack=OpenStack|cloudrun=Cloud Run|azuredatafactory=Azure Data Factory|railway=Railway|scaleway=Scaleway',
 'devops': 'git=Git|github=GitHub|gitlab=GitLab|bitbucket=Bitbucket|gitea=Gitea|forgejo=Forgejo|docker=Docker|podman=Podman|kubernetes=Kubernetes|k3s=K3s|helm=Helm|rancher=Rancher|argocd=Argo CD|jenkins=Jenkins|githubactions=GitHub Actions|azuredevops=Azure DevOps|circleci=CircleCI|teamcity=TeamCity|terraform=Terraform|pulumi=Pulumi|ansible=Ansible|packer=Packer|vagrant=Vagrant|consul=Consul|nomad=Nomad|harbor=Harbor|portainer=Portainer|nginx=NGINX|apache=Apache HTTP Server|tomcat=Apache Tomcat|envoy=Envoy|istio=Istio|traefikproxy=Traefik|haproxy=HAProxy|npm=npm|pnpm=pnpm|yarn=Yarn|nuget=NuGet|pypi=PyPI|maven=Maven|gradle=Gradle|bazel=Bazel|cmake=CMake|msbuild=MSBuild|webpack=webpack|vite=Vite',
 'tools': 'vscode=Visual Studio Code|visualstudio=Visual Studio|rider=Rider|intellij=IntelliJ IDEA|pycharm=PyCharm|webstorm=WebStorm|goland=GoLand|clion=CLion|datagrip=DataGrip|dbeaver=DBeaver|eclipse=Eclipse|netbeans=NetBeans|neovim=Neovim|vim=Vim|emacs=Emacs|sublime=Sublime Text|zed=Zed|jupyter=Jupyter|androidstudio=Android Studio|xcode=Xcode|figma=Figma|blender=Blender|inkscape=Inkscape|gimp=GIMP|jira=Jira|confluence=Confluence|trello=Trello|notion=Notion|slack=Slack|mattermost=Mattermost|linear=Linear',
 'testing': 'pytest=pytest|junit=JUnit|jest=Jest|vitest=Vitest|mocha=Mocha|jasmine=Jasmine|cypressio=Cypress|playwright=Playwright|selenium=Selenium|puppeteer=Puppeteer|cucumber=Cucumber|k6=k6|gatling=Gatling|sonarqube=SonarQube|eslint=ESLint|browserstack=BrowserStack',
 'ai': 'pytorch=PyTorch|tensorflow=TensorFlow|keras=Keras|scikitlearn=scikit-learn|huggingface=Hugging Face|ollama=Ollama|opencv=OpenCV|anaconda=Anaconda|kaggle=Kaggle|googlecolab=Google Colab|kubeflow=Kubeflow|matplotlib=Matplotlib|seaborn=seaborn|plotly=Plotly|streamlit=Streamlit',
 'security': 'vault=Vault|okta=Okta|oauth=OAuth|jwt=JWT|wireguard=WireGuard|ssh=SSH|burpsuite=Burp Suite|kalilinux=Kali Linux|opnsense=OPNsense|pfsense=pfSense|teleport=Teleport',
 'integration': 'apachekafka=Apache Kafka|rabbitmq=RabbitMQ|nats=NATS|pulsar=Apache Pulsar|graphql=GraphQL|grpc=gRPC|openapi=OpenAPI|swagger=Swagger|postman=Postman|insomnia=Insomnia|bruno=Bruno|hoppscotch=Hoppscotch|n8n=n8n|nodered=Node-RED|socketio=Socket.IO|twilio=Twilio',
 'observability': 'prometheus=Prometheus|grafana=Grafana|grafanaloki=Grafana Loki|opentelemetry=OpenTelemetry|jaegertracing=Jaeger|datadog=Datadog|dynatrace=Dynatrace|newrelic=New Relic|sentry=Sentry|splunk=Splunk|kibana=Kibana|logstash=Logstash|beats=Beats|icinga=Icinga',
 'infrastructure': 'linux=Linux|ubuntu=Ubuntu|debian=Debian|redhat=Red Hat|fedora=Fedora|almalinux=AlmaLinux|rockylinux=Rocky Linux|alpinelinux=Alpine Linux|archlinux=Arch Linux|nixos=NixOS|windows11=Windows|apple=Apple|android=Android|raspberrypi=Raspberry Pi|arduino=Arduino|proxmox=Proxmox|vsphere=VMware vSphere|hyperv=Hyper-V|ceph=Ceph',
}
# Explicit omissions are reviewed rather than replaced with unrelated logos.
BRANDS['tools'] = BRANDS['tools'].replace('|sublime=Sublime Text','')
BRANDS['infrastructure'] = BRANDS['infrastructure'].replace('|alpinelinux=Alpine Linux','')

FILES = {
 'structured': 'JSON XML YAML TOML CSV TSV INI ENV CONF CONFIG PROTO AVRO PARQUET ORC ARROW NDJSON',
 'documents': 'PDF DOCX XLSX PPTX ODT ODS ODP TXT MD RTF HTML EPUB TEX LOG',
 'code': 'CS FS JAVA PY JS TS JSX TSX GO RS RB PHP SWIFT KT DART SQL SH PS1 C CPP H CSS SCSS VUE SVELTE',
 'packages': 'ZIP TAR GZ 7Z RAR JAR WAR NUPKG WHL DEB RPM APK EXE DLL SO WASM',
 'media': 'SVG PNG JPEG WEBP GIF AVIF ICO TIFF MP3 WAV FLAC MP4 WEBM MOV',
 'security': 'PEM CRT CER PFX P12 KEY PUB SIG ASC',
 'diagrams': 'DRAWIO BPMN XSD WSDL OPENAPI GRAPHQL IPYNB TF HCL DOCKERFILE MAKEFILE',
}

# Category / Lucide name / labels. Geometry remains traceable to its upstream source.
CONCEPTS = '''
infrastructure|server|Server|Servidor|Servidor
infrastructure|server-cog|Managed server|Servidor administrado|Servidor gerenciado
infrastructure|network|Network|Red|Rede
infrastructure|router|Router|Enrutador|Roteador
infrastructure|wifi|Wireless network|Red inalámbrica|Rede sem fio
infrastructure|ethernet-port|Ethernet port|Puerto Ethernet|Porta Ethernet
infrastructure|cable|Cable|Cable|Cabo
infrastructure|hard-drive|Disk storage|Almacenamiento en disco|Armazenamento em disco
infrastructure|hard-drive-download|Download to disk|Descarga a disco|Download para disco
infrastructure|cpu|Processor|Procesador|Processador
infrastructure|memory-stick|Memory|Memoria|Memória
infrastructure|gpu|GPU|GPU|GPU
infrastructure|microchip|Microchip|Microchip|Microchip
infrastructure|monitor|Workstation|Estación de trabajo|Estação de trabalho
infrastructure|laptop|Laptop|Portátil|Notebook
infrastructure|smartphone|Mobile device|Dispositivo móvil|Dispositivo móvel
infrastructure|tablet|Tablet|Tableta|Tablet
infrastructure|printer|Printer|Impresora|Impressora
infrastructure|satellite|Satellite|Satélite|Satélite
infrastructure|radio-tower|Radio tower|Torre de radio|Torre de rádio
infrastructure|usb|USB device|Dispositivo USB|Dispositivo USB
cloud|cloud|Cloud|Nube|Nuvem
cloud|cloud-upload|Cloud upload|Carga a la nube|Envio para nuvem
cloud|cloud-download|Cloud download|Descarga de la nube|Download da nuvem
cloud|cloud-off|Cloud unavailable|Nube no disponible|Nuvem indisponível
cloud|globe|Global service|Servicio global|Serviço global
cloud|map-pin|Region|Región|Região
cloud|building-2|Data center|Centro de datos|Centro de dados
cloud|container|Container|Contenedor|Contêiner
cloud|boxes|Cluster|Clúster|Cluster
cloud|layers|Platform layers|Capas de plataforma|Camadas de plataforma
data|database|Database|Base de datos|Banco de dados
data|database-backup|Database backup|Respaldo de base de datos|Backup de banco de dados
data|database-zap|Real-time data|Datos en tiempo real|Dados em tempo real
data|table-2|Table|Tabla|Tabela
data|table-properties|Schema|Esquema|Esquema
data|sheet|Spreadsheet|Hoja de cálculo|Planilha
data|chart-no-axes-combined|Analytics|Analítica|Análise
data|chart-pie|Distribution|Distribución|Distribuição
data|chart-bar|Metrics by category|Métricas por categoría|Métricas por categoria
data|filter|Filter|Filtro|Filtro
data|funnel|Data funnel|Embudo de datos|Funil de dados
data|binary|Binary data|Datos binarios|Dados binários
data|archive|Archive|Archivo histórico|Arquivo histórico
data|warehouse|Data warehouse|Almacén de datos|Armazém de dados
data|search|Search|Búsqueda|Busca
data|tags|Metadata tags|Etiquetas de metadatos|Etiquetas de metadados
security|shield|Security boundary|Límite de seguridad|Limite de segurança
security|shield-check|Verified control|Control verificado|Controle verificado
security|shield-alert|Security alert|Alerta de seguridad|Alerta de segurança
security|shield-off|Unprotected|Sin protección|Sem proteção
security|lock-keyhole|Locked resource|Recurso bloqueado|Recurso bloqueado
security|unlock-keyhole|Unlocked resource|Recurso desbloqueado|Recurso desbloqueado
security|key-round|Secret key|Clave secreta|Chave secreta
security|fingerprint|Biometric authentication|Autenticación biométrica|Autenticação biométrica
security|user-check|Authorized identity|Identidad autorizada|Identidade autorizada
security|user-lock|Restricted identity|Identidad restringida|Identidade restrita
security|scan-face|Face verification|Verificación facial|Verificação facial
security|file-key|Key file|Archivo de clave|Arquivo de chave
security|file-check|Verified document|Documento verificado|Documento verificado
security|badge-check|Certificate|Certificado|Certificado
security|eye-off|Privacy|Privacidad|Privacidade
security|scan-line|Inspection|Inspección|Inspeção
security|siren|Incident|Incidente|Incidente
security|vault|Secrets vault|Bóveda de secretos|Cofre de segredos
integration|plug|Integration port|Puerto de integración|Porta de integração
integration|unplug|Disconnected integration|Integración desconectada|Integração desconectada
integration|webhook|Webhook|Webhook|Webhook
integration|braces|API payload|Carga de API|Conteúdo de API
integration|radio|Event broadcast|Difusión de eventos|Difusão de eventos
integration|mail|Message|Mensaje|Mensagem
integration|mails|Message queue|Cola de mensajes|Fila de mensagens
integration|send|Send message|Enviar mensaje|Enviar mensagem
integration|inbox|Inbox|Bandeja de entrada|Caixa de entrada
integration|arrow-left-right|Request and reply|Solicitud y respuesta|Solicitação e resposta
integration|repeat-2|Retry|Reintento|Nova tentativa
integration|split|Split flow|Dividir flujo|Dividir fluxo
integration|merge|Merge flow|Combinar flujo|Combinar fluxo
integration|route|Routing|Enrutamiento|Roteamento
integration|waypoints|Endpoints|Puntos de conexión|Pontos de conexão
integration|workflow|Workflow|Flujo de trabajo|Fluxo de trabalho
devops|git-branch|Branch|Rama|Ramificação
devops|git-merge|Merge|Fusión|Mesclagem
devops|git-pull-request|Pull request|Solicitud de cambios|Solicitação de alterações
devops|git-commit-horizontal|Commit|Commit|Commit
devops|package|Package|Paquete|Pacote
devops|package-check|Verified artifact|Artefacto verificado|Artefato verificado
devops|hammer|Build|Compilación|Compilação
devops|rocket|Deployment|Despliegue|Implantação
devops|terminal|Terminal|Terminal|Terminal
devops|settings-2|Configuration|Configuración|Configuração
devops|wrench|Maintenance|Mantenimiento|Manutenção
devops|history|Rollback history|Historial de reversión|Histórico de reversão
testing|test-tube|Test|Prueba|Teste
testing|flask-conical|Experiment|Experimento|Experimento
testing|bug|Defect|Defecto|Defeito
testing|bug-off|Defect resolved|Defecto resuelto|Defeito resolvido
testing|check-check|Checks passed|Verificaciones aprobadas|Verificações aprovadas
testing|list-checks|Test checklist|Lista de pruebas|Lista de testes
testing|gauge|Performance|Rendimiento|Desempenho
testing|accessibility|Accessibility|Accesibilidad|Acessibilidade
observability|activity|Health signal|Señal de salud|Sinal de saúde
observability|heart-pulse|Service health|Salud del servicio|Saúde do serviço
observability|bell|Notification|Notificación|Notificação
observability|bell-off|Notifications muted|Notificaciones silenciadas|Notificações silenciadas
observability|logs|Logs|Registros|Registros
observability|chart-line|Time series|Serie temporal|Série temporal
observability|timer|Latency|Latencia|Latência
observability|alarm-clock|Timeout|Tiempo de espera|Tempo limite
observability|target|Service objective|Objetivo del servicio|Objetivo do serviço
observability|radar|Detection|Detección|Detecção
observability|circle-alert|Warning|Advertencia|Aviso
observability|circle-x|Failure|Fallo|Falha
ai|brain|Model reasoning|Razonamiento del modelo|Raciocínio do modelo
ai|brain-circuit|Neural model|Modelo neuronal|Modelo neural
ai|bot|Agent|Agente|Agente
ai|bot-message-square|Assistant|Asistente|Assistente
ai|sparkles|Generated content|Contenido generado|Conteúdo gerado
ai|scan-text|Text extraction|Extracción de texto|Extração de texto
ai|audio-lines|Audio processing|Procesamiento de audio|Processamento de áudio
ai|image|Image input|Entrada de imagen|Entrada de imagem
ai|messages-square|Conversation|Conversación|Conversa
ai|book-open|Knowledge base|Base de conocimiento|Base de conhecimento
ai|component|Embedding|Representación vectorial|Representação vetorial
ai|sliders-horizontal|Model parameters|Parámetros del modelo|Parâmetros do modelo
work|user|User|Usuario|Usuário
work|users|Team|Equipo|Equipe
work|contact|Contact|Contacto|Contato
work|briefcase-business|Business|Negocio|Negócio
work|headset|Support|Soporte|Suporte
work|calendar-days|Schedule|Calendario|Calendário
work|clock|Time|Tiempo|Tempo
work|clipboard-list|Task list|Lista de tareas|Lista de tarefas
work|milestone|Milestone|Hito|Marco
work|flag|Goal|Meta|Meta
work|circle-check|Approved|Aprobado|Aprovado
work|circle-pause|Paused|En pausa|Em pausa
work|circle-help|Question|Pregunta|Pergunta
work|lightbulb|Idea|Idea|Ideia
work|pencil-ruler|Design|Diseño|Projeto
work|presentation|Presentation|Presentación|Apresentação
'''
