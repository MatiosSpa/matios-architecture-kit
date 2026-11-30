# MATIOS shared visual principles

Both editions belong to the same architecture kit. Shared brand assets live in
[shared/assets](../assets); tool-specific rendering rules and generators belong
to their respective editions.

Preserve readable labels, clear responsibility boundaries, semantic arrow
directions, consistent typography and sufficient contrast in light and dark
themes. Use text and geometry alongside color to communicate meaning. Keep
English, Spanish and Portuguese examples aligned without assuming identical
rendering capabilities across tools.

The current responsibility accents are:

| Responsibility | Accent |
|---|---|
| User/system | `#2563EB` |
| Service | `#7951C6` |
| Data | `#008C77` |
| Infrastructure | `#007FA5` |
| Security | `#CD4C54` |
| Observability | `#C17B18` |
| External | `#64748B` |

These are semantic base accents, not a requirement to use the same foreground
color on every surface. Theme-specific contrast adjustments remain necessary.
The [Draw.io design standard](../../drawio/docs/design.md) describes the existing
native Signature geometry and notation. The [Mermaid design guide](../../mermaid/docs/design.md)
describes its native themes and Signature export frame. Each edition keeps its
own notation coverage and rendering acceptance.
