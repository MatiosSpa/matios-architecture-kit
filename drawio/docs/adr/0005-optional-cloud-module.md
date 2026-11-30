# ADR 0005 — Optional Cloud architecture module

Status: accepted for local implementation.

## Context

System context diagrams do not express region, availability-zone, network,
execution or recovery placement consistently. Provider-branded stencils would
tie the kit to product catalogs and introduce a different visual language.

## Decision

Add an independent Cloud palette in the established MATIOS Signature style.
Use native editable groups, embedded vector glyphs, translated labels and ten
distinct connector contracts. Keep provider-independent terminology and document
where a deployment must supply provider-specific behavior.

Store examples under the centralized language-first tree in the `cloud` group.
Keep the library, configuration, manifest and gallery in the Cloud module. Build
an independent archive containing both trees; preserve every existing palette,
example and installer. Reuse existing generation helpers without adding a
runtime dependency between installed palettes.

## Consequences

Cloud adds 126 palette entries and 96 example variants. Diagram semantics and
rendered output have reproducible checks. Interactive Desktop/web acceptance
remains a separate matrix. There is no provider account connection, executable
deployment, certification or publication implied by this module.
