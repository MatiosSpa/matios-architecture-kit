# MATIOS proposal for drawio-libs

**Community submission packet.** The owner authorized public sharing on 2026-11-30. The fourteen XML libraries are publicly accessible. Maintainer acceptance is separate from submission.

Open [the visual review](index.html) for a readable overview, actual sample exports and the proposed PR text. All proposal copy is in English for the upstream maintainers.

## Proposed contribution

Add one entry to the upstream **Vector Libraries** section. Host the fourteen libraries in the MATIOS repository, following the upstream README's existing external-library link pattern. Keep images in the PR description and MATIOS documentation so the catalog change stays small. Maintainers decide whether to accept this format.

- [PR title](pr-title.txt)
- [PR body](pull-request.md)
- [Exact catalog entry](catalog-entry.md)
- [Proposed README patch](upstream-readme.patch)
- [Review and submission notes](submission-notes.md)
- [Library and image provenance](manifest.json)

## Library links

These web links use public raw XML URLs and `clibs`, not the all-modules JSON. They request custom libraries in the sidebar; they do not install the MATIOS category through Extras or replace Preferences. Native labels carry translations; diagram-language configuration is separate.

| Module | Entries | Review offline | Public launch |
| --- | ---: | --- | --- |
| Core | 111 | [Local XML](../../../MATIOS_Core.xml) | [Proposed web link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2FMATIOS_Core.xml) |
| C4 | 74 | [Local XML](../../../MATIOS_C4.xml) | [Proposed web link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2FMATIOS_C4.xml) |
| UML2 | 136 | [Local XML](../../../src/Matios.Architecture.Kit.UML2/MATIOS_UML2.xml) | [Proposed web link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.UML2%2FMATIOS_UML2.xml) |
| BPMN | 222 | [Local XML](../../../src/Matios.Architecture.Kit.BPMN/MATIOS_BPMN.xml) | [Proposed web link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.BPMN%2FMATIOS_BPMN.xml) |
| Security | 130 | [Local XML](../../../src/Matios.Architecture.Kit.Security/MATIOS_Security.xml) | [Proposed web link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Security%2FMATIOS_Security.xml) |
| Cloud | 126 | [Local XML](../../../src/Matios.Architecture.Kit.Cloud/MATIOS_Cloud.xml) | [Proposed web link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Cloud%2FMATIOS_Cloud.xml) |
| AI | 142 | [Local XML](../../../src/Matios.Architecture.Kit.AI/MATIOS_AI.xml) | [Proposed web link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.AI%2FMATIOS_AI.xml) |
| Data | 154 | [Local XML](../../../src/Matios.Architecture.Kit.Data/MATIOS_Data.xml) | [Proposed web link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Data%2FMATIOS_Data.xml) |
| DevOps | 148 | [Local XML](../../../src/Matios.Architecture.Kit.DevOps/MATIOS_DevOps.xml) | [Proposed web link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.DevOps%2FMATIOS_DevOps.xml) |
| Integration | 178 | [Local XML](../../../src/Matios.Architecture.Kit.Integration/MATIOS_Integration.xml) | [Proposed web link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Integration%2FMATIOS_Integration.xml) |
| Observability | 162 | [Local XML](../../../src/Matios.Architecture.Kit.Observability/MATIOS_Observability.xml) | [Proposed web link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Observability%2FMATIOS_Observability.xml) |
| Icons | 2132 | [Local XML](../../../src/Matios.Architecture.Kit.Icons/MATIOS_Icons.xml) | [Proposed web link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Icons%2FMATIOS_Icons.xml) |
| Blocks | 32 | [Local XML](../../../src/Matios.Architecture.Kit.Blocks/MATIOS_Blocks.xml) | [Proposed web link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Blocks%2FMATIOS_Blocks.xml) |
| Network | 72 | [Local XML](../../../src/Matios.Architecture.Kit.Network/MATIOS_Network.xml) | [Proposed web link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Network%2FMATIOS_Network.xml) |

[Proposed all-library link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2FMATIOS_Core.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2FMATIOS_C4.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.UML2%2FMATIOS_UML2.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.BPMN%2FMATIOS_BPMN.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Security%2FMATIOS_Security.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Cloud%2FMATIOS_Cloud.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.AI%2FMATIOS_AI.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Data%2FMATIOS_Data.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.DevOps%2FMATIOS_DevOps.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Integration%2FMATIOS_Integration.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Observability%2FMATIOS_Observability.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Icons%2FMATIOS_Icons.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Blocks%2FMATIOS_Blocks.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2Fsrc%2FMatios.Architecture.Kit.Network%2FMATIOS_Network.xml) · [Proposed Core/C4 link](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2FMATIOS_Core.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FMatiosSpa%2Fmatios-architecture-kit%2Fmain%2FMATIOS_C4.xml)

The 3,819 total counts library entries, including variants and reusable diagrams. The 1,080 sample files include language/theme variants. Twelve optional modules remain previews; this proposal does not promote them to stable releases.

## Visual examples

The files below are byte-for-byte copies of existing native Draw.io exports. SVG previews stay sharp when enlarged; original PNGs are available for the PR. No synthetic diagrams or editor screenshots are introduced.

### C4 · System context

[![C4 · System context](images/c4-context.svg)](images/c4-context.png)

System boundaries and relationships, in the light palette. [Native diagram](../../../samples/en/base/c4/c1-system-context/light/architecture.drawio) · [SVG](images/c4-context.svg) · [PNG 2825 × 2591](images/c4-context.png)

### UML2 · Class diagram

[![UML2 · Class diagram](images/uml-class.svg)](images/uml-class.png)

Native compartments and relationships with editable content. [Native diagram](../../../samples/en/uml2/class/light/architecture.drawio) · [SVG](images/uml-class.svg) · [PNG 2702 × 2672](images/uml-class.png)

### BPMN · Approval lanes

[![BPMN · Approval lanes](images/bpmn-approval.svg)](images/bpmn-approval.png)

Process steps, decisions and responsibility lanes. [Native diagram](../../../samples/en/bpmn/approval-lanes/light/architecture.drawio) · [SVG](images/bpmn-approval.svg) · [PNG 3002 × 4052](images/bpmn-approval.png)

### Cloud · Multi-zone web

[![Cloud · Multi-zone web](images/cloud-web.svg)](images/cloud-web.png)

Cloud architecture in the dark palette. [Native diagram](../../../samples/en/cloud/multi-zone-web/dark/architecture.drawio) · [SVG](images/cloud-web.svg) · [PNG 3002 × 6008](images/cloud-web.png)

### Security · Zero Trust

[![Security · Zero Trust](images/security-zero-trust.svg)](images/security-zero-trust.png)

Trust boundaries, identity and explicit access paths. [Native diagram](../../../samples/en/security/zero-trust/dark/architecture.drawio) · [SVG](images/security-zero-trust.svg) · [PNG 3002 × 5702](images/security-zero-trust.png)

### AI · Tenant-aware RAG

[![AI · Tenant-aware RAG](images/ai-tenant-rag.svg)](images/ai-tenant-rag.png)

Retrieval architecture with tenant and access boundaries. [Native diagram](../../../samples/en/ai/tenant-rag/dark/architecture.drawio) · [SVG](images/ai-tenant-rag.svg) · [PNG 3002 × 4568](images/ai-tenant-rag.png)

### Icons · Backend stack

[![Icons · Backend stack](images/icons-backend.svg)](images/icons-backend.png)

Independent technology icons with their original source and trademark notices. [Native diagram](../../../samples/en/icons/backend-stack/dark/architecture.drawio) · [SVG](images/icons-backend.svg) · [PNG 3066 × 3606](images/icons-backend.png)

### Blocks · Platform composition

[![Blocks · Platform composition](images/blocks-platform.svg)](images/blocks-platform.png)

Native grouped fields and child workspaces with embedded SVG artwork. [Native diagram](../../../samples/en/blocks/platform-composition/dark/architecture.drawio) · [SVG](images/blocks-platform.svg) · [PNG 3606 × 3186](images/blocks-platform.png)

### Network · Port-to-port patching

[![Network · Port-to-port patching](images/network-ports.svg)](images/network-ports.png)

Editable connections attached to individual numbered ports. [Native diagram](../../../samples/en/network/port-to-port/dark/architecture.drawio) · [SVG](images/network-ports.svg) · [PNG 4026 × 3786](images/network-ports.png)

## References

- [Upstream catalog and sharing instructions](https://github.com/jgraph/drawio-libs/blob/review/README.md)
- [Official public custom-library documentation](https://www.drawio.com/docs/manual/shapes/public-custom-libraries/)
- [MATIOS license](../../../LICENSE)
- [Existing editor evidence](../../../docs/editor-review-2026-11-30.md)
