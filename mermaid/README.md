# MATIOS Signature · Mermaid

Architecture diagrams written as code, with the MATIOS visual identity.
**23 scenarios · 11 groups · EN / ES / PT · light and dark · 138 editable examples.**

[Open the offline gallery](gallery.html) · [Spanish examples](samples/es/README.md) ·
[English examples](samples/en/README.md) · [Portuguese examples](samples/pt/README.md)

[![MATIOS AI · Tool authority](samples/en/ai/tool-authority/dark/architecture.svg)](samples/en/ai/tool-authority/dark/architecture.svg)

[Mermaid source](samples/en/ai/tool-authority/dark/architecture.mmd) ·
[Vector SVG](samples/en/ai/tool-authority/dark/architecture.svg) ·
[PNG 3×](samples/en/ai/tool-authority/dark/architecture.png)

## Start here

1. Open the gallery locally, choose a language, group and theme, then open a diagram.
2. Copy its `architecture.mmd` before editing. It includes the theme configuration.
3. Use a compatible Mermaid renderer to edit the graph. Use the supplied SVG/PNG
   when you want the complete Signature presentation frame.

No development installation is needed to browse the images. This edition uses
text-based diagrams rather than Draw.io sidebar panels. The locally qualified
toolchain is Mermaid 12.4.0 with Mermaid CLI 12.2.0. Other hosts have their own
versions and configuration policies; see [compatibility](docs/compatibility.md).

## Collection

| Group | Scenarios | Native notation / purpose |
|---|---:|---|
| [Core](samples/en/core/README.md) | 2 | Service landscape and reliable event delivery |
| [C4](samples/en/c4/README.md) | 2 | Context and container views adapted as flowcharts |
| [UML2](samples/en/uml2/README.md) | 3 | Native class, sequence and state diagrams |
| [BPMN](samples/en/bpmn/README.md) | 2 | Approval and compensation process adaptations |
| [Security](samples/en/security/README.md) | 2 | Zero Trust requests and trust-boundary review |
| [Cloud](samples/en/cloud/README.md) | 2 | Multi-zone services and controlled recovery |
| [AI](samples/en/ai/README.md) | 2 | Authorized retrieval and tool authority |
| [Data](samples/en/data/README.md) | 2 | Native ER model and quality-gated pipeline |
| [DevOps](samples/en/devops/README.md) | 2 | Verified delivery and canary decisions |
| [Integration](samples/en/integration/README.md) | 2 | Transactional outbox and webhook acceptance |
| [Observability](samples/en/observability/README.md) | 2 | Telemetry and multi-window burn-rate response |

Every scenario has three languages and two themes, with `.mmd`, `.svg` and `.png`
files. The 138 SVGs remain vector-based and the 138 PNGs are at least 3,000 pixels
wide. Text, relationships and design-contract notes are localized; stable code
identifiers are shared. See the detailed [coverage](docs/coverage.md).

### Native data modeling

[![MATIOS Data · Relational model](samples/en/data/order-model/light/architecture.svg)](samples/en/data/order-model/light/architecture.svg)

[Mermaid source](samples/en/data/order-model/light/architecture.mmd) ·
[PNG 3×](samples/en/data/order-model/light/architecture.png)

## Themes and source

- [Light theme](themes/matios-signature-light.json)
- [Dark theme](themes/matios-signature-dark.json)
- [Canonical scenario catalog](scripts/catalog.py)
- [Source generator](scripts/build.py)
- [Official-renderer export pipeline](scripts/render.mjs)
- [Source manifest](manifest.json) and [image provenance](render-report.json)

The colored graph is native Mermaid. The export pipeline adds the surrounding
Signature frame and localized design contract. Other Mermaid hosts may render
only the graph; the [design guide](docs/design.md) explains the distinction.
C4 and BPMN group names organize familiar architecture topics, not a claim of
native C4/BPMN feature parity with the Draw.io edition.

## Development

From this edition's directory, with Node.js 22.13+ and Python 3.12+:

```text
npm ci
npm run build
npm run render
npm run validate
npm run package
npm test
npm run test:browser
```

Dependencies are development-only. Packaging writes `dist/MATIOS_Mermaid_preview.zip`
with sources, themes, images, gallery, documentation and build tooling, plus a
SHA-256 sidecar. Extract the archive and open its gallery without installing tools.

[Installation](docs/installation.md) · [Editing](docs/editing.md) ·
[Design](docs/design.md) · [Compatibility](docs/compatibility.md) ·
[Validation](docs/validation.md) · [MIT license](LICENSE)
