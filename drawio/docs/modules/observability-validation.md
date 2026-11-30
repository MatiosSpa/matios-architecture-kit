# Observability validation

Run development commands from the Draw.io edition directory (`drawio/` in the repository).

Scope: 68 shapes, 13 connectors, 162 entries and 96 examples across four views.

## Reproduce

```sh
python scripts/build_observability.py
python scripts/build_observability.py --export "<Draw.io executable>"
python scripts/package_observability.py
python -X utf8 scripts/validate.py
python -X utf8 -m unittest discover -s tests
```

Twelve Observability checks cover translations, IDs, deterministic generation,
native containment, semantic endpoints, vocabulary use and the complete matrix.
Semantic regressions distinguish population/correlation, authorized ingest and
query, bounded sampling/retries, SLO denominators/window logic, notification versus
action authority, isolated recovery and verified expiry. Export checks verify
SVG text/backgrounds and PNG density. Archive checks cover reproducibility and
missing-asset preservation. Shared theme/catalog tests include the tenth group.

## Rendering and local evidence

Exports use Draw.io Desktop 28.0.4, native vector SVG and PNG at 3× scale.
Text is at least 18 canvas units. Fixed page colors remain independent of editor
appearance; diagrams require no downloaded glyphs or font icons.

Local verification on 2026-11-30:

- 101/101 repository tests passed, including all twelve Observability checks.
- 96 official SVG/PNG pairs passed structure, label and background checks.
  PNG dimensions are 3002 pixels wide and 5078–5558 pixels high.
- Six language/theme contact sheets, eight palette sheets and two native-scope
  sheets were reviewed, covering all 96 examples and 162 entries.
- 12022 local documentation/gallery links resolve. All 60 filter combinations
  passed isolated JavaScript checks; browser rendering remains unverified.
- 3730 preexisting graphical assets and archives retained their SHA-256 values.
  Original Core/C4 installer consistency checks passed without rebuilding it.
- The independent 396-file ZIP passed integrity, byte-for-byte reproducibility
  and missing-asset preflight checks. Its SHA-256 is supplied beside the archive.

Use explicit UTF-8 for the full repository validator on Windows: its legacy
base checks otherwise inherit the process locale. Local rendering and checks
do not establish the separate interactive acceptance matrix below.

## Separate interactive acceptance

| Check | Expected result | Desktop | Web |
| --- | --- | --- | --- |
| Import XML/configuration | Independent optional Observability palette | Pending | Pending |
| Open examples | Editable native cards, text, scopes and edges | Pending | Pending |
| Change editor appearance | Authored light/dark colors stay fixed | Pending | Pending |
| Move scopes | Native children move with their container | Pending | Pending |
| Bend/reconnect arrows | Semantic endpoints and waypoints persist | Pending | Pending |
| Switch language | EN/ES/PT/PT-BR library labels follow selection | Pending | Pending |
| Save and reopen | Geometry, themes and connections survive | Pending | Pending |
| Open offline | No external glyph download | Pending | Not applicable |
| Regression | Existing optional palettes remain independent | Pending | Pending |

CLI export, image review and isolated JavaScript checks do not establish full
interactive Desktop/web or remote CI acceptance. No live telemetry was collected
and no alert, remediation or recovery action was executed.
