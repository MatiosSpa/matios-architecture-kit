# Integration validation

Run development commands from the Draw.io edition directory (`drawio/` in the repository).

Scope: 74 shapes, 15 connectors, 178 entries and 96 examples across four views.

## Reproduce

```sh
python scripts/build_integration.py
python scripts/build_integration.py --export "<Draw.io executable>"
python scripts/package_integration.py
python -X utf8 scripts/validate.py
python -X utf8 -m unittest discover -s tests
```

Eleven Integration tests cover translated palettes and stable IDs, the full
example matrix, all vocabulary kinds exercised, valid semantic endpoints and
native containment. Semantic checks cover webhook verification before acceptance,
fan-out versus competing consumers, local outbox/inbox atomicity, failure/replay
paths, saga compensation, payload access and bounded circuit probes.

The suite also checks deterministic generation, matching DRAWIO/XML, fixed
sample themes, native SVG labels, high-density PNG, gallery links and reproducible
archive integrity with a missing-asset preflight guard. Shared catalog and theme
tests include Integration and preserve `adaptiveColors="none"` on every page.

## Rendering and local evidence

Official exports use Draw.io Desktop 28.0.4. SVG retains native vector geometry,
text and explicit backgrounds; PNG uses 3× scale with mixed-DPI consistency
checks. No external icon or font download is required. Text is at least 18 canvas
units. Outputs are staged and validated before replacing delivered previews.

Local verification on 2026-11-30:

- 89/89 repository tests passed, including all eleven Integration checks.
- 96 official SVG/PNG pairs passed structure, label and background checks.
  PNG dimensions are 3002 pixels wide and 4088–5558 pixels high.
- Six language/theme contact sheets and eight palette sheets were reviewed,
  covering all 96 examples and 178 entries. Two additional sheets verify the
  six scope kinds at their native dimensions in both themes.
- 10820 local documentation/gallery links resolve. All 60 filter combinations
  passed isolated JavaScript checks; browser rendering remains unverified.
- 3344 existing graphical assets and archives retained their SHA-256 values.
  The original Core/C4 installer checks passed without rebuilding it.
- The independent 396-file ZIP passed integrity, byte-for-byte reproducibility
  and missing-asset preflight checks. Its SHA-256 is supplied beside the archive.

Use explicit UTF-8 for the full repository validator on Windows: its legacy
base checks otherwise inherit the process locale. The internal browser blocks
local `file:` navigation; no interactive browser acceptance is claimed.

## Separate interactive acceptance

| Check | Expected result | Desktop | Web |
| --- | --- | --- | --- |
| Import XML/configuration | Optional Integration palette beside existing panels | Pending | Pending |
| Open examples | Native text, cards and connectors remain editable | Pending | Pending |
| Change editor appearance | Authored light/dark palette stays fixed | Pending | Pending |
| Move scope containers | Native children move with their parent | Pending | Pending |
| Bend/reconnect arrows | Semantic endpoints and editable waypoints persist | Pending | Pending |
| Switch library language | EN/ES/PT/PT-BR labels follow editor selection | Pending | Pending |
| Save and reopen | Themes, geometry and connections survive | Pending | Pending |
| Open offline | No external glyph downloads | Pending | Not applicable |
| Regression | Other optional palettes stay independent | Pending | Pending |

CLI exports, image review and isolated JavaScript checks do not establish the
full interactive matrix or remote CI acceptance. This module performs no actual
message delivery, integration execution or deployment.
