# ADR 0007: Optional native Data architecture module

Status: accepted for the local preview; interactive editor acceptance pending.

## Context

Data architecture requires both structural relationships and movement/lifecycle
contracts. Generic storage icons cannot express keys, cardinalities, fact grain,
CDC restart positions or quarantine paths. Existing MATIOS assets must stay stable.

## Decision

Deliver an independent XML library and optional JSON panel with stable
`data-shape-` and `data-edge-` IDs. Reuse native MATIOS Signature primitives and
inline vector glyphs. Add field compartments and native crow's-foot endpoints
for modeling, with distinct transfer, stream, metadata and policy connectors.

Cover modeling, movement, platforms and governance in 16 scenarios, EN/ES/PT and
two themes. Keep canonical sources deterministic, examples centralized under
`samples/<language>/data/<scenario>/<theme>`, and previews exported by Draw.io.
Ship an independently reproducible archive with a SHA-256 sidecar.

## Consequences

Drawings describe architecture; they do not execute SQL or pipelines, enforce
constraints, or provide data-service guarantees. Automated graph, translation,
rendering and packaging checks supplement separate Desktop/web editor acceptance.
The original installer and previous module assets are preserved. Data can be
reviewed independently while future modules remain outside this delivery.

[Coverage](../modules/data-coverage.md) · [Validation](../modules/data-validation.md)
