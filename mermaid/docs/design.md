# MATIOS Signature for Mermaid

The edition follows the shared responsibility accents and adapts the visual
language to text-defined diagrams: tinted surfaces, legible typography, rounded
flow nodes, restrained shadows and labeled relationships. Technical markers,
class compartments, state transitions and ER cardinalities remain native.

Two complete theme JSON files use Mermaid's customizable `base` theme. Each
`.mmd` embeds its theme in frontmatter so it carries its colors when copied.
The configuration fixes the classic look, Dagre layout, fonts and curve style;
it disables HTML labels to produce portable SVG text. Hosts can still apply
their own configuration policy. See [Mermaid theme configuration](https://mermaid.js.org/config/theming.html)
and [frontmatter configuration](https://mermaid.js.org/config/configuration.html).

## Visual responsibilities

| Role | Base accent | Meaning |
|---|---|---|
| System/person | `#2563EB` | Users and system-facing interfaces |
| Service | `#7951C6` | Application behavior |
| Data | `#008C77` | State, persistence and publication |
| Infrastructure | `#007FA5` | Transport and execution infrastructure |
| Security/control | `#CD4C54` | Authorization, validation and rejection |
| Observability/evidence | `#C17B18` | Measurements and recorded outcomes |
| External | `#64748B` | Dependencies outside the modeled ownership |

Dark mode uses brighter accents on distinct tinted surfaces. Both themes use
explicit text colors; tests check at least 4.5:1 contrast for primary node text.
Roles are also named in flow nodes, and every relationship has a label. Dashed
arrows represent asynchronous delivery or explicitly labeled control messages;
red solid arrows identify failure paths. These conventions are specific to the
flowchart examples, not replacements for native UML or ER arrow semantics.

## Native graph and presentation frame

The `.mmd` contains the themed graph and accessibility title/description. The
exporter retains Mermaid's generated graph and places it inside a vector
presentation frame with a title, language/theme badge, accent rail and localized
design contract. This frame is an export treatment, not Mermaid syntax. A public
editor can show the native graph without that surrounding presentation.

SVG keeps text and lines as vectors with no raster images or HTML foreign objects.
PNG is rendered from the same framed SVG at three device pixels per logical pixel.
All diagrams have a minimum 1,000-pixel logical width, yielding PNGs at least
3,000 pixels wide. Arial/Helvetica fallback fonts may vary across operating systems;
pixel-identical exports are not promised across different browser/font versions.

Do not replace semantic markers with decorative badges. Use explicit boundaries,
descriptive arrows and the design contract to expose the assumptions that matter.
