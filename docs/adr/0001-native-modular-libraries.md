# ADR 0001 — Native modular libraries

Status: accepted for the repository draft.

Context: Draw.io custom palettes are flat; deep collapsible trees are not supported by the native library format.
Decision: publish two native collections through JSON with portable XML alternatives. Keep editable groups and edges. Store translations on native objects; keep static search titles multilingual. Retain original ZIP.
Consequences: palette hierarchy is two independent panels; sample PNG/SVG are static, and C4 views are not synchronized.
