# Changelog

## Mermaid Signature preview — 2026-11-30

- Deliver 23 scenarios across eleven topic groups using five native Mermaid
  grammars; include EN/ES/PT and light/dark variants (138 editable sources).
- Add reusable themes, SVG previews, PNGs at 3× scale, an offline filterable
  gallery, source/image provenance and deterministic standalone packaging.
- Pin Mermaid 12.4.0, Mermaid CLI 12.2.0 and Puppeteer 25.19.0 with a lockfile.
- Document local compatibility, C4/process adaptations, editing and host-specific
  acceptance boundaries. Keep the existing Draw.io edition unchanged.

## Edition layout — 2026-11-30

- Move the complete Draw.io edition under `drawio/`, including configuration,
  libraries, samples, catalogs, documentation, generators, tests and packages.
- Keep repository governance and archive tooling at the root; move brand assets
  to `shared/assets/` and document shared visual principles.
- Reserve `mermaid/` for future implementation without adding Mermaid diagrams.
- Update navigation, CI and build instructions. Preserve native diagrams,
  previews, palette IDs and original installer bytes; refresh optional archive
  documentation while keeping their standalone internal layout.
- Retain the documented Preferences selection fix and owner confirmation of
  all eleven MATIOS panels.

## Observability Signature preview — local delivery

- Add 68 native shape kinds and 13 relationships in two themes (162 entries).
- Deliver 16 scenarios and 96 EN/ES/PT DRAWIO/XML examples with SVG and 3× PNG.
- Cover instrumentation, collection, SLI/SLO, burn-rate alerts and response.
- Preserve fixed themes and prior assets; add an independent gallery, coverage
  guide, semantic checks and reproducible package.
- Complete local previews for the planned modules; editor acceptance stays open.

## Integration Signature preview — local delivery

- Add 74 native shapes and 15 relationship kinds in both themes (178 entries).
- Deliver 16 scenarios and 96 EN/ES/PT DRAWIO/XML examples, vector SVG and 3× PNG.
- Cover adapters, routing, aggregation, fan-out, outbox/inbox atomicity, bounded
  retries, saga compensation, circuit breakers and authorized payload references.
- Add an independent gallery, coverage guide, semantic checks and reproducible ZIP.
- Preserve existing modules and fixed themes; track interactive acceptance separately.

## DevOps Signature preview — local delivery

- Add 61 native shapes and 13 connector kinds in both themes (148 entries).
- Deliver 16 scenarios and 96 EN/ES/PT DRAWIO/XML examples, vector SVG and 3× PNG.
- Model reviewed changes, untrusted CI, artifact evidence, OIDC, infrastructure
  plans, GitOps, canary/blue-green, schema rollout and audited recovery.
- Add an independent gallery, coverage guide, semantic tests and reproducible ZIP.
- Preserve existing modules and fixed sample colors; interactive acceptance stays
  separate from local automation and image review.

## Fixed sample themes — local correction

- Preserve the authored light/dark palette when Draw.io changes its editor
  appearance. All 642 examples now disable automatic page color adaptation.
- Apply the setting in the base layout tool and every optional sample generator;
  synchronize native XML copies and all six optional preview archives.
- Preserve shape colors, text, geometry, editable connections, SVG/PNG previews,
  palette libraries and the original Core/C4 installer.
- Add catalog-wide theme regression checks. Existing copies must be reopened
  from the updated files; see [theme behavior](drawio/docs/installation.md#sample-themes).

## Data Signature preview — local delivery

- Add 63 native shape kinds and 14 connector kinds in both themes (154 entries).
- Add editable field compartments, keys and crow's-foot cardinality relationships.
- Deliver 16 scenarios across modeling, movement, platforms and governance:
  96 EN/ES/PT DRAWIO/XML examples with official SVG and high-density PNG previews.
- Distinguish ETL/ELT, CDC positions, event-time lateness, quality rejection,
  lineage identities, governed products and accepted-checkpoint replay.
- Add the seventh sample group, gallery, coverage/sources, editing guide,
  semantic tests and deterministic independent package with SHA-256 sidecar.
- Preserve prior diagram, image, palette and archive bytes. Desktop/web
  interactive acceptance and publication remain separate gates.

## AI Signature preview — local delivery

- Add 59 native shape kinds and 12 connector kinds in both themes (142 entries).
- Add 16 scenarios across inference, retrieval, agents/tools and assurance:
  96 EN/ES/PT DRAWIO/XML examples with official vector SVG and 3× PNG previews.
- Distinguish untrusted context, tool proposals, authorized execution, bounded
  agents, MCP host/client/server roles and reviewed evaluation evidence.
- Add the sixth sample group, offline gallery, coverage, sources, editing guide,
  validation, deterministic independent package and SHA-256 sidecar.
- Preserve previous diagram, palette, image and archive bytes. Interactive
  Desktop/web acceptance and publication remain separate gates.

## Unreleased
- Add the optional MATIOS Signature Cloud preview: 126 native light/dark entries and 96 EN/ES/PT examples across foundations, compute, data and hybrid resilience.
- Include editable regions, zones, networks and clusters, distinct traffic/control/replication/recovery arrows, vector SVG and official 3× PNG, independent packaging and coverage documentation.
- Add Cloud as the fifth centralized sample group for each language, preserving all existing diagrams and previews.
- Centralize all 354 examples into four real folders per language: Base, UML2, BPMN and Security. Update module generation, manifests, galleries and standalone archives for the unified layout.
- Organize root samples by language, family, scenario and theme; add grouped galleries and links to optional modules, preserve all native diagrams and previews, and prevent cross-language export staging collisions.
- Add the optional MATIOS Signature Security preview: 130 native palette entries and 96 EN/ES/PT examples across threats, identity, Zero Trust and operations, in light/dark themes.
- Include trust containers, STRIDE review, attack trees, OAuth/PKCE, passkeys, contextual authorization, mTLS, credential rotation, incident response, recovery and supply-chain reviews.
- Add independent Security installation, primary-source coverage, native semantic checks, official SVG/3× PNG previews, an offline gallery and deterministic packaging.
- Add the optional MATIOS Signature BPMN preview: 222 native light/dark palette entries, 62 event variants and 96 editable EN/ES/PT examples across process, collaboration, choreography and conversation views.
- Include transaction/cancellation, compensation, event subprocesses, message races, data artifacts and editable double-line conversation links, with vector SVG and 3× PNG previews.
- Add BPMN installation/modeling guides, an offline filtered gallery, semantic scope checks, deterministic generation/packaging and a separate Desktop/web acceptance checklist.
- Complete UML diagram-family coverage: 136 palette entries and 96 editable examples across 14 families, including composite states and nested interaction fragments. Add the coverage guide and expanded notation checks.
- Apply the MATIOS Signature visual treatment throughout UML2: native layered badges, responsibility colors, subtle depth, clearer class compartments and refreshed examples/gallery.
- Add an optional UML2 preview with 80 native light/dark palette entries and 48 editable examples covering eight diagram families in EN/ES/PT.
- Add deterministic UML2 generation, semantic marker tests, an offline gallery, standalone packaging and an explicit editor acceptance checklist.
- Expand the extension roadmap into specification, implementation and example/acceptance tasks for every planned module.
- Reflow all 66 localized samples for readable README previews with larger native components and labels.
- Export vector-only SVG and 3× PNG images with Draw.io Desktop, preserving light/dark backgrounds and improving dark-label contrast.
- Validate sample text preservation, preview dimensions, vector content, repeatable layouts and safe export failure handling.

## 1.0.0 — initial release candidate
- 111 Core and 74 C4 entries, including eight flexible Core connectors.
- Compact two-palette configuration, English fallback, Spanish and Portuguese native label metadata.
- Original complete installer preserved, plus repository documentation and 66 localized editable sample variants with PNG/SVG previews.
- Structural validation and reproducible preview scripts.
- Live editor verification pending. Earlier development iterations are not public releases.
