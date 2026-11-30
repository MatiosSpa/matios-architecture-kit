# Security validation

Run development commands from the Draw.io edition directory (`drawio/` in the repository).

Scope: the optional MATIOS Signature Security drawing preview, with 130 palette
entries and 96 localized/themed examples across four views and 16 scenarios.
See the [coverage guide](security-coverage.md) for semantics and exclusions.

## Reproducible checks

Run `python -X utf8 scripts/validate.py` and
`python -X utf8 -m unittest discover -s tests` from the Draw.io edition root (`drawio/` in this repository).
The nine Security tests cover palette/configuration equality, translations,
native terminal references, explicit trust crossings, mediated access paths,
PE/PA/PEP roles, OAuth verifier exchange, passkey assertions, AND/OR gates,
lifecycle safeguards, deterministic generation, vector text, raster scale,
local links, gallery inventory, archive bytes and missing-asset rejection.

Negative cases reject reserved JavaScript identifiers used by Draw.io's codec,
connectors attached to decoration, unmarked trust crossings and incomplete
packages. The export review caught a `keys` identifier collision; the canonical
source now uses `recovery-keys`, with a guard against Array prototype members.

Rebuild with `python -X utf8 scripts/build_security.py --export "<Draw.io executable>"`.
The exporter uses batches of 16 and stages outputs before replacement. PNG scale
is 3×, with the native Signature mark used to detect inconsistent crop/scale.
SVG retains native text and vector geometry without raster or foreignObject fallbacks.

## Rendering and preservation evidence — 2026-11-30

- All 36 repository tests pass locally, including the nine Security checks.
  The base validator passes for the preserved Core/C4 kit and original installer.
- Draw.io Desktop 28.0.4 on Windows exported 96 SVG and 96 PNG files. All PNGs
  are 3002 pixels wide, with heights from 3947 to 6182 pixels.
- All native labels survive in the SVG text, with minimum font size 18 and
  explicit backgrounds. Visual review covered six language/theme example sheets
  and all 130 palette entries from seven native sheets. Enlarged details covered
  OAuth, access policy, trust boundaries and segmentation. Corrections separated
  boundary annotations from headers, moved the policy reply away from the permit
  route and gave telemetry its own amber/open-arrow style.
- The browser gallery initially shows 96 examples. Spanish/dark/identity and
  Portuguese/light/operations each show four; a Portuguese recovery SVG opened
  with its text exposed correctly by the browser.
- Compared 1512 previously tracked asset files with the pre-Security revision:
  Core/C4, UML2, BPMN, their previews and existing archives remain unchanged.
- Package preflight requires all 384 example assets before touching a previous
  archive. ZIP timestamps/permissions are fixed, text is normalized to LF and
  PNG bytes are preserved. The SHA-256 is written beside the archive.
  The package has 396 files: 393 module files, two supporting guides and the
  license. Independent builds produce identical bytes and each archived file
  matches its canonical source.

## Manual editor acceptance

CLI rendering and browser gallery checks do not replace interactive editor
acceptance. Use copies of the examples for this separate matrix.

| Check | Expected result | Desktop | Web |
| --- | --- | --- | --- |
| Open all examples | Editable native labels, shapes and connectors | Pending | Pending |
| Import XML library | One optional palette with 130 entries | Pending | Pending |
| Merge JSON configuration | Security panel appears; unrelated settings preserved | Pending | Pending |
| Drag representative shapes | Native vector badges, DFD outlines and AND/OR gates | Pending | Pending |
| Switch Diagram Language | EN/ES/PT/PT-BR library labels follow metadata | Pending | Pending |
| Bend/reconnect connectors | Arrowheads and dashes persist, terminals stay attached | Pending | Pending |
| Move trust containers | Child positions remain relative to the boundary | Pending | Pending |
| Edit protocol lifelines | Message terminals follow; captions can be repositioned | Pending | Pending |
| Save, close and reopen | Geometry, text and connection references persist | Pending | Pending |
| Reopen offline | No remote icon/font/stencil dependency | Pending | Not applicable |
| Optional-module regression | Core/C4, UML2 and BPMN remain independently usable | Pending | Pending |

No public release, remote CI result, security certification, protocol conformance
or complete Desktop/web acceptance is implied by this local drawing preview.

## Unified sample layout

Examples now reside under the root `samples/<language>/security/<scenario>/<theme>/`
folders. Manifests, galleries and standalone preview packages use the same relative
layout. Native diagram and preview content is preserved. Generator output is a
workspace containing `src` and `samples`; the original base installer is unchanged.
