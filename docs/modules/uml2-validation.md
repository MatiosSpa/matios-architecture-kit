# UML2 validation

Scope: the optional native UML2 preview, its 80 palette entries and 48 localized,
themed examples. The original Core/C4 definitions and installer remain unchanged.

## Reproducible checks

Run the repository validator and the unittest suite. `tests/test_uml.py` checks
library/configuration equality, native IDs and references, translations, UML
marker semantics, sample relationship direction, multiplicity, containment,
fork/join topology, deterministic generation, preview fidelity and local links.

Export with `python -X utf8 scripts/build_uml.py --export "<Draw.io executable>"`.
All SVG/PNG outputs are staged before replacement. Check every theme and language
at a readable display width, including the longest translated text, edge labels,
actor captions, class compartments, nested nodes and direction markers.

## Local evidence — 2026-11-29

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

## Manual editor acceptance

Use fictional examples and a separate copy of any edited diagram. Back up editor
configuration before JSON import. This is an acceptance matrix, not a claim that
all environments have already passed.

| Check | Expected result | Desktop | Web |
|---|---|---|---|
| Open every native sample | Editable shapes and connectors; no import error | Pending | Pending |
| Import XML library | One optional MATIOS UML2 palette, 80 entries | Pending | Pending |
| Use standalone JSON | UML2 appears after restart; unrelated config preserved by explicit merge | Pending | Pending |
| Drag representative entries | Native geometry; no flattened image or missing shapes | Pending | Pending |
| Edit class compartments | Header, attributes and operations can be edited separately | Pending | Pending |
| Reconnect and bend relationships | Endpoints stay attached; UML marker direction retained | Pending | Pending |
| Resize lifeline and execution bar | Vertical time layout remains editable; adjust message anchors as needed | Pending | Pending |
| Change library Diagram Language | EN/ES/PT/PT-BR labels follow metadata; technical terms remain stable | Pending | Pending |
| Save, close and reopen | Labels, geometry and connections persist | Pending | Pending |
| Offline reopen | No remote asset dependency | Pending | Not applicable |
| Base regression | Core/C4 configuration still has two panels without opting into UML2 | Pending | Pending |

## Limitations

SVG/PNG exports verify rendering through Draw.io Desktop, not interactive behavior
in every supported editor. No XMI, code generation or semantic model validation is
implemented. The module remains a preview until the manual matrix is accepted.
