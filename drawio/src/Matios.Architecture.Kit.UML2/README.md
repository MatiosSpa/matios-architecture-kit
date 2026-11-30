# MATIOS UML2

An optional **UML 2.x notation library**, based on UML 2.5.1. This is a local
preview module, not a kit 2.0 release or a certified UML modeling tool.

The **MATIOS Signature** treatment extends the existing kit identity: layered
native badges, subtle depth, responsibility accents and a clear hierarchy between
type, name and members. Class compartments remain rectangular and editable;
other symbols retain their UML outlines. Services use violet, persistence teal,
users/systems blue and infrastructure cyan. Exception examples use red and
comments amber. Color supports the labels; it never defines UML semantics.

**[Open the offline gallery](gallery.html)** · [English examples](../../samples/en/uml2/README.md) ·
[Spanish examples](../../samples/es/uml2/README.md) · [Portuguese examples](../../samples/pt/uml2/README.md)

## Included

- 47 native shape kinds and 21 relationship kinds, in light and dark variants:
  **136 library entries** in one optional panel.
- All 14 diagram families across 16 scenarios, in EN/ES/PT and light/dark themes:
  **96 editable examples**, with matching XML, vector SVG and 3× PNG.
- Editable class compartments, actors, use cases, lifelines, execution bars,
  states, activity nodes, components, ports, packages, nodes and artifacts.
- Native connectors with different markers for generalization, realization,
  aggregation, composition, dependency, messages and control flow.

## Open an example now

1. Open `gallery.html` locally and choose a language and diagram.
2. Download or locate its `architecture.drawio` file.
3. In diagrams.net or Draw.io Desktop, select **File → Open from → Device**.
4. Select the native file. Double-click labels or class compartments to edit.
   Drag a relationship endpoint to reconnect it; use waypoints for bends.
5. Save as `.drawio`, close and reopen to check your changes.

An SVG/PNG is a preview; open the `.drawio` or matching `.xml` for native editing.
All examples use a fictional order-management domain. Identifier names such as
`createOrder()` and UML keywords stay language-neutral across translations.

## Install the optional palette

The simplest path is **File → Open Library from → Device**, then select
[MATIOS_UML2.xml](MATIOS_UML2.xml). It adds one UML2 panel alongside your libraries.
Core/C4 and the original two-panel configuration are not changed.

Alternatively, [MATIOS_UML2_Configuration.json](MATIOS_UML2_Configuration.json)
contains a self-contained UML2-only editor configuration. Back up your current
configuration before applying it through **Extras → Configuration** and restart
the editor. To keep other configured libraries, merge the `matios-uml2` entry into
their `libraries` list and append `matios-uml2` to `defaultLibraries`; do not
replace unrelated settings. Enable **MATIOS Extensions → MATIOS UML2** under
**More Shapes** if needed. Use either JSON or manual XML import to avoid duplicates.

Palette titles are fixed multilingual search strings. Native library labels
carry `label_en`, `label_es`, `label_pt` and `label_pt-br`; use **Extras → Diagram
Language** in a compatible editor. Examples are separate static language files,
so they do not switch languages automatically. Technical UML keywords are not
translated. Light/dark styling is explicit; it does not follow editor theme changes.

## Diagram guide

| Family | Example | What to inspect |
|---|---|---|
| Class | Order and its lines, repository contract and implementation | Three editable compartments, multiplicities, composition and realization |
| Sequence | Create and persist an order | Lifelines, execution bars, call/reply and asynchronous message markers; time downward |
| Use case | Place an order and optionally apply a coupon | Actor outside the system; include toward required behavior; extend toward the base case |
| State | Draft, paid, shipped or cancelled | Initial/final nodes; trigger, guard and effect on transitions |
| Activity | Validate, reserve and charge | Guarded decision, parallel fork and synchronizing join |
| Component | Portal, orders API and storage | Port square, provided-interface circle and dependency direction |
| Package | Presentation, application, infrastructure and domain | Package imports point toward imported packages |
| Deployment | Application and database hosts | Artifacts nested in deployment nodes; communication path |
| Object | A paid order with customer and line instances | Underlined instance names, slots and links |
| Composite structure | Checkout internals | Typed parts, boundary ports and delegation |
| Communication | Client, orders service and storage | Numbered messages alongside communication links |
| Timing | Payment and inventory readiness | Native state traces, shared time axis and duration constraint |
| Interaction overview | Validate, pay or reject | ref interaction uses, guarded decision and merge |
| Profile | ServiceProfile applied to OrdersModel | Stereotype, metaclass, extension and tagged values |
| State (advanced) | Nested fulfillment workflow | Composite state, region, shallow history and completion |
| Sequence (advanced) | Payment authorization attempts | Nested loop/alt, operand guards and message anchors |

See the [coverage and editing guide](../../docs/modules/uml2-coverage.md) for the
family mapping, advanced symbols and explicit scope. The palette includes
`alt`, `opt`, `loop`, `par`, `break` and `critical` frames; state additions include
H/H*, junction, entry/exit points and terminate. All connectors support native
waypoints; timing traces intentionally use a series of editable bends.

## Notation boundaries

Generalization uses a hollow triangle toward the general classifier; realization
adds a dashed line. Composition places the filled diamond at the whole end, while
shared aggregation uses a hollow diamond. A plain association carries no implied
navigability. Synchronous calls use filled arrowheads, asynchronous messages open
arrowheads, and replies dashed lines. These properties remain editable.

This module supplies drawing notation, not a semantic repository: it does not
validate a UML metamodel, synchronize views, generate code, execute behaviors or
interchange XMI. A C4 container and a UML component remain different concepts.
The examples cover all 14 diagram families, including nested state and interaction
scenarios. This does not implement every UML metaclass or optional notation.
Fragments, guards and nested regions are editable notation; their execution
semantics are not evaluated by the editor.

## Build and verification

From the Draw.io edition root (`drawio/` in this repository) (install the development dependencies first):

```text
python -m pip install -r requirements-dev.txt
python -X utf8 scripts/build_uml.py
python -X utf8 scripts/build_uml.py --export "<Draw.io executable>"
python -X utf8 scripts/validate.py
python -X utf8 -m unittest discover -s tests
python -X utf8 scripts/package_uml.py
```

`scripts/build_uml.py` and `scripts/uml_extended.py` are the canonical sources for
shape definitions and example geometry. Regeneration overwrites generated module XML/JSON, native examples,
sample indexes and gallery; preserve personal edits in another file. Image export
requires the existing development preview dependencies and Draw.io Desktop.
Exports are staged and validated before replacement. Windows raster capture uses
a fixed device scale; the Signature mark also checks the final PNG scale so a
cropped render is rejected before replacing any image. The generator never modifies
Core/C4 or the historical installer. The separate preview ZIP contains this module,
including examples and documentation; it is not the base installer.
The preview ZIP is for editor use. Rebuild commands require the full repository
checkout and its development dependencies.

See [validation evidence and the acceptance checklist](../../docs/modules/uml2-validation.md).
Structural checks and successful rendering do not prove editor behavior on every
platform. Complete the manual matrix before calling this module release-ready.

## References

- [OMG UML 2.5.1 specification and normative models](https://www.omg.org/spec/UML/2.5.1)
- [draw.io custom-library format](https://www.drawio.com/docs/reference/format-custom-shape-library/)
- [draw.io class notation](https://www.drawio.com/docs/diagram-types/uml/class-diagrams/)
- [draw.io sequence diagrams](https://www.drawio.com/docs/diagram-types/uml/sequence-diagrams/)
- [draw.io activity diagrams](https://www.drawio.com/docs/diagram-types/uml/activity-diagrams/)

The shapes and examples are authored natively for this kit; specification text and
third-party diagrams are not bundled. Repository licensing review still applies.
