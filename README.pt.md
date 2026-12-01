<p align="center"><img src="./assets/icon.svg" alt="Matios.Architecture.Kit" width="150"/></p>
<h1 align="center">Matios.Architecture.Kit</h1>
<p align="center">Kit profissional e editável de arquitetura para diagrams.net.<br>Vetores nativos · Modelo C4 · Conectores flexíveis · Multilíngue</p>
<p align="center">
<img src="https://img.shields.io/badge/version-1.0.0-blue" alt="1.0.0"/>
<img src="https://img.shields.io/badge/modules-14-7951C6" alt="14 modules"/>
<img src="https://img.shields.io/badge/library_entries-3819-008C77" alt="3819 library entries including variants"/>
<img src="https://img.shields.io/badge/languages-EN%20%7C%20ES%20%7C%20PT-008C77" alt="EN ES PT"/>
<img src="https://img.shields.io/badge/diagrams.net-native-F08705" alt="Native Draw.io"/><br>
<a href="README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a>
</p>

---

## Por que Matios Architecture Kit

Uma identidade visual para arquitetura de software. Use formas e conectores nativos em vez de ícones estáticos para editar, conectar e documentar sistemas.

## Recursos

| Recurso | Descrição |
|---|---|
| Edição nativa | Grupos, formas e conectores; geometria e rótulos editáveis |
| Portátil | Bibliotecas XML offline e configuração JSON autocontida |
| Modular | 14 painéis independentes; os módulos opcionais podem ser instalados separadamente |
| Multilíngue | Rótulos em inglês, espanhol e português |
| Reutilizável | Exemplos editáveis e recursos SVG/PNG independentes |

## Coleções

14 módulos · 3.819 entradas de biblioteca. As quantidades incluem as variantes de tema e apresentação disponíveis; não equivalem a conceitos únicos. Core e C4 formam a base de 185 entradas.

| Módulo | Entradas | Conteúdo |
|---|---:|---|
| [MATIOS Core](MATIOS_Core.xml) | 111 | Infraestrutura, serviços, usuários, dados, limites e conectores. |
| [MATIOS C4](MATIOS_C4.xml) | 74 | Contexto, contêineres, componentes, código, visões dinâmicas e implantação. |
| [MATIOS UML2](src/Matios.Architecture.Kit.UML2/MATIOS_UML2.xml) | 136 | Diagramas UML estruturais e comportamentais. |
| [MATIOS BPMN](src/Matios.Architecture.Kit.BPMN/MATIOS_BPMN.xml) | 222 | Processos, colaboração, coreografia e conversação. |
| [MATIOS Security](src/Matios.Architecture.Kit.Security/MATIOS_Security.xml) | 130 | Ameaças, identidade, Zero Trust e operações de segurança. |
| [MATIOS Cloud](src/Matios.Architecture.Kit.Cloud/MATIOS_Cloud.xml) | 126 | Fundamentos de nuvem, computação, dados e resiliência híbrida. |
| [MATIOS AI](src/Matios.Architecture.Kit.AI/MATIOS_AI.xml) | 142 | Inferência, recuperação, agentes, ferramentas e garantia. |
| [MATIOS Data](src/Matios.Architecture.Kit.Data/MATIOS_Data.xml) | 154 | Modelagem, movimentação, plataformas e governança de dados. |
| [MATIOS DevOps](src/Matios.Architecture.Kit.DevOps/MATIOS_DevOps.xml) | 148 | Controle de código, builds, entrega e operações. |
| [MATIOS Integration](src/Matios.Architecture.Kit.Integration/MATIOS_Integration.xml) | 178 | Conectividade, roteamento, mensageria e confiabilidade. |
| [MATIOS Observability](src/Matios.Architecture.Kit.Observability/MATIOS_Observability.xml) | 162 | Instrumentação, pipelines, objetivos e resposta a incidentes. |
| [MATIOS Icons](src/Matios.Architecture.Kit.Icons/MATIOS_Icons.xml) | 2132 | 533 marcas tecnológicas, conceitos e formatos distintos, em quatro variantes. |
| [MATIOS Blocks](src/Matios.Architecture.Kit.Blocks/MATIOS_Blocks.xml) | 32 | Fichas reutilizáveis, espaços de composição e estruturas de revisão. |
| [MATIOS Network](src/Matios.Architecture.Kit.Network/MATIOS_Network.xml) | 72 | Símbolos de topologia, portas numeradas, equipamentos físicos, racks e enlaces editáveis. |
| **Total · 14 módulos** | **3819** | |

[Instalar todos os módulos](MATIOS_All_Modules_Configuration.json) · [Guia de instalação](docs/installation.md#load-all-fourteen-matios-palettes)

---

## Início rápido

### Instalar os 14 módulos

Use [MATIOS_All_Modules_Configuration.json](MATIOS_All_Modules_Configuration.json)
para carregar os quatorze painéis MATIOS e suas 3.819 entradas.

As capturas mostram a interface em espanhol e a configuração original de onze
painéis. Elas indicam onde estão os controles; use a lista atual abaixo, que também
inclui **Icons, Blocks e Network**. Clique em uma imagem para vê-la no tamanho original.

**1. Abrir a configuração.** Faça backup da configuração e das preferências atuais.
No Draw.io, acesse **Extras → Configuração** (na captura: **Extras → Configuración**).

[![Etapa 1: menu Extras com Configuración selecionado](docs/assets/installation/01-extras-configuration.png)](docs/assets/installation/01-extras-configuration.png)

**2. Carregar o JSON completo.** Abra como texto sem formatação ou baixe o arquivo
de todos os módulos indicado acima. Copie todo o conteúdo para a aba **JSON**.
Substitua a configuração anterior se ela contiver apenas MATIOS; se houver ajustes
personalizados de outros recursos, integre-os à nova configuração antes de aplicar.
Clique em **Aplicar** e reinicie o Draw.io. A configuração já contém os quatorze módulos;
um perfil existente ainda pode mostrar apenas os painéis selecionados anteriormente.

[![Etapa 2: configuração JSON com os botões Preferencias e Aplicar](docs/assets/installation/02-configuration-json.png)](docs/assets/installation/02-configuration-json.png)

**3. Ativar os painéis ausentes nas Preferências.** Se aparecerem apenas Core/C4 ou
uma seleção anterior, volte a **Extras → Configuração → Preferências** (na captura:
**Preferencias**). Localize a string `"libraries"`. Acrescente os identificadores
ausentes desta lista atual, separados por ponto e vírgula, preservando os existentes
sem criar duplicatas:

```text
matios-core;matios-c4;matios-uml2;matios-bpmn;matios-security;matios-cloud;matios-ai;matios-data;matios-devops;matios-integration;matios-observability;matios-icons;matios-blocks;matios-network
```

[![Etapa 3: campo libraries selecionado nas preferências, com os onze módulos MATIOS originais](docs/assets/installation/03-preferences-libraries.png)](docs/assets/installation/03-preferences-libraries.png)

Altere apenas o valor de `"libraries"` e mantenha a estrutura válida do JSON.
**Não cole a configuração completa nas Preferências nem redefina suas preferências.**
A configuração define as bibliotecas; as Preferências selecionam os painéis visíveis.
A captura é anterior a Icons, Blocks e Network; seus identificadores estão incluídos acima.
Também é possível ativar os painéis ausentes em **Mais formas → MATIOS KIT**.

**4. Aplicar, reiniciar e conferir.** Clique em **Aplicar** nas Preferências e reinicie o Draw.io.
Confira se a barra lateral inclui **Core, C4, UML2, BPMN, Security, Cloud, AI, Data,
DevOps, Integration, Observability, Icons, Blocks e Network**. Se algum estiver ausente,
verifique a configuração conjunta e a seleção salva em `libraries`.
Feche bibliotecas XML MATIOS duplicadas caso já tenham sido importadas manualmente.

O proprietário confirmou o carregamento dos onze painéis originais após a alteração
nas Preferências. Estas capturas não comprovam a aceitação de Icons, Blocks ou Network;
suas verificações interativas continuam pendentes.
[Detalhes de instalação e solução de problemas (inglês)](docs/installation.md#existing-profiles-only-core-and-c4-appear).

### Opcional: apenas Core e C4

Para o kit base, use [MATIOS_DrawIO_Configuration.json](MATIOS_DrawIO_Configuration.json)
no mesmo diálogo de configuração, aplique, reinicie e selecione Core/C4 em Mais formas.
O [ZIP base](dist/MATIOS_Architecture_Kit_v1.0.zip) contém esse instalador histórico;
ele não é o instalador de todos os módulos.
Para instalação manual portátil, use **Arquivo → Abrir biblioteca de → Dispositivo** com
[MATIOS_Core.xml](MATIOS_Core.xml) e [MATIOS_C4.xml](MATIOS_C4.xml).
[MATIOS_Complete.xml](MATIOS_Complete.xml) é um único painel plano de Core/C4, não os quatorze módulos.
Não importe o ZIP nem carregue as mesmas bibliotecas por JSON e XML simultaneamente.

## Galeria visual

As prévias são exportadas com Draw.io Desktop a partir dos diagramas editáveis MATIOS incluídos. Componentes maiores, textos legíveis e composições verticais compactas se adaptam à largura do README. Cada exemplo inclui SVG vetorial, PNG de alta resolução exportado na escala 3×, `.drawio` nativo e `.xml` equivalente.

As prévias usam SVG vetorial para manter textos e linhas nítidos em qualquer nível de zoom. Clique em uma prévia para abrir o vetor; os downloads PNG continuam disponíveis.

### 01 · Arquitetura web multicamadas

[![01 · Arquitetura web multicamadas](samples/pt/base/core/multitier-web/light/architecture.svg)](samples/pt/base/core/multitier-web/light/architecture.svg)

[Draw.io](samples/pt/base/core/multitier-web/light/architecture.drawio) · [XML](samples/pt/base/core/multitier-web/light/architecture.xml) · [SVG](samples/pt/base/core/multitier-web/light/architecture.svg) · [PNG](samples/pt/base/core/multitier-web/light/architecture.png)
### 02 · Microsserviços e eventos

[![02 · Microsserviços e eventos](samples/pt/base/core/microservices-events/light/architecture.svg)](samples/pt/base/core/microservices-events/light/architecture.svg)

[Draw.io](samples/pt/base/core/microservices-events/light/architecture.drawio) · [XML](samples/pt/base/core/microservices-events/light/architecture.xml) · [SVG](samples/pt/base/core/microservices-events/light/architecture.svg) · [PNG](samples/pt/base/core/microservices-events/light/architecture.png)
### C2 Contêineres · Claro

[![C2 Contêineres · Claro](samples/pt/base/c4/c2-container/light/architecture.svg)](samples/pt/base/c4/c2-container/light/architecture.svg)

[Draw.io](samples/pt/base/c4/c2-container/light/architecture.drawio) · [XML](samples/pt/base/c4/c2-container/light/architecture.xml) · [SVG](samples/pt/base/c4/c2-container/light/architecture.svg) · [PNG](samples/pt/base/c4/c2-container/light/architecture.png)
### Diagrama de implantação · Escuro

[![Diagrama de implantação · Escuro](samples/pt/base/c4/deployment-diagram/dark/architecture.svg)](samples/pt/base/c4/deployment-diagram/dark/architecture.svg)

[Draw.io](samples/pt/base/c4/deployment-diagram/dark/architecture.drawio) · [XML](samples/pt/base/c4/deployment-diagram/dark/architecture.xml) · [SVG](samples/pt/base/c4/deployment-diagram/dark/architecture.svg) · [PNG](samples/pt/base/c4/deployment-diagram/dark/architecture.png)
### Conectores flexíveis

[![Conectores flexíveis](samples/pt/base/connectors/bendable-connectors/light/architecture.svg)](samples/pt/base/connectors/bendable-connectors/light/architecture.svg)

[Draw.io](samples/pt/base/connectors/bendable-connectors/light/architecture.drawio) · [XML](samples/pt/base/connectors/bendable-connectors/light/architecture.xml) · [SVG](samples/pt/base/connectors/bendable-connectors/light/architecture.svg) · [PNG](samples/pt/base/connectors/bendable-connectors/light/architecture.png)

**[Veja os 22 exemplos](samples/pt/base/README.md)**

---

## Conectores flexíveis

Oito conectores nativos adicionais: L, Z, U, bidirecional, assíncrono, erro, arredondado e curvo. Arraste um segmento ou adicione pontos de passagem; conecte as extremidades às formas. Descreva o objetivo das relações C4 e, quando pertinente, o protocolo.

## Internacionalização

Inglês é o idioma base e de fallback. Rótulos compatíveis incluem metadados nativos `label_en`, `label_es`, `label_pt` e `label_pt-br`; selecione Extras → Idioma do diagrama (`en`, `es`, `pt`, `pt-br`) em um editor compatível. O idioma da interface não é forçado. Os títulos da biblioteca são textos fixos trilíngues; editar traduções pode exigir alterar os dados da forma. Imagens estáticas e catálogos históricos não mudam de idioma. A tradução em português é orientada ao Brasil.

## Estrutura do repositório

```text
matios-architecture-kit/
├── .github/workflows/
├── assets/
├── src/Matios.Architecture.Kit.Core/
├── src/Matios.Architecture.Kit.C4/
├── src/Matios.Architecture.Kit.UML2/
├── src/Matios.Architecture.Kit.BPMN/
├── src/Matios.Architecture.Kit.Security/
├── catalogs/
├── samples/en/ | es/ | pt/
│   ├── base/ (core, c4, connectors)
│   ├── uml2/
│   ├── bpmn/
│   ├── security/
│   ├── cloud/
│   ├── ai/
│   ├── data/
│   ├── devops/
│   ├── integration/
│   └── observability/
│       └── <scenario>/<light|dark>/
├── locales/
├── docs/
├── scripts/
├── tests/
├── dist/
├── MATIOS_DrawIO_Configuration.json
├── MATIOS_Core.xml
├── MATIOS_C4.xml
├── MATIOS_Complete.xml
└── README.md | README.es.md | README.pt.md
```

[Sample folder guide and module index](samples/README.md)

## Estado e compatibilidade

Candidato à primeira versão 1.0.0. A validação estrutural é automatizada; as prévias são exportadas com Draw.io Desktop. Ainda é necessário testar manualmente a importação de bibliotecas, a troca de idioma e a edição no Draw.io Desktop e diagrams.net. As visões C4 são diagramas manuais, não um modelo semântico sincronizado. Sem dependências de execução além do Draw.io; ferramentas de prévia são opcionais.

## Roteiro

Optional **[UML2 preview](src/Matios.Architecture.Kit.UML2/README.md)**:
136 native palette entries and 96 editable examples in the **MATIOS Signature** style; separate from the original
installer, with editor acceptance pending.
**[Portuguese examples](samples/pt/uml2/README.md)** ·
[Offline gallery](src/Matios.Architecture.Kit.UML2/gallery.html).

Optional **[BPMN preview](src/Matios.Architecture.Kit.BPMN/README.md)**:
**222 native palette entries** and **96 editable examples** in **MATIOS Signature**:
process, collaboration, choreography and conversation, with transactions,
compensation, event subprocesses, data artifacts and bendable connectors.
**[Browse BPMN examples](samples/pt/bpmn/README.md)** ·
**[Offline gallery](src/Matios.Architecture.Kit.BPMN/gallery.html)**.
Each example includes DRAWIO/XML, vector SVG and high-resolution PNG.
Independent optional palette; interactive editor acceptance remains pending.

[![MATIOS Signature BPMN](samples/pt/bpmn/collaboration/dark/architecture.svg)](samples/pt/bpmn/collaboration/dark/architecture.svg)

The optional **[Security preview](src/Matios.Architecture.Kit.Security/README.md)** adds
**130 native palette entries** and **96 editable examples** in **MATIOS Signature**:
threats, identity and access, Zero Trust and security operations. Includes native
trust boundaries, OAuth/PKCE and passkey flows, policy enforcement and recovery reviews.
**[Browse Security examples](samples/pt/security/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Security/gallery.html)**.
DRAWIO/XML, vector SVG and high-resolution PNG are included. Interactive editor
acceptance remains a separate gate.

[![MATIOS Signature Security](samples/pt/security/zero-trust/dark/architecture.svg)](samples/pt/security/zero-trust/dark/architecture.svg)

## Optional Cloud preview

**[Cloud installation and guide](src/Matios.Architecture.Kit.Cloud/README.md)** ·
**[Browse Cloud examples](samples/pt/cloud/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Cloud/gallery.html)**.

126 MATIOS Signature entries and 96 localized examples cover foundations,
compute, data and hybrid resilience, with native scopes and flexible connectors.

[![MATIOS Signature Cloud](samples/pt/cloud/multi-zone-web/dark/architecture.svg)](samples/pt/cloud/multi-zone-web/dark/architecture.svg)

## Optional AI preview

**[AI installation and guide](src/Matios.Architecture.Kit.AI/README.md)** ·
**[Browse AI examples](samples/pt/ai/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.AI/gallery.html)**.

142 MATIOS Signature entries and 96 editable examples cover inference, RAG,
embeddings, agents, tools, MCP and evaluation in English, Spanish and Portuguese.
Native scopes, bendable arrows, vector SVG and 3× PNG previews are included.
Interactive editor acceptance remains a separate check.

[![MATIOS Signature AI](samples/pt/ai/hybrid-rag/dark/architecture.svg)](samples/pt/ai/hybrid-rag/dark/architecture.svg)

## Optional Data preview

**[Data installation and guide](src/Matios.Architecture.Kit.Data/README.md)** ·
**[Browse Data examples](samples/pt/data/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Data/gallery.html)**.

154 MATIOS Signature entries and 96 editable examples cover relational and
star models, ETL/ELT, CDC, streaming, lakehouse, quality and lineage. Includes
native field rows, crow's-foot cardinalities, bendable edges, vector SVG and
3× PNG in EN/ES/PT and light/dark themes. Editor acceptance remains separate.

[![MATIOS Signature Data](samples/pt/data/relational-orders/dark/architecture.svg)](samples/pt/data/relational-orders/dark/architecture.svg)

## Optional DevOps preview

**[DevOps installation and guide](src/Matios.Architecture.Kit.DevOps/README.md)** ·
**[Browse DevOps examples](samples/pt/devops/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.DevOps/gallery.html)**.

148 native palette entries and 96 editable examples in EN/ES/PT, light and dark.
Source review, isolated CI, artifact provenance, OIDC, infrastructure plans,
GitOps, progressive delivery and recovery share MATIOS Signature geometry.
The diagram palette stays fixed when the editor appearance changes.

[![MATIOS Signature DevOps](samples/pt/devops/blue-green-release/dark/architecture.svg)](samples/pt/devops/blue-green-release/dark/architecture.svg)

## Optional Integration preview

**[Integration installation and guide](src/Matios.Architecture.Kit.Integration/README.md)** ·
**[Browse Integration examples](samples/pt/integration/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Integration/gallery.html)**.

178 native palette entries and 96 editable examples in EN/ES/PT, light and dark.
API/webhook ingress, adapters, routing, aggregation, pub-sub, transactional outbox,
idempotent inbox, retries, sagas and claim checks share MATIOS Signature geometry.
Native scopes and bendable arrows preserve explicit message and failure contracts.

[![MATIOS Signature Integration](samples/pt/integration/transactional-outbox/dark/architecture.svg)](samples/pt/integration/transactional-outbox/dark/architecture.svg)

## Optional Observability preview

**[Observability installation and guide](src/Matios.Architecture.Kit.Observability/README.md)** ·
**[Browse Observability examples](samples/pt/observability/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Observability/gallery.html)**.

162 native palette entries and 96 editable examples in EN/ES/PT, light and dark.
Traces, metrics, logs, collection pipelines, SLI/SLO, burn-rate alerts and incident
response share MATIOS Signature geometry, native scopes and bendable arrows.

[![MATIOS Signature Observability](samples/pt/observability/burn-rate-alerts/dark/architecture.svg)](samples/pt/observability/burn-rate-alerts/dark/architecture.svg)

All currently planned modules have a local preview; interactive acceptance and
release gates remain open.
See the delivery tasks in [ROADMAP.md](ROADMAP.md).

## MATIOS Icons — coleção de ícones independentes

**533 ícones distintos · 14 categorias · 2.132 entradas de apresentação.**
287 marcas de tecnologia, 141 conceitos técnicos e 105 formatos de arquivo.
Ícones avulsos e com moldura Signature, nos temas claro e escuro, com rótulos e
exemplos EN/ES/PT. Os símbolos são SVG incorporados; molduras, rótulos e conectores são editáveis.

[Galeria com busca](src/Matios.Architecture.Kit.Icons/gallery.html) ·
[Instalação](src/Matios.Architecture.Kit.Icons/README.md) ·
[Pacote independente](dist/MATIOS_Icons_preview.zip) ·
[Fontes e licenças](src/Matios.Architecture.Kit.Icons/THIRD_PARTY_NOTICES.md)

**Logotipos e marcas de terceiros:** Todos os direitos sobre os logotipos, nomes comerciais e marcas incluídos pertencem aos seus respectivos titulares. A MATIOS não reivindica sua propriedade. Eles são incluídos exclusivamente para identificar as tecnologias representadas, sem implicar afiliação, patrocínio ou aprovação de seus titulares. A licença da MATIOS não concede direitos sobre essas marcas.

[![Formatos de arquivo MATIOS Icons](samples/pt/icons/file-formats/dark/architecture.svg)](samples/pt/icons/file-formats/dark/architecture.svg)


## MATIOS Blocks — composições reutilizáveis

**16 blocos nativos · 32 entradas claras/escuras · 48 exemplos EN/ES/PT.**
Fichas de tecnologia, serviços, dados e eventos; limites de agentes, dependências,
espaços de composição, decisões, riscos, premissas, listas de revisão, medições,
cabeçalhos e faixas de tecnologias. Edite cada campo e agrupe componentes
existentes dentro dos espaços nativos.

[Galeria e inventário](src/Matios.Architecture.Kit.Blocks/gallery.html) ·
[Instalação e edição](src/Matios.Architecture.Kit.Blocks/README.md) ·
[Pacote independente](dist/MATIOS_Blocks_preview.zip) ·
[Fontes e avisos de marcas](src/Matios.Architecture.Kit.Blocks/THIRD_PARTY_NOTICES.md)

[![Composição de plataforma MATIOS Blocks](samples/pt/blocks/platform-composition/dark/architecture.svg)](samples/pt/blocks/platform-composition/dark/architecture.svg)

## MATIOS Network — equipamentos de rede

30 formas de equipamentos e seis tipos de enlace, em claro/escuro: **72 entradas**.
Switches com 24/48 portas numeradas, patch panels, APs, roteadores, firewalls
e racks de 12U/24U/42U, com conexões a portas nativas e equipamentos filhos
editáveis. **60 exemplos** em português, inglês e espanhol; SVG vetorial e PNG 3×.

[Galeria](src/Matios.Architecture.Kit.Network/gallery.html) ·
[Uso e instalação](src/Matios.Architecture.Kit.Network/README.md) ·
[Pacote independente](dist/MATIOS_Network_preview.zip)

[![MATIOS Network](samples/pt/network/copper-fronts/dark/architecture.svg)](samples/pt/network/copper-fronts/dark/architecture.svg)

## Documentação

- [Design standard](docs/design.md) · [Installation](docs/installation.md)
- [Internationalization](docs/internationalization.md) · [Release checklist](RELEASING.md)
- [Architecture decisions](docs/adr/0001-native-modular-libraries.md) · [Validation](docs/validation.md)
- [Core / C4](docs/modules/collections.md) · [Changelog](CHANGELOG.md)

## Contribuições

Issues e pull requests são bem-vindos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md) e o [padrão de design](docs/design.md).

## Licença

[Licença: MIT](LICENSE). Licença MIT proposta — © Matios SpA. O responsável deve confirmar direitos e licença antes da publicação.

## Apoio

Se o projeto economizar seu tempo, você pode apoiar seu desenvolvimento pelos mesmos canais da Matios SpA usados no Forge.

[![Support on Ko-fi](https://img.shields.io/badge/Ko--fi-Support%20me-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/matiosspa)

<details>
<summary><strong>🪙 Donate with crypto</strong></summary>

<br>

| Network | Address |
|---|---|
| **Ethereum / EVM** (ETH, USDC, …) | `0x5ea6F302Fb8a9865540FfCC42F7264c996532dC3` |
| **Bitcoin** (native SegWit) | `bc1qv43are3facy6lyuzp5qpdqpt8x7tcz2cx3aspe` |
| **Solana** (SOL, SPL) | `BYtfMGEoxBLf5DMPoLyebUJpEh1hW9jGEvjiaEiuRmjw` |
| **TRON** (USDT-TRC20) | `TFHuJKpPNZcdEPsfCknDpvY6CzQbpWYGUv` |

</details>

---

<p align="center"><strong>Matios.Architecture.Kit</strong><br>Uma identidade visual. Infinitas arquiteturas.</p>
