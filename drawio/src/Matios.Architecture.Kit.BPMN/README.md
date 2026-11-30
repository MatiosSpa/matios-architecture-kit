# MATIOS BPMN

An optional native **BPMN 2.0.2 drawing library** in the **MATIOS Signature**
style: layered task badges, responsibility accents, subtle depth, clear labels
and distinct light/dark surfaces. Standard event rings, gateway markers and flow
arrowheads retain their meaning. Color supplements notation; it does not define it.

**[Open the offline gallery](gallery.html)** · [English examples](../../samples/en/bpmn/README.md) ·
[Spanish examples](../../samples/es/bpmn/README.md) · [Portuguese examples](../../samples/pt/bpmn/README.md)

## Included

- **222 palette entries**: 103 shape kinds and eight connector kinds, each in
  light and dark variants. The shapes include 62 event context/trigger variants.
- **Four views**: process, collaboration, choreography and conversation.
- **16 scenarios / 96 editable examples** in EN/ES/PT and both themes, each with
  identical DRAWIO/XML sources, vector SVG and high-resolution 3× PNG previews.
- Typed tasks, loops, multiple instances, call activities, expanded/collapsed
  subprocesses, event subprocesses, transactions and compensation handlers.
- Exclusive, inclusive, parallel, complex and event-based gateways; participants,
  lanes, data objects, collections, stores, annotations and groups.
- Native bendable sequence, conditional, default, message, association, directed
  association, data-association and double-line conversation connectors.

See the [palette inventory](CATALOG.md) and
[coverage and modeling guide](../../docs/modules/bpmn-coverage.md).

## Preview

[![Order process in MATIOS Signature](../../samples/en/bpmn/order-process/light/architecture.svg)](../../samples/en/bpmn/order-process/light/architecture.svg)

[![Collaboration in dark MATIOS Signature](../../samples/en/bpmn/collaboration/dark/architecture.svg)](../../samples/en/bpmn/collaboration/dark/architecture.svg)

Click an image for its full vector size. Open the gallery locally to filter by
language, theme and view. SVG stays sharp when enlarged; PNG is provided for
applications that need a raster image.

## Install the optional palette

1. In Draw.io Desktop or diagrams.net, use **File → Open Library from → Device**
   and select `MATIOS_BPMN.xml` from this directory.
2. Drag a light or dark entry onto a diagram. Palette titles contain EN/ES/PT
   search terms. Library labels carry native translation metadata with English
   fallback and `en`, `es`, `pt` and `pt-br` alternatives.
3. In an editor supporting Diagram Language, change **Extras → Diagram Language**
   to switch library labels. The three sample folders are separately localized.

Alternatively, `MATIOS_BPMN_Configuration.json` defines one optional
`matios-bpmn` panel. Back up the editor configuration and merge its library entry
into existing settings before applying it through **Extras → Configuration**;
restart the editor when prompted. Loading the standalone configuration without
merging can replace unrelated settings. XML library import is the simplest
installation path. Neither option requires installing UML2 first.

The original Core/C4 configuration and 1.0.0 installer remain separate.

## Open and edit examples

Use **File → Open from → Device** and select any `architecture.drawio` under the
sample folders. Its `architecture.xml` counterpart is the same Draw.io document;
do not import it as a palette. SVG and PNG are previews, not the editable source.

Labels, markers, participants, activities and connectors are native cells.
Select a child label within a group to edit its text. Attach connectors to the
semantic shape, not its decorative badge. Drag an edge segment or add waypoints
to bend a route; its endpoints remain native references. Reposition waypoints
when moving a large group. Boundary events are children of the attached activity;
moving that activity preserves attachment, while resizing may require adjusting
the event position. Expanded subprocesses and lanes are editable containers.

Keep sequence flows within one process scope, message flows between participants
and compensation associations outside normal sequence flow. The examples include
annotations explaining event races, non-interrupting reminders, transaction
cancellation and completion of ad-hoc work. They are fictional modeling examples.

## Rebuild from the repository

Install the repository development requirements, then run these commands from
the Draw.io edition root (`drawio/` in this repository):

```sh
python -X utf8 scripts/build_bpmn.py
python -X utf8 scripts/build_bpmn.py --export "<Draw.io executable>"
python -X utf8 scripts/package_bpmn.py
python -X utf8 -m unittest discover -s tests
```

The exporter accepts `--language`, `--theme` and `--sample` to limit image review.
Generation remains deterministic for the full native collection. Official
Draw.io exports are validated before replacing preview files, including a native
Signature mark that detects raster scale/crop problems. The independent preview
ZIP contains examples, images, guides and the license; rebuilding requires the
repository and development tools. Runtime diagrams need no external assets.

## Validation and limits

See the [validation evidence and editor acceptance checklist](../../docs/modules/bpmn-validation.md).
This is a locally validated drawing preview. Desktop/web interactive acceptance
remains a separate release gate. The kit does not implement a workflow engine,
simulation, BPMN execution XML, BPMN DI interchange or full metamodel validation.
The `.xml` examples are Draw.io geometry, not deployable BPMN process definitions.

Notation follows [OMG BPMN 2.0.2](https://www.omg.org/spec/BPMN/2.0.2) and the
[draw.io BPMN guide](https://www.drawio.com/docs/diagram-types/bpmn-2-0/).
Geometry, examples and explanatory text are authored for this kit; third-party
diagrams and specification text are not bundled.
