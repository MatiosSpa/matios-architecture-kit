# ADR 0003 — Optional BPMN notation module

Status: accepted for the local preview.

## Context

BPMN activities, event contexts and participant boundaries have execution-related
meaning that cannot be represented by relabeling generic architecture symbols.
The kit needs a consistent MATIOS Signature drawing vocabulary without changing
existing Core/C4 or UML2 diagrams and installation behavior.

## Decision

Deliver BPMN as an independent native XML palette, optional JSON configuration,
offline gallery and reproducible preview archive. Generate 103 shape kinds and
eight connector kinds in two themes, with translated library metadata. Deliver
16 scenarios across process, collaboration, choreography and conversation views
in three languages and both themes. Keep notation-specific rings, fills, borders
and arrowheads; use Signature decoration only where it preserves those meanings.

Use native mxGraph cells and self-contained vector paths for markers. Mark
decorative children as non-connectable. Model boundary events as activity
children, and retain explicit parent/terminal relationships in nested examples.
Reuse development helpers for translation and official Draw.io export without
creating a runtime dependency on the UML2 palette. Validate scope and handler
rules, image fidelity, deterministic generation and packaging.

## Consequences

The module is opt-in and leaves existing installers and module assets unchanged.
Interactive Desktop/web acceptance remains a separate gate. This delivery is a
drawing kit: it does not provide a process engine, executable BPMN XML, BPMN DI
exchange or complete metamodel validation. Diagram XML remains Draw.io geometry.
