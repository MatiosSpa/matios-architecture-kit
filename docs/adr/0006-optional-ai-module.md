# ADR 0006: Optional native AI architecture module

Status: accepted for the local preview; interactive editor acceptance pending.

## Context

AI designs need to distinguish generated candidates, retrieved data, tool
execution authority and evaluation evidence. Generic service cards alone do not
make those boundaries visible. Existing MATIOS diagrams must remain compatible.

## Decision

Ship AI as an independent XML library and optional JSON panel with stable
`ai-shape-` and `ai-edge-` identifiers. Reuse MATIOS Signature native primitives,
role accents and inline vector badges. Keep source generation deterministic and
examples centralized under `samples/<language>/ai/<scenario>/<theme>`.

Cover inference, retrieval, agents/tools and assurance with 16 scenarios, three
languages and two themes. Pin the conceptual MCP example to revision 2025-11-25.
Use distinct proposal, authorization, observation and rejection relationships.
Keep source DRAWIO/XML editable and export vector SVG and high-density PNG with
the official Draw.io exporter. Ship an independently reproducible preview ZIP.

## Consequences

The original installer and prior modules are unchanged. This preview is a
modeling vocabulary, not a runnable AI system or a compliance claim. Automated
checks establish native graph, rendering and package properties; interactive
Desktop/web acceptance remains separately recorded. Extension of the original
installer requires its own release decision.

[Coverage](../modules/ai-coverage.md) · [Validation](../modules/ai-validation.md)
