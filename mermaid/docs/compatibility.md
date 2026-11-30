# Compatibility and boundaries

## Qualified local toolchain

| Component or environment | Scope |
|---|---|
| Mermaid 12.4.0 + Mermaid CLI 12.2.0 | All 138 sources parsed and rendered by the pinned local toolchain |
| Puppeteer 25.19.0 / packaged Chromium | SVG framing, PNG export and local gallery checks |
| Offline gallery | Static local images and filters; no remote scripts or fonts |
| Other Mermaid editors, extensions or embedded renderers | Manual host-specific acceptance remains pending |
| GitHub native Mermaid fences | Rendering/version policy belongs to GitHub; exact appearance not qualified here |
| Draw.io Mermaid import | No interchange or editable-shape equivalence claimed |

The precise Chromium build used for the delivered assets is recorded in
[render-report.json](../render-report.json). This is a Mermaid edition with five
native grammar families, not a port of every Draw.io shape or every Mermaid
diagram type.

## Editing in another host

Paste the complete `.mmd` content, including frontmatter. Confirm that the host
supports the diagram grammar, theme variables, custom classes and frontmatter.
Hosts may ignore customization or run a different engine version. Prefer the
delivered SVG/PNG when the exact gallery appearance matters. Public editor
acceptance was not substituted by local headless export tests.

GitHub supports Mermaid code fences and documents checking its active renderer
with the `info` diagram. Its version is not pinned by this repository. See
[GitHub's diagram documentation](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams).
The README galleries intentionally embed exported SVG previews.

## Notation scope

- Core, Security, Cloud, AI, DevOps, Integration and Observability use labeled
  flowcharts for architecture concepts.
- C4 views are flowchart adaptations with explicit element types and boundaries.
  They do not use Mermaid's separate C4 grammar or claim complete C4 tooling.
- The `bpmn` group contains process-flow adaptations. It is not native BPMN 2.0
  notation, executable BPMN XML, choreography or a workflow engine.
- UML2 covers class, sequence and state diagrams in this first collection.
  Other UML families from the Draw.io edition have not been ported.
- Data includes native ER notation and a flowchart pipeline. ER examples describe
  design; they do not generate migrations or enforce database constraints.

Mermaid controls node placement and edge routing. Change graph direction,
relationships or the supported curve setting in source; this edition does not
provide Draw.io-style draggable connector waypoints. Presentation shadows and
frame details can differ when another host supplies its own CSS.

## Sources

- [Official Mermaid CLI](https://github.com/mermaid-js/mermaid-cli)
- [Flowcharts](https://mermaid.js.org/syntax/flowchart.html)
- [Class diagrams](https://mermaid.js.org/syntax/classDiagram.html)
- [ER diagrams](https://mermaid.js.org/syntax/entityRelationshipDiagram.html)

The CLI's Node API is version-sensitive; this edition pins it and validates
actual rendered output. Upgrade the lockfile only with regenerated previews and
the complete validation suite.
