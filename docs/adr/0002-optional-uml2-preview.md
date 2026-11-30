# ADR 0002 — Optional UML2 notation module

Status: accepted for the local preview.

## Context

The base kit has 185 Core/C4 entries and a preserved historical installer. UML
relationships have notation-specific meaning, so relabeling C4 symbols would lose
important distinctions. The new module must not alter existing diagrams or force
a third palette on base users.

## Decision

Keep UML2 under its own module directory, with a portable XML library, a separate
JSON configuration and a standalone preview ZIP. `UML2` refers to UML 2.x notation,
using UML 2.5.1 as a reference; it is not a kit version increment. The expanded
preview uses 47 shape and 21 relationship kinds in explicit light/dark variants.
Generate 16 scenarios covering 14 diagram families in three languages and two
themes from deterministic Python sources. Preserve the initial 80 palette IDs
and the original eight scenarios while extending coverage.

Use native mxGraph cells, editable compartments and terminal references; do not
embed raster symbols, external fonts or remotely hosted stencils. Library labels
have translation metadata while localized examples are separate static files.
Official Draw.io exports provide SVG/PNG previews. Semantic marker, topology,
translation, regeneration and preview checks run with the existing test suite.

## Consequences

Base configuration and the 1.0.0 installer remain byte-for-byte unchanged. Users
must opt into the UML2 palette; JSON installation requires backing up and merging
existing configuration. Shapes and sample labels are editable, but automatic UML
semantic validation, code generation, XMI interchange and synchronized views are
out of scope. Interactive Desktop/web acceptance is a separate release gate.
Future modules follow the same independent delivery pattern.

## Visual refinement

The approved MATIOS Signature direction extends the existing Core/C4 identity
with layered native badges, responsibility accents and subtle depth. UML outlines
and marker semantics remain recognizable. Decorative children cannot become
connection targets; class members and localized names remain editable. The native
canvas provides margins, while PNG scale validation prevents clipped exports on
Windows displays with different DPI settings.
