# Roadmap · Matios.Architecture.Kit

## Initial release candidate — 1.0.0
Core (111) and C4 (74), EN/ES/PT labels, flexible edges and editable sample diagrams. Manual editor compatibility tests are a release gate.

## Planned extensions / Extensiones previstas / Extensões planejadas

| Module | Scope | Estado / Status |
|---|---|---|
| UML2 | All 14 diagram families; 16 scenarios including composite states and interaction fragments | Local coverage complete; editor acceptance pending |
| BPMN | Four views; events, tasks, gateways, transactions, compensation, choreography and conversation | Local coverage complete; editor acceptance pending |
| Security | Threats, identity, Zero Trust and operations; 16 scenarios | Local coverage complete; editor acceptance pending |
| Cloud | Foundations, compute, data and hybrid resilience; 16 scenarios | Local coverage complete; editor acceptance pending |
| AI | Inference, retrieval, agents/tools and assurance; 16 scenarios | Local coverage complete; editor acceptance pending |
| Data | Modeling, movement, platforms and governance; 16 scenarios | Local coverage complete; editor acceptance pending |
| DevOps | Source, build, delivery and operations; 16 scenarios | Local coverage complete; editor acceptance pending |
| Integration | Connectivity, routing, messaging and reliability; 16 scenarios | Local coverage complete; editor acceptance pending |
| Observability | Instrumentation, pipelines, objectives and response; 16 scenarios | Local coverage complete; editor acceptance pending |

No committed release dates. Extensions are opt-in, vendor-neutral and follow the MATIOS visual standard. Preserve old diagrams and stable identifiers; document compatibility changes. Each extension needs translated labels, native geometry, sample diagrams and structural checks. These modules are not included in the original 1.0.0 installer.

## Delivery plan

The [UML2 preview](src/Matios.Architecture.Kit.UML2/README.md) is the first implementation.
The [BPMN preview](src/Matios.Architecture.Kit.BPMN/README.md) completes the next local delivery.
The [Security preview](src/Matios.Architecture.Kit.Security/README.md) adds the security review vocabulary.
The [Cloud preview](src/Matios.Architecture.Kit.Cloud/README.md) adds deployment and hybrid infrastructure views.
The [AI preview](src/Matios.Architecture.Kit.AI/README.md) adds inference, retrieval, tool authority and evaluation views.
The [Data preview](src/Matios.Architecture.Kit.Data/README.md) adds native data models, movement and governance contracts.
All planned modules now have local previews. The sequence below records their
deliverables and separate acceptance gates without committing release dates.

| Task | Deliverable | Acceptance gate |
|---|---|---|
| BASE-ACCEPTANCE | Core/C4 editor matrix | Desktop/web import, two panels, eight connectors, language switching, save/reopen and offline checks |
| BASE-RELEASE | Distribution and rights review | Root/installer consistency, reproducible packaging, licensing review and explicit release approval |
| UML2 | Native library, 14 diagram families, EN/ES/PT and both themes | Deterministic generation, semantic marker checks, official exports, visual review and documentation |
| UML2-ACCEPTANCE | Interactive acceptance | Import the optional palette, edit and reconnect native shapes, switch library languages, save/reopen on Desktop and web |
| UML2-EXPAND | Delivered locally: 136 entries and 96 examples | Objects, composite structure, communication, timing, interaction overview, profiles, composite states and interaction fragments; see coverage guide |
| BPMN | Delivered locally: 222 palette entries, 96 examples, four views and 16 scenarios | SPEC, BUILD and EXAMPLES complete; native scope checks, official exports, visual review and reproducible packaging |
| BPMN-ACCEPTANCE | Interactive acceptance | Import palette, move nested/boundary shapes, bend/reconnect edges, switch language, save/reopen on Desktop and web |
| SECURITY | Delivered locally: 130 palette entries, 96 examples, four views | Native semantic checks, official exports, visual review and deterministic packaging |
| SECURITY-ACCEPTANCE | Interactive acceptance | Import palette, move boundaries, bend/reconnect edges, switch language, save/reopen on Desktop and web |
| CLOUD | Delivered locally: 126 palette entries and 96 examples | Native scopes, graph contracts, official exports and deterministic packaging |
| CLOUD-ACCEPTANCE | Interactive acceptance | Import palette, move nested scopes, bend/reconnect arrows, switch language and save/reopen on Desktop/web |
| AI | Delivered locally: 142 palette entries and 96 examples | Inference, RAG, tool authority, MCP and evaluation contracts; official exports and deterministic packaging |
| AI-ACCEPTANCE | Interactive acceptance | Import palette, move native scopes, bend/reconnect arrows, switch language and save/reopen on Desktop/web |
| DATA | Delivered locally: 154 palette entries and 96 examples | Native field rows, cardinalities, pipeline and governance checks; official exports and deterministic packaging |
| DATA-ACCEPTANCE | Interactive acceptance | Import palette, edit field rows, move scopes, bend/reconnect cardinalities, switch language and save/reopen on Desktop/web |
| DEVOPS | Delivered locally: 148 palette entries and 96 examples | Trust boundaries, artifact identity, progressive delivery and fixed themes |
| DEVOPS-ACCEPTANCE | Interactive acceptance | Import palette, edit native objects, bend/reconnect arrows, switch languages and save/reopen in Desktop/web |
| INTEGRATION | Delivered locally: 178 entries and 96 examples | Native integration contracts, local atomicity, bounded replay and compensation |
| INTEGRATION-ACCEPTANCE | Interactive acceptance | Import palette, edit native scopes, bend/reconnect edges, switch language and save/reopen on Desktop/web |
| OBSERVABILITY | Delivered locally: 162 entries and 96 examples | Signal populations, bounded pipelines, objectives and authorized response |
| OBSERVABILITY-ACCEPTANCE | Interactive acceptance | Import palette, edit scopes, bend/reconnect arrows, switch languages and save/reopen on Desktop/web |

All currently planned modules have local previews. Interactive acceptance, cross-module review and base release gates remain open.

The [2026-11-30 editor review](docs/editor-review-2026-11-30.md) records completed
web traversal and representative cross-editor checks. Full manual acceptance
remains open; repository packaging now uses committed content and checksums.

Each module follows three sequential tasks: **SPEC → BUILD → EXAMPLES**.
SPEC inventories notation and reuse; BUILD produces an independent native library;
EXAMPLES delivers diagrams, documentation, exports and acceptance evidence.

| Task prefix | SPEC: scope and semantics | BUILD: components | EXAMPLES: fictional scenarios |
|---|---|---|---|
| BPMN (delivered locally) | [Coverage guide](docs/modules/bpmn-coverage.md): four views and context-specific notation | 103 shape kinds, eight connector kinds, two themes | 16 scenarios, three languages; [validation and pending editor acceptance](docs/modules/bpmn-validation.md) |
| SECURITY (delivered locally) | [Coverage guide](docs/modules/security-coverage.md): four review views and primary sources | 55 shape kinds, ten connectors, two themes | 16 scenarios, three languages; [validation and editor acceptance](docs/modules/security-validation.md) |
| CLOUD (delivered locally) | [Coverage guide](docs/modules/cloud-coverage.md): four architecture views | 53 shape kinds, ten connector kinds, two themes | 16 scenarios, three languages; [validation and editor acceptance](docs/modules/cloud-validation.md) |
| AI (delivered locally) | [Coverage guide](docs/modules/ai-coverage.md): four architecture views | 59 shape kinds, 12 connector kinds, two themes | 16 scenarios, three languages; [validation and editor acceptance](docs/modules/ai-validation.md) |
| DATA (delivered locally) | [Coverage guide](docs/modules/data-coverage.md): four architecture views | 63 shape kinds, 14 connector kinds, two themes | 16 scenarios, three languages; [validation and editor acceptance](docs/modules/data-validation.md) |
| DEVOPS (delivered locally) | [Coverage guide](docs/modules/devops-coverage.md): four lifecycle views | 61 shape kinds, 13 connector kinds, two themes | 16 scenarios, three languages; [validation and editor acceptance](docs/modules/devops-validation.md) |
| INTEGRATION (delivered locally) | [Coverage guide](docs/modules/integration-coverage.md): four integration views | 74 shape kinds, 15 relationship kinds, two themes | 16 scenarios, three languages; [validation and editor acceptance](docs/modules/integration-validation.md) |
| OBSERVABILITY (delivered locally) | [Coverage guide](docs/modules/observability-coverage.md): four views | 68 shape kinds, 13 relationship kinds, two themes | 16 scenarios, three languages; [validation and editor acceptance](docs/modules/observability-validation.md) |

For each prefix:

1. `SPEC`: cite primary sources, map reusable Core/C4/UML2 concepts, define stable
   IDs and exclusions, and review a small light/dark prototype.
2. `BUILD`: implement a deterministic canonical source, native XML and optional
   JSON configuration; translate labels to EN/ES/PT and preserve existing files.
3. `EXAMPLES`: create editable diagrams for the specified scenarios, export
   vector SVG and high-density PNG through Draw.io, review all languages/themes,
   document installation and limitations, build a reproducible standalone ZIP,
   and record Desktop/web acceptance results.

No module is release-ready solely because its structural tests pass. Publishing
and integration into a future full-kit installer require a separate release gate.

## Icons collection

- [x] Curate and deliver 533 independent icons, 14 categories, themes, localized examples, gallery and source notices.
- [ ] Complete Icons installation/editing acceptance on Desktop and web.
- [ ] Review whether to expand the separate eleven-library JGraph proposal to include Icons; no submission authorized.

## Reusable composition blocks

- [x] Deliver 16 Blocks with editable fields, native workspaces, themes, 48 localized examples and documentation.
- [ ] Complete Blocks installation, group editing, child containment and save/reopen acceptance on Desktop and web.
- [ ] Review publication scope separately; the existing JGraph proposal still describes the original eleven libraries.

## Network equipment extension

- [x] Deliver 30 native equipment shapes, six links, 72 themed entries and 60 localized examples.
- [x] Include numbered connection targets, 12U/24U/42U rack containment, docs and official images.
- [ ] Complete Network installation, port reconnection, rack drag/drop and save/reopen acceptance in Desktop and web.

See [Network coverage](docs/modules/network-coverage.md) and [acceptance checks](docs/modules/network-validation.md).
