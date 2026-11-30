# BPMN validation

Run development commands from the Draw.io edition directory (`drawio/` in the repository).

Scope: the optional MATIOS Signature BPMN drawing preview, with 222 palette
entries and 96 localized/themed examples across four views and 16 scenarios.
See the [coverage guide](bpmn-coverage.md) for notation and modeling boundaries.

## Reproducible checks

Run `python -X utf8 scripts/validate.py` and
`python -X utf8 -m unittest discover -s tests` from the Draw.io edition root (`drawio/` in this repository).
The nine BPMN tests check library/configuration equality, unique native IDs,
translations, context-specific event rings and marker fill, connector semantics,
process/message boundaries, event subprocesses, transaction cancellation,
compensation routing, deterministic generation, preview text and scale, local
links, archive contents and deterministic packaging. Negative fixtures reject
sequence flow crossing pools and message flow inside a single participant.

Rebuild previews with `python -X utf8 scripts/build_bpmn.py --export "<Draw.io executable>"`.
The generator uses batches of 16 to limit Windows Electron capture pressure.
Outputs are staged and validated before replacing repository images. SVG contains
native vector geometry and text; PNG uses 3× scale and a Signature crop guard.

## Local delivery evidence — 2026-11-29/30

- All 27 repository unittest checks pass locally, including nine BPMN checks;
  the base validator passes for the preserved Core/C4 libraries and installer.
- Draw.io Desktop 28.0.4 on Windows exported all 96 vector SVGs and 96 PNGs at
  3×. PNG dimensions are 3002 pixels wide and 3752–5102 pixels high. SVG preserves
  every native label, explicit theme backgrounds and a minimum font size of 18.
  There are no embedded raster images or foreignObject label fallbacks.
- Visual review covered all 96 examples on six language/theme sheets and all
  222 library entries on seven native palette sheets. Full-size details covered
  boundary timers, error recovery, message flows and conversation links. Review
  corrected the data-store cylinder sizing before the final complete export.
- Browser review of the local gallery verified the 96-card initial inventory,
  Spanish/dark/conversation and collaboration filters, the 13 Portuguese/light
  process examples and navigation to a readable full-size Spanish SVG. This does
  not replace the interactive editor matrix below.
- The independent archive contains 393 module files, two supporting guides and
  the license: 396 files total. Packaging compares every entry with its canonical
  source, normalizes text to LF, preserves PNG bytes and produces identical bytes
  across independent builds. The SHA-256 is stored beside the archive.
- Compared 1117 previously tracked asset files with the preceding Git revision;
  Core/C4 assets, UML2 assets and their existing distribution archives are
  unchanged (text line endings normalized). All 791 local links in the touched
  guides and Markdown indexes resolve. The module uses a separate palette and package; no base installer
  integration or public release occurs in this delivery.

## Manual editor acceptance

The matrix below records pending interactive checks, separately from successful
CLI rendering and structural checks. Use copies of the fictional examples.

| Check | Expected result | Desktop | Web |
| --- | --- | --- | --- |
| Open all examples | Native editable labels, shapes and routes; no import error | Pending | Pending |
| Import XML library | One optional palette with 222 entries | Pending | Pending |
| Merge standalone JSON | BPMN panel appears; unrelated settings preserved | Pending | Pending |
| Drag representative shapes | Event markers, task badges and gateways remain native | Pending | Pending |
| Change Diagram Language | EN/ES/PT/PT-BR library labels follow metadata | Pending | Pending |
| Bend and reconnect edges | Arrowheads, dashes and conversation double lines persist | Pending | Pending |
| Move activities with boundary events | Events remain attached; adjust after resizing | Pending | Pending |
| Edit nested process containers | Pool/lane/subprocess containment remains usable | Pending | Pending |
| Edit choreography bands | Initiator and responder labels remain independent | Pending | Pending |
| Save, close and reopen | Geometry, labels and terminal references persist | Pending | Pending |
| Reopen offline | No remote image, font or stencil dependency | Pending | Not applicable |
| Optional-module regression | Core/C4 and UML2 remain usable independently | Pending | Pending |

No public release, remote CI execution, executable BPMN conformance or complete
Desktop/web acceptance is implied by this local delivery.

## Unified sample layout

Examples now reside under the root `samples/<language>/bpmn/<scenario>/<theme>/`
folders. Manifests, galleries and standalone preview packages use the same relative
layout. Native diagram and preview content is preserved. Generator output is a
workspace containing `src` and `samples`; the original base installer is unchanged.
