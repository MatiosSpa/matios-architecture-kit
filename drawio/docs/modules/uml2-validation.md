# UML2 validation

Run development commands from the Draw.io edition directory (`drawio/` in the repository).

Scope: the optional native UML2 preview, its 136 palette entries and 96 localized,
themed examples covering 14 families and 16 scenarios. The original Core/C4
definitions and installer remain unchanged. Earlier sections retain historical
counts; the expansion evidence describes the current delivery.

## Reproducible checks

Run the repository validator and the unittest suite. `tests/test_uml.py` checks
library/configuration equality, native IDs and references, translations, UML
marker semantics, sample relationship direction, multiplicity, containment,
fork/join topology, deterministic generation, preview fidelity and local links.

Export with `python -X utf8 scripts/build_uml.py --export "<Draw.io executable>"`.
All SVG/PNG outputs are staged before replacement. Check every theme and language
at a readable display width, including the longest translated text, edge labels,
actor captions, class compartments, nested nodes and direction markers.

## Initial preview evidence — 2026-11-29

Historical results before the Signature refinement; current image dimensions
and the extended test count are recorded in the next section.

- The repository structural validator passes for the original 185 entries,
  315 translated objects, eight connector presets and 66 base examples.
- All 15 unittest checks pass, including eight UML2 checks. They cover native
  structure, marker semantics, generation determinism, label preservation,
  preview integrity, local links and archive reproducibility.
- Draw.io Desktop 28.0.4 on Windows exported all 48 SVG files and all 48 PNG files
  at 3x scale. The PNGs are 2382–2469 pixels wide and 2571–3531 pixels high.
  SVGs contain vector content without embedded raster images or foreignObject.
- Visual review covered all 48 examples across six language/theme contact
  sheets, plus the 80 library entries on eight native palette sheets exported
  at 1x. A follow-up export verified the corrected enumeration compartments,
  interface defaults and combined-fragment headings in both themes.
- The local browser gallery displayed its 48 cards and 48 native diagram links;
  language navigation and a readable Spanish class preview were checked.
  This browser check does not substitute for opening all samples in the editor.
- Tracked base libraries, configurations, samples and distribution files are
  byte-identical to their pre-UML2 Git versions.
- The separate preview archive contains 202 files, including the module,
  this validation document and the license. Tests compare every archived file
  with its source, reject unsafe paths and compare two independent builds.
  Text files use canonical LF line endings in the archive, including the inherited
  license; PNG bytes are preserved. Git attributes preserve generated UML2 text
  on Windows and Unix checkouts. The SHA-256 is in the adjacent checksum file.

These results establish a locally validated preview. The interactive matrix
below remains pending; no stable release or remote CI result is claimed.

## Signature refinement evidence — 2026-11-29

- Applied the approved MATIOS Signature design to the 80-entry optional library,
  its JSON configuration and all 48 examples. Classifiers have layered native
  badges, separate type/name labels and editable member compartments. Other
  symbols retain their UML outlines with responsibility colors and subtle depth.
- Preserved every pre-existing sample cell ID, semantic parent, relationship
  endpoint and label across the 48 native examples. Core/C4 files and the original
  installer remain unchanged.
- Draw.io Desktop 28.0.4 exported all 48 vector SVGs and 48 PNGs at 3x. Current
  PNGs are 2702 pixels wide and 2672–3632 pixels high. Six language/theme contact
  sheets and eight palette sheets covering all 80 entries were visually reviewed.
- Fixed a Windows raster capture scale/crop issue observed during class-preview
  export by forcing a consistent device scale. A native 64-unit Signature mark
  now validates raster scale before replacing staged images. Native canvases
  supply margins; the UML2 exporter does not request extra PNG borders.
- All 17 unittest checks pass. The new checks reject a simulated cropped raster
  and verify that decorative children cannot become connection targets. Existing
  checks cover UML markers, translated labels, deterministic generation, preview
  fidelity, links and deterministic packaging. Raster tests require Pillow; CI
  now installs it explicitly. Remote CI has not been run in this local delivery.
- Rebuilt the independent preview ZIP and its SHA-256 sidecar. No public release,
  push or completion of the interactive acceptance matrix is implied.

## Diagram-family expansion evidence — 2026-11-29

- Completed the authored coverage of all 14 diagram families: 47 shape kinds and
  21 connector kinds, yielding 136 light/dark library entries. The 16 scenarios
  produce 96 native examples in EN/ES/PT, each with matching XML, SVG and PNG.
  See the [coverage guide](uml2-coverage.md) for the family mapping and limits.
- Preserved the original 80 library entries exactly, including IDs and encoded
  native content. Compared all 192 assets belonging to the original 48 examples
  with the preceding revision: native/XML/SVG content and PNG bytes are unchanged
  (text line endings normalized for the Git comparison).
- Exported the 48 additional SVGs and 48 PNGs through Draw.io Desktop 28.0.4.
  All 96 PNGs are 2702 pixels wide, with heights from 2672 to 3827 pixels. The
  scale/crop guard passes; SVGs contain native vector geometry and text.
- Visually reviewed all eight new scenarios across six language/theme sheets,
  including full-width Spanish details, and all 56 new palette entries across
  seven native review sheets. Corrected message-label margins, profile arrow
  attachment, fragment guard clearance, operand dividers, long operator tabs
  and composite-state header corners during review.
- Expanded automated checks cover instance underlining and slots, typed-part and
  port containment, numbered messages, profile extension/application direction,
  interaction uses, nested state/history relationships, nested loop/alt operands
  and monotonic timing traces with their 180 ms constraint. Structural, preview,
  localization, reproducibility and packaging checks also cover all new examples.
- All 18 unittest checks pass locally after the final visual corrections.
- The independent ZIP contains 392 module files, two supporting guides and the
  license (395 files total). It includes all examples and previews; rebuilding
  still requires the repository and development tools. Core/C4 and the original
  installer pass their existing validation.
- Interactive Desktop/web acceptance remains pending below. Diagram-family
  coverage is complete for this drawing kit; this is not full UML metamodel
  conformance, a stable release or evidence of remote CI execution.

## Manual editor acceptance

Use fictional examples and a separate copy of any edited diagram. Back up editor
configuration before JSON import. This is an acceptance matrix, not a claim that
all environments have already passed.

| Check | Expected result | Desktop | Web |
|---|---|---|---|
| Open every native sample | Editable shapes and connectors; no import error | Pending | Pending |
| Import XML library | One optional MATIOS UML2 palette, 136 entries | Pending | Pending |
| Use standalone JSON | UML2 appears after restart; unrelated config preserved by explicit merge | Pending | Pending |
| Drag representative entries | Native geometry; no flattened image or missing shapes | Pending | Pending |
| Edit class compartments | Header, attributes and operations can be edited separately | Pending | Pending |
| Reconnect and bend relationships | Endpoints stay attached; UML marker direction retained | Pending | Pending |
| Resize lifeline and execution bar | Vertical time layout remains editable; adjust message anchors as needed | Pending | Pending |
| Edit expanded notation | Object slots, part/port containment, nested state regions and fragment operands remain editable | Pending | Pending |
| Adjust timing and profiles | Trace waypoints retain the time scale; extension and application arrows keep their direction | Pending | Pending |
| Change library Diagram Language | EN/ES/PT/PT-BR labels follow metadata; technical terms remain stable | Pending | Pending |
| Save, close and reopen | Labels, geometry and connections persist | Pending | Pending |
| Offline reopen | No remote asset dependency | Pending | Not applicable |
| Base regression | Core/C4 configuration still has two panels without opting into UML2 | Pending | Pending |

## Limitations

SVG/PNG exports verify rendering through Draw.io Desktop, not interactive behavior
in every supported editor. No XMI, code generation or semantic model validation is
implemented. The module remains a preview until the manual matrix is accepted.

## Unified sample layout

Examples now reside under the root `samples/<language>/uml2/<scenario>/<theme>/`
folders. Manifests, galleries and standalone preview packages use the same relative
layout. Native diagram and preview content is preserved. Generator output is a
workspace containing `src` and `samples`; the original base installer is unchanged.
