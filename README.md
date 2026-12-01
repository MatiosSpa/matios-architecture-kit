<p align="center"><img src="./assets/icon.svg" alt="Matios.Architecture.Kit" width="150"/></p>
<h1 align="center">Matios.Architecture.Kit</h1>
<p align="center">A professional, editable architecture design kit for diagrams.net.<br>Native vector components · C4 Model · Smart connectors · Multilingual</p>
<p align="center">
<img src="https://img.shields.io/badge/version-1.0.0-blue" alt="1.0.0"/>
<img src="https://img.shields.io/badge/modules-14-7951C6" alt="14 modules"/>
<img src="https://img.shields.io/badge/library_entries-3819-008C77" alt="3819 library entries including variants"/>
<img src="https://img.shields.io/badge/languages-EN%20%7C%20ES%20%7C%20PT-008C77" alt="EN ES PT"/>
<img src="https://img.shields.io/badge/diagrams.net-native-F08705" alt="Native Draw.io"/><br>
<a href="README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a>
</p>

---

## Why Matios Architecture Kit

One visual language for software architecture. Use native shapes and connectors instead of static icons when you need to edit, connect and document a system.

## Features

See the [cross-module editor review](docs/editor-review-2026-11-30.md) for tested
operations, editor versions and the remaining acceptance checks.

| Feature | Description |
|---|---|
| Native editing | Groups, shapes and connectors; editable labels and geometry |
| Portable | Offline XML libraries and self-contained JSON configuration |
| Modular | 14 independent palettes; optional modules can be installed separately |
| Multilingual | English, Spanish and Portuguese labels |
| Reusable | Editable samples and standalone SVG/PNG assets |

## Collections

14 modules · 3,819 library entries. Counts include the available theme and presentation variants; they are not counts of unique concepts. Core and C4 form the 185-entry base kit.

| Module | Entries | Contents |
|---|---:|---|
| [MATIOS Core](MATIOS_Core.xml) | 111 | Infrastructure, services, users, data, boundaries and connectors. |
| [MATIOS C4](MATIOS_C4.xml) | 74 | Context, containers, components, code, dynamic and deployment views. |
| [MATIOS UML2](src/Matios.Architecture.Kit.UML2/MATIOS_UML2.xml) | 136 | Structural and behavioral UML diagrams. |
| [MATIOS BPMN](src/Matios.Architecture.Kit.BPMN/MATIOS_BPMN.xml) | 222 | Processes, collaboration, choreography and conversation. |
| [MATIOS Security](src/Matios.Architecture.Kit.Security/MATIOS_Security.xml) | 130 | Threats, identity, Zero Trust and security operations. |
| [MATIOS Cloud](src/Matios.Architecture.Kit.Cloud/MATIOS_Cloud.xml) | 126 | Cloud foundations, compute, data and hybrid resilience. |
| [MATIOS AI](src/Matios.Architecture.Kit.AI/MATIOS_AI.xml) | 142 | Inference, retrieval, agents, tools and assurance. |
| [MATIOS Data](src/Matios.Architecture.Kit.Data/MATIOS_Data.xml) | 154 | Data modeling, movement, platforms and governance. |
| [MATIOS DevOps](src/Matios.Architecture.Kit.DevOps/MATIOS_DevOps.xml) | 148 | Source control, builds, delivery and operations. |
| [MATIOS Integration](src/Matios.Architecture.Kit.Integration/MATIOS_Integration.xml) | 178 | Connectivity, routing, messaging and reliability. |
| [MATIOS Observability](src/Matios.Architecture.Kit.Observability/MATIOS_Observability.xml) | 162 | Instrumentation, pipelines, objectives and incident response. |
| [MATIOS Icons](src/Matios.Architecture.Kit.Icons/MATIOS_Icons.xml) | 2132 | 533 distinct technology marks, concepts and file formats in four variants. |
| [MATIOS Blocks](src/Matios.Architecture.Kit.Blocks/MATIOS_Blocks.xml) | 32 | Reusable profiles, composition workspaces and review structures. |
| [MATIOS Network](src/Matios.Architecture.Kit.Network/MATIOS_Network.xml) | 72 | Topology symbols, numbered ports, physical equipment, racks and editable links. |
| **Total · 14 modules** | **3819** | |

[Install all modules](MATIOS_All_Modules_Configuration.json) · [Installation guide](docs/installation.md#load-all-fourteen-matios-palettes)

---

## Quick Start

### Install all 14 modules

Use [MATIOS_All_Modules_Configuration.json](MATIOS_All_Modules_Configuration.json)
for all fourteen MATIOS panels and 3,819 entries.

The screenshots show the Spanish interface and the original eleven-panel setup.
They illustrate the navigation; use the current list below, which also includes
**Icons, Blocks and Network**. Click an image to view it at its original size.

**1. Open the configuration.** Back up your current configuration and preferences.
In Draw.io, choose **Extras → Configuration** (Spanish: **Extras → Configuración**).

[![Step 1: Extras menu with Configuration selected](docs/assets/installation/01-extras-configuration.png)](docs/assets/installation/01-extras-configuration.png)

**2. Load the complete JSON.** Open the all-modules file linked above as raw text
or download it, then copy its entire contents into the **JSON** tab.
Replace the previous MATIOS-only configuration; if you have unrelated custom
settings, merge them with the new configuration first. Click **Apply** and restart
Draw.io. The configuration now contains all fourteen modules; an existing profile
may still show only its previously selected panels.

[![Step 2: JSON configuration and the Preferences and Apply buttons](docs/assets/installation/02-configuration-json.png)](docs/assets/installation/02-configuration-json.png)

**3. Enable missing panels in Preferences.** If only Core/C4 or an older selection
appears, reopen **Extras → Configuration → Preferences** (Spanish: **Preferencias**).
Find the `"libraries"` string. Add any missing IDs from this current list, separated
by semicolons, preserving existing IDs and avoiding duplicates:

```text
matios-core;matios-c4;matios-uml2;matios-bpmn;matios-security;matios-cloud;matios-ai;matios-data;matios-devops;matios-integration;matios-observability;matios-icons;matios-blocks;matios-network
```

[![Step 3: libraries selected in Preferences, showing the original eleven MATIOS modules](docs/assets/installation/03-preferences-libraries.png)](docs/assets/installation/03-preferences-libraries.png)

Change only the `"libraries"` value and keep the surrounding JSON valid.
**Do not paste the complete configuration into Preferences or reset your preferences.**
The configuration defines the libraries; Preferences selects which panels are visible.
The screenshot predates Icons, Blocks and Network; their IDs are included above.
Alternatively, enable the missing panels in **More Shapes → MATIOS KIT**.

**4. Apply, restart and check.** Click **Apply** in Preferences and restart Draw.io.
Check the sidebar for **Core, C4, UML2, BPMN, Security, Cloud, AI, Data, DevOps,
Integration, Observability, Icons, Blocks and Network**. If any are missing, verify
both the all-modules configuration and the saved `libraries` selection.
Close duplicate MATIOS XML libraries if you previously imported them manually.

The owner confirmed the original eleven panels loading together after the
Preferences change. These screenshots do not establish acceptance of Icons,
Blocks or Network; their interactive checks remain pending.
[Installation details and troubleshooting](docs/installation.md#existing-profiles-only-core-and-c4-appear).

### Optional: Core and C4 only

For the smaller base kit, use [MATIOS_DrawIO_Configuration.json](MATIOS_DrawIO_Configuration.json)
in the same configuration dialog, apply, restart and select Core/C4 in More Shapes.
The [base ZIP](dist/MATIOS_Architecture_Kit_v1.0.zip) contains that historical installer;
it is not the all-modules installer.
For portable manual installation, use **File → Open Library from → Device** with
[MATIOS_Core.xml](MATIOS_Core.xml) and [MATIOS_C4.xml](MATIOS_C4.xml).
[MATIOS_Complete.xml](MATIOS_Complete.xml) is one flat Core/C4 palette, not all fourteen modules.
Do not import the ZIP or load the same libraries through both JSON and XML.

## Visual gallery

The previews below are exported with Draw.io Desktop from the included editable MATIOS diagrams. Larger components, readable labels and compact portrait layouts fit the README column. Each sample includes a vector SVG, a high-resolution PNG exported at 3× scale, native `.drawio` and equivalent `.xml`.

Previews use scalable SVG for sharp text and lines at any zoom level. Click a preview to open the vector image; PNG downloads remain available.

### 01 · Multitier web architecture

[![01 · Multitier web architecture](samples/en/base/core/multitier-web/light/architecture.svg)](samples/en/base/core/multitier-web/light/architecture.svg)

[Draw.io](samples/en/base/core/multitier-web/light/architecture.drawio) · [XML](samples/en/base/core/multitier-web/light/architecture.xml) · [SVG](samples/en/base/core/multitier-web/light/architecture.svg) · [PNG](samples/en/base/core/multitier-web/light/architecture.png)
### 02 · Microservices and events

[![02 · Microservices and events](samples/en/base/core/microservices-events/light/architecture.svg)](samples/en/base/core/microservices-events/light/architecture.svg)

[Draw.io](samples/en/base/core/microservices-events/light/architecture.drawio) · [XML](samples/en/base/core/microservices-events/light/architecture.xml) · [SVG](samples/en/base/core/microservices-events/light/architecture.svg) · [PNG](samples/en/base/core/microservices-events/light/architecture.png)
### C2 Container · Light

[![C2 Container · Light](samples/en/base/c4/c2-container/light/architecture.svg)](samples/en/base/c4/c2-container/light/architecture.svg)

[Draw.io](samples/en/base/c4/c2-container/light/architecture.drawio) · [XML](samples/en/base/c4/c2-container/light/architecture.xml) · [SVG](samples/en/base/c4/c2-container/light/architecture.svg) · [PNG](samples/en/base/c4/c2-container/light/architecture.png)
### Deployment Diagram · Dark

[![Deployment Diagram · Dark](samples/en/base/c4/deployment-diagram/dark/architecture.svg)](samples/en/base/c4/deployment-diagram/dark/architecture.svg)

[Draw.io](samples/en/base/c4/deployment-diagram/dark/architecture.drawio) · [XML](samples/en/base/c4/deployment-diagram/dark/architecture.xml) · [SVG](samples/en/base/c4/deployment-diagram/dark/architecture.svg) · [PNG](samples/en/base/c4/deployment-diagram/dark/architecture.png)
### Bendable connectors

[![Bendable connectors](samples/en/base/connectors/bendable-connectors/light/architecture.svg)](samples/en/base/connectors/bendable-connectors/light/architecture.svg)

[Draw.io](samples/en/base/connectors/bendable-connectors/light/architecture.drawio) · [XML](samples/en/base/connectors/bendable-connectors/light/architecture.xml) · [SVG](samples/en/base/connectors/bendable-connectors/light/architecture.svg) · [PNG](samples/en/base/connectors/bendable-connectors/light/architecture.png)

**[Browse all 22 examples](samples/en/base/README.md)**

---

## Smart connectors

Eight additional native connectors: L, Z, U, bidirectional, asynchronous, error, rounded and curved. Drag a segment or use Add Waypoint; attach the ends to native shapes. C4 relationships should describe their purpose and, when relevant, protocol.

## Internationalization

English is the base and fallback. Supported diagram labels have native `label_en`, `label_es`, `label_pt` and `label_pt-br` metadata; choose Extras → Diagram Language (`en`, `es`, `pt`, `pt-br`) in a compatible editor. The UI language is not forced. Palette titles are fixed trilingual search strings; editing custom translated labels may require editing shape data. Static images and legacy catalogs do not switch languages. The Portuguese translation is Brazilian-oriented.

## Repository structure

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

## Status and compatibility

Initial release candidate 1.0.0. Structural validation is automated; sample previews are exported with Draw.io Desktop. Live library import, label switching and editing in Draw.io Desktop and diagrams.net still require a manual smoke test. C4 views are manual diagrams, not a synchronized semantic model. No runtime dependencies beyond Draw.io; development preview tools are optional.

## Roadmap

The optional **[UML2 preview](src/Matios.Architecture.Kit.UML2/README.md)** adds
136 native palette entries and 96 editable examples in the **MATIOS Signature** style across all 14 diagram families,
three languages and two themes. **[Browse UML2 examples](samples/en/uml2/README.md)**
or open the **[offline gallery](src/Matios.Architecture.Kit.UML2/gallery.html)** locally.
It is separate from the original 1.0.0 installer and still requires editor acceptance.

The optional **[BPMN preview](src/Matios.Architecture.Kit.BPMN/README.md)** adds
**222 native palette entries** and **96 editable examples** in the same
**MATIOS Signature** style: process, collaboration, choreography and conversation,
with events, typed tasks, gateways, lanes, transactions and compensation.
**[Browse BPMN examples](samples/en/bpmn/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.BPMN/gallery.html)**.
Each example includes DRAWIO/XML, vector SVG and high-resolution PNG.
The palette is optional; interactive editor acceptance remains pending.

[![MATIOS Signature BPMN](samples/en/bpmn/collaboration/dark/architecture.svg)](samples/en/bpmn/collaboration/dark/architecture.svg)

The optional **[Security preview](src/Matios.Architecture.Kit.Security/README.md)** adds
**130 native palette entries** and **96 editable examples** in **MATIOS Signature**:
threats, identity and access, Zero Trust and security operations. Includes native
trust boundaries, OAuth/PKCE and passkey flows, policy enforcement and recovery reviews.
**[Browse Security examples](samples/en/security/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Security/gallery.html)**.
DRAWIO/XML, vector SVG and high-resolution PNG are included. Interactive editor
acceptance remains a separate gate.

[![MATIOS Signature Security](samples/en/security/zero-trust/dark/architecture.svg)](samples/en/security/zero-trust/dark/architecture.svg)

## Optional Cloud preview

**[Cloud installation and guide](src/Matios.Architecture.Kit.Cloud/README.md)** ·
**[Browse Cloud examples](samples/en/cloud/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Cloud/gallery.html)**.

126 MATIOS Signature entries and 96 localized examples cover foundations,
compute, data and hybrid resilience, with native scopes and flexible connectors.

[![MATIOS Signature Cloud](samples/en/cloud/multi-zone-web/dark/architecture.svg)](samples/en/cloud/multi-zone-web/dark/architecture.svg)

## Optional AI preview

**[AI installation and guide](src/Matios.Architecture.Kit.AI/README.md)** ·
**[Browse AI examples](samples/en/ai/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.AI/gallery.html)**.

142 MATIOS Signature entries and 96 editable examples cover inference, RAG,
embeddings, agents, tools, MCP and evaluation in English, Spanish and Portuguese.
Native scopes, bendable arrows, vector SVG and 3× PNG previews are included.
Interactive editor acceptance remains a separate check.

[![MATIOS Signature AI](samples/en/ai/hybrid-rag/dark/architecture.svg)](samples/en/ai/hybrid-rag/dark/architecture.svg)

## Optional Data preview

**[Data installation and guide](src/Matios.Architecture.Kit.Data/README.md)** ·
**[Browse Data examples](samples/en/data/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Data/gallery.html)**.

154 MATIOS Signature entries and 96 editable examples cover relational and
star models, ETL/ELT, CDC, streaming, lakehouse, quality and lineage. Includes
native field rows, crow's-foot cardinalities, bendable edges, vector SVG and
3× PNG in EN/ES/PT and light/dark themes. Editor acceptance remains separate.

[![MATIOS Signature Data](samples/en/data/relational-orders/dark/architecture.svg)](samples/en/data/relational-orders/dark/architecture.svg)

## Optional DevOps preview

**[DevOps installation and guide](src/Matios.Architecture.Kit.DevOps/README.md)** ·
**[Browse DevOps examples](samples/en/devops/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.DevOps/gallery.html)**.

148 native palette entries and 96 editable examples in EN/ES/PT, light and dark.
Source review, isolated CI, artifact provenance, OIDC, infrastructure plans,
GitOps, progressive delivery and recovery share MATIOS Signature geometry.
The diagram palette stays fixed when the editor appearance changes.

[![MATIOS Signature DevOps](samples/en/devops/blue-green-release/dark/architecture.svg)](samples/en/devops/blue-green-release/dark/architecture.svg)

## Optional Integration preview

**[Integration installation and guide](src/Matios.Architecture.Kit.Integration/README.md)** ·
**[Browse Integration examples](samples/en/integration/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Integration/gallery.html)**.

178 native palette entries and 96 editable examples in EN/ES/PT, light and dark.
API/webhook ingress, adapters, routing, aggregation, pub-sub, transactional outbox,
idempotent inbox, retries, sagas and claim checks share MATIOS Signature geometry.
Native scopes and bendable arrows preserve explicit message and failure contracts.

[![MATIOS Signature Integration](samples/en/integration/transactional-outbox/dark/architecture.svg)](samples/en/integration/transactional-outbox/dark/architecture.svg)

## Optional Observability preview

**[Observability installation and guide](src/Matios.Architecture.Kit.Observability/README.md)** ·
**[Browse Observability examples](samples/en/observability/README.md)** ·
**[Open the offline gallery](src/Matios.Architecture.Kit.Observability/gallery.html)**.

162 native palette entries and 96 editable examples in EN/ES/PT, light and dark.
Traces, metrics, logs, collection pipelines, SLI/SLO, burn-rate alerts and incident
response share MATIOS Signature geometry, native scopes and bendable arrows.

[![MATIOS Signature Observability](samples/en/observability/burn-rate-alerts/dark/architecture.svg)](samples/en/observability/burn-rate-alerts/dark/architecture.svg)

All currently planned modules have a local preview; interactive acceptance and
release gates remain open. See the delivery tasks in [ROADMAP.md](ROADMAP.md).

## MATIOS Icons — independent icon collection

**533 distinct icons · 14 categories · 2,132 presentation entries.**
287 technology marks, 141 technical concepts and 105 file formats, with standalone
and Signature frame variants in light/dark themes. Labels and examples support
EN/ES/PT. SVG artwork is embedded; frames, labels and connectors are editable.

[Search the gallery](src/Matios.Architecture.Kit.Icons/gallery.html) ·
[Install Icons](src/Matios.Architecture.Kit.Icons/README.md) ·
[Download the standalone package](dist/MATIOS_Icons_preview.zip) ·
[Sources and licenses](src/Matios.Architecture.Kit.Icons/THIRD_PARTY_NOTICES.md)

**Third-party logos and trademarks:** All rights to the included logos, trade names and trademarks belong to their respective owners. MATIOS does not claim ownership of them. They are included solely to identify the represented technologies, without implying affiliation, sponsorship or endorsement by their owners. The MATIOS license does not grant rights to these trademarks.

[![MATIOS Icons file formats](samples/en/icons/file-formats/dark/architecture.svg)](samples/en/icons/file-formats/dark/architecture.svg)

## MATIOS Blocks — reusable compositions

**16 native blocks · 32 light/dark entries · 48 examples in EN/ES/PT.**
Structured technology/service/data/event profiles, agent boundaries, dependency
cards, native workspaces, decisions, risks, assumptions, checklists, measurements,
diagram headers and technology strips. Edit each field or compose existing
components inside workspace lanes.

[Gallery and inventory](src/Matios.Architecture.Kit.Blocks/gallery.html) ·
[Installation and editing](src/Matios.Architecture.Kit.Blocks/README.md) ·
[Standalone package](dist/MATIOS_Blocks_preview.zip) ·
[Source and trademark notices](src/Matios.Architecture.Kit.Blocks/THIRD_PARTY_NOTICES.md)

[![MATIOS Blocks platform composition](samples/en/blocks/platform-composition/dark/architecture.svg)](samples/en/blocks/platform-composition/dark/architecture.svg)

## MATIOS Network — network equipment

30 equipment shapes and six link types, in light/dark: **72 entries**.
Switches with 24/48 numbered ports, patch panels, APs, routers, firewalls and
12U/24U/42U racks, with native port connections and editable child equipment.
**60 examples** across English, Spanish and Portuguese; vector SVG and 3× PNG.

[Gallery](src/Matios.Architecture.Kit.Network/gallery.html) ·
[Usage and installation](src/Matios.Architecture.Kit.Network/README.md) ·
[Standalone package](dist/MATIOS_Network_preview.zip)

[![MATIOS Network](samples/en/network/copper-fronts/dark/architecture.svg)](samples/en/network/copper-fronts/dark/architecture.svg)

## Documentation

- [Design standard](docs/design.md) · [Installation](docs/installation.md)
- [Internationalization](docs/internationalization.md) · [Release checklist](RELEASING.md)
- [Architecture decisions](docs/adr/0001-native-modular-libraries.md) · [Validation](docs/validation.md)
- [Core / C4](docs/modules/collections.md) · [Changelog](CHANGELOG.md)

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and the [design standard](docs/design.md).

## License

[License: MIT](LICENSE). Proposed MIT license — © Matios SpA. Maintainer to confirm rights and license before publication.

## Support

If this project saves you time, you can support ongoing development using the same Matios SpA channels as Forge.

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

<p align="center"><strong>Matios.Architecture.Kit</strong><br>One visual language. Endless architectures.</p>
