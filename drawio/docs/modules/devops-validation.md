# DevOps validation

Run development commands from the Draw.io edition directory (`drawio/` in the repository).

Scope: 61 shapes, 13 connectors, 148 entries and 96 examples across four views.

## Reproduce

```sh
python scripts/build_devops.py
python scripts/build_devops.py --export "<Draw.io executable>"
python scripts/package_devops.py
python -X utf8 scripts/validate.py
python -X utf8 -m unittest discover -s tests
```

Nine DevOps tests cover translated palettes and IDs, the full example matrix,
all vocabulary kinds exercised, semantic endpoints, native containment,
untrusted execution boundaries, attestation checks, GitOps pull/observation,
canary traffic weights, blue-green control, immutable promotion, saved-plan
approval and expand/contract ordering. They also verify deterministic generation,
native SVG text, high-density PNG, gallery links and independent archive integrity.

The shared catalog and theme tests include DevOps. Every native example retains
`adaptiveColors="none"` in both themes and export preparation.

## Rendering and local evidence

Exports use Draw.io Desktop 28.0.4. SVG retains vector geometry, text and explicit
backgrounds; PNG uses 3× scale with DPI consistency checks. No external glyph,
stencil or font downloads are needed by the delivered diagrams. Text is at least
18 canvas units. Results are staged and validated before image replacement.

Local verification on 2026-11-30:

- 78/78 repository tests passed, including all nine DevOps checks.
- 96 official SVG/PNG pairs passed structure, label and background checks.
  PNG dimensions are 3002 pixels wide and 4088–5558 pixels high.
- Six language/theme contact sheets and eight palette sheets were reviewed,
  covering all 96 examples and 148 entries. GitOps opposing observations use
  separate lanes; blue-green and canary keep traffic and control distinct.
- 9623 local documentation/gallery links resolve. All 60 filter combinations
  passed isolated JavaScript checks; this is not browser-rendering acceptance.
- 2958 existing graphical assets and archives retained their SHA-256 values.
  The original Core/C4 installer consistency check passed without rebuilding it.
- The independent 396-file ZIP passed integrity, byte-for-byte reproducibility
  and missing-asset preflight checks. Its SHA-256 is supplied beside the archive.

Use explicit UTF-8 for the full repository validator on Windows: its legacy
base checks otherwise inherit the process locale. Browser rendering was not
verified in the internal browser because it blocks local `file:` navigation.

## Separate interactive acceptance

| Check | Expected result | Desktop | Web |
| --- | --- | --- | --- |
| Import optional XML/configuration | DevOps palette alongside existing panels | Pending | Pending |
| Open examples | Native text, cards and edges remain editable | Pending | Pending |
| Change editor appearance | Light/dark diagram palette stays authored | Pending | Pending |
| Move scope containers | Children move with their parent | Pending | Pending |
| Bend/reconnect edges | Semantic endpoints and waypoints survive | Pending | Pending |
| Switch library language | EN/ES/PT/PT-BR metadata follows selection | Pending | Pending |
| Save and reopen | Native geometry, themes and connections persist | Pending | Pending |
| Open offline | No external glyph downloads | Pending | Not applicable |
| Regression | Other optional palettes stay independent | Pending | Pending |

CLI exports and visual review do not establish the full interactive matrix or
remote CI acceptance. This module performs no actual pipeline or deployment.
