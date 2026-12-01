<p align="center"><img src="./assets/icon.svg" alt="Matios.Architecture.Kit" width="150"/></p>
<h1 align="center">Matios.Architecture.Kit</h1>
<p align="center">Kit profesional y editable de diseño arquitectónico para diagrams.net.<br>Vectores nativos · Modelo C4 · Conectores flexibles · Multilenguaje</p>
<p align="center">
<img src="https://img.shields.io/badge/version-1.0.0-blue" alt="1.0.0"/>
<img src="https://img.shields.io/badge/modules-14-7951C6" alt="14 modules"/>
<img src="https://img.shields.io/badge/library_entries-3819-008C77" alt="3819 library entries including variants"/>
<img src="https://img.shields.io/badge/languages-EN%20%7C%20ES%20%7C%20PT-008C77" alt="EN ES PT"/>
<img src="https://img.shields.io/badge/diagrams.net-native-F08705" alt="Native Draw.io"/><br>
<a href="README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a>
</p>

---

## Por qué Matios Architecture Kit

Una identidad visual para la arquitectura de software. Utiliza formas y conectores nativos en lugar de iconos estáticos cuando necesites editar, conectar y documentar un sistema.

## Características

| Característica | Descripción |
|---|---|
| Edición nativa | Grupos, formas y conectores; geometría y etiquetas editables |
| Portable | Bibliotecas XML offline y configuración JSON autocontenida |
| Modular | 14 paneles independientes; los módulos opcionales se pueden instalar por separado |
| Multilenguaje | Etiquetas en inglés, español y portugués |
| Reutilizable | Ejemplos editables y recursos SVG/PNG independientes |

## Colecciones

14 módulos · 3.819 entradas de biblioteca. Las cantidades incluyen las variantes de tema y presentación disponibles; no equivalen a conceptos únicos. Core y C4 forman la base de 185 entradas.

| Módulo | Entradas | Contenido |
|---|---:|---|
| [MATIOS Core](MATIOS_Core.xml) | 111 | Infraestructura, servicios, usuarios, datos, límites y conectores. |
| [MATIOS C4](MATIOS_C4.xml) | 74 | Contexto, contenedores, componentes, código, vistas dinámicas y despliegue. |
| [MATIOS UML2](src/Matios.Architecture.Kit.UML2/MATIOS_UML2.xml) | 136 | Diagramas UML estructurales y de comportamiento. |
| [MATIOS BPMN](src/Matios.Architecture.Kit.BPMN/MATIOS_BPMN.xml) | 222 | Procesos, colaboración, coreografía y conversación. |
| [MATIOS Security](src/Matios.Architecture.Kit.Security/MATIOS_Security.xml) | 130 | Amenazas, identidad, Zero Trust y operaciones de seguridad. |
| [MATIOS Cloud](src/Matios.Architecture.Kit.Cloud/MATIOS_Cloud.xml) | 126 | Fundamentos de nube, cómputo, datos y resiliencia híbrida. |
| [MATIOS AI](src/Matios.Architecture.Kit.AI/MATIOS_AI.xml) | 142 | Inferencia, recuperación, agentes, herramientas y aseguramiento. |
| [MATIOS Data](src/Matios.Architecture.Kit.Data/MATIOS_Data.xml) | 154 | Modelado, movimiento, plataformas y gobierno de datos. |
| [MATIOS DevOps](src/Matios.Architecture.Kit.DevOps/MATIOS_DevOps.xml) | 148 | Control de código, compilación, entrega y operaciones. |
| [MATIOS Integration](src/Matios.Architecture.Kit.Integration/MATIOS_Integration.xml) | 178 | Conectividad, enrutamiento, mensajería y confiabilidad. |
| [MATIOS Observability](src/Matios.Architecture.Kit.Observability/MATIOS_Observability.xml) | 162 | Instrumentación, pipelines, objetivos y respuesta a incidentes. |
| [MATIOS Icons](src/Matios.Architecture.Kit.Icons/MATIOS_Icons.xml) | 2132 | 533 marcas tecnológicas, conceptos y formatos distintos, en cuatro variantes. |
| [MATIOS Blocks](src/Matios.Architecture.Kit.Blocks/MATIOS_Blocks.xml) | 32 | Fichas reutilizables, espacios de composición y estructuras de revisión. |
| [MATIOS Network](src/Matios.Architecture.Kit.Network/MATIOS_Network.xml) | 72 | Símbolos de topología, puertos numerados, equipos físicos, racks y enlaces editables. |
| **Total · 14 módulos** | **3819** | |

[Instalar todos los módulos](MATIOS_All_Modules_Configuration.json) · [Guía de instalación](docs/installation.md#load-all-fourteen-matios-palettes)

---

## Inicio rápido

### Instalar los 14 módulos

Usa [MATIOS_All_Modules_Configuration.json](MATIOS_All_Modules_Configuration.json)
para cargar los catorce paneles MATIOS y sus 3.819 entradas.

Las capturas muestran la interfaz en español y la configuración original de once
paneles. Sirven para ubicar los controles; usa la lista actual de abajo, que también
incluye **Icons, Blocks y Network**. Haz clic en una imagen para verla en tamaño original.

**1. Abrir la configuración.** Respalda tu configuración y tus preferencias actuales.
En Draw.io, entra en **Extras → Configuración**.

[![Paso 1: menú Extras con Configuración seleccionado](docs/assets/installation/01-extras-configuration.png)](docs/assets/installation/01-extras-configuration.png)

**2. Cargar el JSON completo.** Abre como texto sin formato o descarga el archivo de
todos los módulos enlazado arriba. Copia todo su contenido en la pestaña **JSON**.
Reemplaza la configuración anterior si solo contiene MATIOS; si tienes ajustes
personalizados ajenos al kit, intégralos con la nueva configuración antes de aplicar.
Pulsa **Aplicar** y reinicia Draw.io. La configuración ya contiene los catorce módulos;
un perfil existente puede seguir mostrando únicamente los paneles que tenía seleccionados.

[![Paso 2: configuración JSON con los botones Preferencias y Aplicar](docs/assets/installation/02-configuration-json.png)](docs/assets/installation/02-configuration-json.png)

**3. Activar los paneles faltantes en Preferencias.** Si solo aparecen Core/C4 o una
selección anterior, vuelve a **Extras → Configuración → Preferencias**.
Busca la cadena `"libraries"`. Agrega los identificadores que falten de esta lista
actual, separados por punto y coma, conservando los existentes y evitando duplicados:

```text
matios-core;matios-c4;matios-uml2;matios-bpmn;matios-security;matios-cloud;matios-ai;matios-data;matios-devops;matios-integration;matios-observability;matios-icons;matios-blocks;matios-network
```

[![Paso 3: campo libraries seleccionado en Preferencias, con los once módulos MATIOS originales](docs/assets/installation/03-preferences-libraries.png)](docs/assets/installation/03-preferences-libraries.png)

Modifica solo el valor de `"libraries"` y conserva la estructura válida del JSON.
**No pegues la configuración completa dentro de Preferencias ni restablezcas tus preferencias.**
La configuración define las bibliotecas; Preferencias selecciona los paneles visibles.
La captura es anterior a Icons, Blocks y Network; sus identificadores están incluidos arriba.
También puedes activar los paneles faltantes desde **Más formas → MATIOS KIT**.

**4. Aplicar, reiniciar y comprobar.** Pulsa **Aplicar** en Preferencias y reinicia Draw.io.
Revisa que la barra lateral incluya **Core, C4, UML2, BPMN, Security, Cloud, AI, Data,
DevOps, Integration, Observability, Icons, Blocks y Network**. Si falta alguno,
comprueba tanto la configuración conjunta como la selección guardada en `libraries`.
Cierra las bibliotecas XML MATIOS duplicadas si antes las importaste manualmente.

El propietario confirmó la carga de los once paneles originales después del cambio
en Preferencias. Estas capturas no acreditan la aceptación de Icons, Blocks o Network;
sus comprobaciones interactivas siguen pendientes.
[Detalles de instalación y solución de problemas (inglés)](docs/installation.md#existing-profiles-only-core-and-c4-appear).

### Opcional: solo Core y C4

Para el kit base, usa [MATIOS_DrawIO_Configuration.json](MATIOS_DrawIO_Configuration.json)
en el mismo diálogo de configuración, aplica, reinicia y selecciona Core/C4 en Más formas.
El [ZIP base](dist/MATIOS_Architecture_Kit_v1.0.zip) contiene ese instalador histórico;
no es el instalador de todos los módulos.
Para instalación manual portable, usa **Archivo → Abrir biblioteca desde → Dispositivo** con
[MATIOS_Core.xml](MATIOS_Core.xml) y [MATIOS_C4.xml](MATIOS_C4.xml).
[MATIOS_Complete.xml](MATIOS_Complete.xml) es un único panel plano de Core/C4, no los catorce módulos.
No importes el ZIP ni cargues las mismas bibliotecas mediante JSON y XML a la vez.

## Galería visual

Estas vistas previas se exportan con Draw.io Desktop a partir de los diagramas editables MATIOS incluidos. Los componentes más grandes, los textos legibles y las composiciones verticales compactas se adaptan al ancho del README. Cada ejemplo incluye SVG vectorial, PNG de alta resolución exportado a escala 3×, `.drawio` nativo y `.xml` equivalente.

Las vistas previas usan SVG vectorial para mantener textos y líneas nítidos al ampliar. Haz clic en una vista previa para abrir el vector; las descargas PNG siguen disponibles.

### 01 · Arquitectura web multicapa

[![01 · Arquitectura web multicapa](samples/es/base/core/multitier-web/light/architecture.svg)](samples/es/base/core/multitier-web/light/architecture.svg)

[Draw.io](samples/es/base/core/multitier-web/light/architecture.drawio) · [XML](samples/es/base/core/multitier-web/light/architecture.xml) · [SVG](samples/es/base/core/multitier-web/light/architecture.svg) · [PNG](samples/es/base/core/multitier-web/light/architecture.png)
### 02 · Microservicios y eventos

[![02 · Microservicios y eventos](samples/es/base/core/microservices-events/light/architecture.svg)](samples/es/base/core/microservices-events/light/architecture.svg)

[Draw.io](samples/es/base/core/microservices-events/light/architecture.drawio) · [XML](samples/es/base/core/microservices-events/light/architecture.xml) · [SVG](samples/es/base/core/microservices-events/light/architecture.svg) · [PNG](samples/es/base/core/microservices-events/light/architecture.png)
### C2 Container · Light

[![C2 Container · Light](samples/es/base/c4/c2-container/light/architecture.svg)](samples/es/base/c4/c2-container/light/architecture.svg)

[Draw.io](samples/es/base/c4/c2-container/light/architecture.drawio) · [XML](samples/es/base/c4/c2-container/light/architecture.xml) · [SVG](samples/es/base/c4/c2-container/light/architecture.svg) · [PNG](samples/es/base/c4/c2-container/light/architecture.png)
### Deployment Diagram · Dark

[![Deployment Diagram · Dark](samples/es/base/c4/deployment-diagram/dark/architecture.svg)](samples/es/base/c4/deployment-diagram/dark/architecture.svg)

[Draw.io](samples/es/base/c4/deployment-diagram/dark/architecture.drawio) · [XML](samples/es/base/c4/deployment-diagram/dark/architecture.xml) · [SVG](samples/es/base/c4/deployment-diagram/dark/architecture.svg) · [PNG](samples/es/base/c4/deployment-diagram/dark/architecture.png)
### Conectores flexibles

[![Conectores flexibles](samples/es/base/connectors/bendable-connectors/light/architecture.svg)](samples/es/base/connectors/bendable-connectors/light/architecture.svg)

[Draw.io](samples/es/base/connectors/bendable-connectors/light/architecture.drawio) · [XML](samples/es/base/connectors/bendable-connectors/light/architecture.xml) · [SVG](samples/es/base/connectors/bendable-connectors/light/architecture.svg) · [PNG](samples/es/base/connectors/bendable-connectors/light/architecture.png)

**[Ver los 22 ejemplos](samples/es/base/README.md)**

---

## Conectores flexibles

Ocho conectores nativos adicionales: L, Z, U, bidireccional, asíncrono, error, redondeado y curvo. Arrastra un segmento o añade puntos de paso; conecta los extremos a las figuras. Etiqueta las relaciones C4 con su propósito y, cuando corresponda, protocolo.

## Internacionalización

Inglés es el idioma base y de respaldo. Las etiquetas compatibles incluyen metadatos nativos `label_en`, `label_es`, `label_pt` y `label_pt-br`; selecciona Extras → Idioma del diagrama (`en`, `es`, `pt`, `pt-br`) en un editor compatible. No se fuerza el idioma de la interfaz. Los títulos del panel son cadenas de búsqueda trilingües fijas; para editar traducciones puede ser necesario modificar los datos de la figura. Las imágenes estáticas y catálogos históricos no cambian de idioma. El portugués está orientado a Brasil.

## Estructura del repositorio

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

## Estado y compatibilidad

Candidato a primera versión 1.0.0. La validación estructural es automática; las vistas previas se exportan con Draw.io Desktop. Sigue pendiente la prueba manual de importación de bibliotecas, cambio de idioma y edición en Draw.io Desktop y diagrams.net. Las vistas C4 son diagramas manuales, no un modelo semántico sincronizado. Sin dependencias de ejecución adicionales a Draw.io; las herramientas de previsualización son opcionales.

## Hoja de ruta

Optional **[UML2 preview](src/Matios.Architecture.Kit.UML2/README.md)**:
136 native palette entries and 96 editable examples in the **MATIOS Signature** style; separate from the original
installer, with editor acceptance pending.
**[Spanish examples](samples/es/uml2/README.md)** ·
[Offline gallery](src/Matios.Architecture.Kit.UML2/gallery.html).

Optional **[BPMN preview](src/Matios.Architecture.Kit.BPMN/README.md)**:
**222 native palette entries** and **96 editable examples** in **MATIOS Signature**:
process, collaboration, choreography and conversation, with transactions,
compensation, event subprocesses, data artifacts and bendable connectors.
**[Browse BPMN examples](samples/es/bpmn/README.md)** ·
**[Offline gallery](src/Matios.Architecture.Kit.BPMN/gallery.html)**.
Each example includes DRAWIO/XML, vector SVG and high-resolution PNG.
Independent optional palette; interactive editor acceptance remains pending.

[![MATIOS Signature BPMN](samples/es/bpmn/collaboration/dark/architecture.svg)](samples/es/bpmn/collaboration/dark/architecture.svg)

The optional **[Security preview](src/Matios.Architecture.Kit.Security/README.md)** adds
**130 native palette entries** and **96 editable examples** in **MATIOS Signature**:
threats, identity and access, Zero Trust and security operations. Includes native
trust boundaries, OAuth/PKCE and passkey flows, policy enforcement and recovery reviews.
**[Browse Security examples](samples/es/security/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Security/gallery.html)**.
DRAWIO/XML, vector SVG and high-resolution PNG are included. Interactive editor
acceptance remains a separate gate.

[![MATIOS Signature Security](samples/es/security/zero-trust/dark/architecture.svg)](samples/es/security/zero-trust/dark/architecture.svg)

## Optional Cloud preview

**[Cloud installation and guide](src/Matios.Architecture.Kit.Cloud/README.md)** ·
**[Browse Cloud examples](samples/es/cloud/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Cloud/gallery.html)**.

126 MATIOS Signature entries and 96 localized examples cover foundations,
compute, data and hybrid resilience, with native scopes and flexible connectors.

[![MATIOS Signature Cloud](samples/es/cloud/multi-zone-web/dark/architecture.svg)](samples/es/cloud/multi-zone-web/dark/architecture.svg)

## Optional AI preview

**[AI installation and guide](src/Matios.Architecture.Kit.AI/README.md)** ·
**[Browse AI examples](samples/es/ai/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.AI/gallery.html)**.

142 MATIOS Signature entries and 96 editable examples cover inference, RAG,
embeddings, agents, tools, MCP and evaluation in English, Spanish and Portuguese.
Native scopes, bendable arrows, vector SVG and 3× PNG previews are included.
Interactive editor acceptance remains a separate check.

[![MATIOS Signature AI](samples/es/ai/hybrid-rag/dark/architecture.svg)](samples/es/ai/hybrid-rag/dark/architecture.svg)

## Optional Data preview

**[Data installation and guide](src/Matios.Architecture.Kit.Data/README.md)** ·
**[Browse Data examples](samples/es/data/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Data/gallery.html)**.

154 MATIOS Signature entries and 96 editable examples cover relational and
star models, ETL/ELT, CDC, streaming, lakehouse, quality and lineage. Includes
native field rows, crow's-foot cardinalities, bendable edges, vector SVG and
3× PNG in EN/ES/PT and light/dark themes. Editor acceptance remains separate.

[![MATIOS Signature Data](samples/es/data/relational-orders/dark/architecture.svg)](samples/es/data/relational-orders/dark/architecture.svg)

## Optional DevOps preview

**[DevOps installation and guide](src/Matios.Architecture.Kit.DevOps/README.md)** ·
**[Browse DevOps examples](samples/es/devops/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.DevOps/gallery.html)**.

148 native palette entries and 96 editable examples in EN/ES/PT, light and dark.
Source review, isolated CI, artifact provenance, OIDC, infrastructure plans,
GitOps, progressive delivery and recovery share MATIOS Signature geometry.
The diagram palette stays fixed when the editor appearance changes.

[![MATIOS Signature DevOps](samples/es/devops/blue-green-release/dark/architecture.svg)](samples/es/devops/blue-green-release/dark/architecture.svg)

## Optional Integration preview

**[Integration installation and guide](src/Matios.Architecture.Kit.Integration/README.md)** ·
**[Browse Integration examples](samples/es/integration/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Integration/gallery.html)**.

178 native palette entries and 96 editable examples in EN/ES/PT, light and dark.
API/webhook ingress, adapters, routing, aggregation, pub-sub, transactional outbox,
idempotent inbox, retries, sagas and claim checks share MATIOS Signature geometry.
Native scopes and bendable arrows preserve explicit message and failure contracts.

[![MATIOS Signature Integration](samples/es/integration/transactional-outbox/dark/architecture.svg)](samples/es/integration/transactional-outbox/dark/architecture.svg)

## Optional Observability preview

**[Observability installation and guide](src/Matios.Architecture.Kit.Observability/README.md)** ·
**[Browse Observability examples](samples/es/observability/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Observability/gallery.html)**.

162 native palette entries and 96 editable examples in EN/ES/PT, light and dark.
Traces, metrics, logs, collection pipelines, SLI/SLO, burn-rate alerts and incident
response share MATIOS Signature geometry, native scopes and bendable arrows.

[![MATIOS Signature Observability](samples/es/observability/burn-rate-alerts/dark/architecture.svg)](samples/es/observability/burn-rate-alerts/dark/architecture.svg)

All currently planned modules have a local preview; interactive acceptance and
release gates remain open.
See the delivery tasks in [ROADMAP.md](ROADMAP.md).

## MATIOS Icons — colección de iconos independientes

**533 iconos distintos · 14 categorías · 2.132 entradas de presentación.**
287 marcas tecnológicas, 141 conceptos técnicos y 105 formatos de archivo.
Iconos sueltos y con marco Signature, en claro y oscuro, con etiquetas y ejemplos
EN/ES/PT. Los símbolos son SVG integrados; marcos, etiquetas y conectores son editables.

[Galería con búsqueda](src/Matios.Architecture.Kit.Icons/gallery.html) ·
[Instalación](src/Matios.Architecture.Kit.Icons/README.md) ·
[Paquete independiente](dist/MATIOS_Icons_preview.zip) ·
[Fuentes y licencias](src/Matios.Architecture.Kit.Icons/THIRD_PARTY_NOTICES.md)

**Logotipos y marcas de terceros:** Todos los derechos sobre los logotipos, nombres comerciales y marcas incluidos pertenecen a sus respectivos titulares. MATIOS no reclama su propiedad. Se incluyen únicamente para identificar las tecnologías representadas, sin implicar afiliación, patrocinio ni aprobación de sus titulares. La licencia de MATIOS no concede derechos sobre estas marcas.

[![Formatos de archivo MATIOS Icons](samples/es/icons/file-formats/dark/architecture.svg)](samples/es/icons/file-formats/dark/architecture.svg)


## MATIOS Blocks — composiciones reutilizables

**16 bloques nativos · 32 entradas claras/oscuras · 48 ejemplos EN/ES/PT.**
Fichas de tecnología, servicios, datos y eventos; límites de agentes, dependencias,
espacios de composición, decisiones, riesgos, supuestos, listas de revisión,
mediciones, encabezados y franjas de tecnologías. Edita cada campo y agrupa
componentes existentes dentro de las zonas nativas.

[Galería e inventario](src/Matios.Architecture.Kit.Blocks/gallery.html) ·
[Instalación y edición](src/Matios.Architecture.Kit.Blocks/README.md) ·
[Paquete independiente](dist/MATIOS_Blocks_preview.zip) ·
[Fuentes y avisos de marcas](src/Matios.Architecture.Kit.Blocks/THIRD_PARTY_NOTICES.md)

[![Composición de plataforma MATIOS Blocks](samples/es/blocks/platform-composition/dark/architecture.svg)](samples/es/blocks/platform-composition/dark/architecture.svg)

## MATIOS Network — equipos de red

30 formas de equipos y seis tipos de enlace, en claro/oscuro: **72 entradas**.
Switches de 24/48 puertos numerados, paneles de parcheo, AP, enrutadores,
cortafuegos y racks de 12U/24U/42U, con conexiones a puertos nativos y equipos
hijos editables. **60 ejemplos** en español, inglés y portugués; SVG vectorial y PNG 3×.

[Galería](src/Matios.Architecture.Kit.Network/gallery.html) ·
[Uso e instalación](src/Matios.Architecture.Kit.Network/README.md) ·
[Paquete independiente](dist/MATIOS_Network_preview.zip)

[![MATIOS Network](samples/es/network/copper-fronts/dark/architecture.svg)](samples/es/network/copper-fronts/dark/architecture.svg)

## Documentación

- [Design standard](docs/design.md) · [Installation](docs/installation.md)
- [Internationalization](docs/internationalization.md) · [Release checklist](RELEASING.md)
- [Architecture decisions](docs/adr/0001-native-modular-libraries.md) · [Validation](docs/validation.md)
- [Core / C4](docs/modules/collections.md) · [Changelog](CHANGELOG.md)

## Contribuciones

Son bienvenidos issues y pull requests. Consulta [CONTRIBUTING.md](CONTRIBUTING.md) y el [estándar de diseño](docs/design.md).

## Licencia

[Licencia: MIT](LICENSE). Licencia MIT propuesta — © Matios SpA. El responsable debe confirmar derechos y licencia antes de publicar.

## Apoyo

Si el proyecto te ahorra tiempo, puedes apoyar su desarrollo mediante los mismos canales de Matios SpA que Forge.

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

<p align="center"><strong>Matios.Architecture.Kit</strong><br>Una identidad visual. Infinitas arquitecturas.</p>
