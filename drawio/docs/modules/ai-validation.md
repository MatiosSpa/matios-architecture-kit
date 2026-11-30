# AI validation

Run development commands from the Draw.io edition directory (`drawio/` in the repository).

Scope: the independent MATIOS AI preview with 142 palette entries, 59 shape
kinds, 12 connector kinds and 96 localized examples across four views.

## Reproduction

Run from the Draw.io edition root (`drawio/` in this repository):

```sh
python scripts/build_ai.py
python scripts/build_ai.py --export "<Draw.io executable>"
python scripts/package_ai.py
python scripts/validate.py
python -m unittest discover -s tests
```

Nine AI tests verify library/configuration equality, unique IDs, translations,
complete scenario/language/theme coverage, all palette kinds in examples, valid
semantic endpoints, native child containment, deterministic source regeneration,
vector label preservation, PNG scale, manifest paths, gallery links and package
reproducibility. Scenario assertions check tenant authorization before context,
ingestion without answer generation, tool execution through policy or approval,
bounded agent loops, host/client containment and MCP primitive roles. Archive
checks cover internal documentation links and preservation on missing input.

## Rendering

Draw.io Desktop 28.0.4 supplies authoritative SVG and PNG. SVG preserves native
vector shapes and editable-source text with explicit light/dark backgrounds.
PNG exports use 3× scale and a DPI consistency check. Labels use at least 18
canvas units; badges are inline vector stencils with no external fonts or icons.
The exporter stages and checks every output before replacing previews.

## Local evidence

- Full repository discovery passes 58 tests, including all nine AI tests.
- All 96 official SVG/PNG pairs preserve source labels, vector content,
  background and export scale. PNG width is 3002 pixels; heights range from
  4088 to 7448 pixels.
- Visual review covers the six language/theme contact sheets, all 142 palette
  entries across six light/dark sheets, the MCP host view and the final
  lifecycle connector labels. Arrow routing avoids native scope headings.
- SHA-256 comparison preserves 2186 prior diagram, image, palette and archive
  files byte-for-byte. AI is the sixth real sample group per language.
- Repository Markdown/HTML checks resolve 7211 local links. Archive tests
  independently check that its gallery and documentation resolve internally.
- The independent archive contains 396 files with deterministic metadata and a
  SHA-256 sidecar: library, configuration, manifest, gallery, catalog, README,
  96 DRAWIO/XML/SVG/PNG sets, language indexes, guides and license.

## Manual editor acceptance

| Check | Expected result | Desktop | Web |
| --- | --- | --- | --- |
| Import XML palette | One optional AI library with 142 entries | Pending | Pending |
| Merge JSON configuration | AI panel appears alongside existing panels | Pending | Pending |
| Open examples | All labels, cards and connections remain editable | Pending | Pending |
| Move native scopes | Host/client and tenant children move with parents | Pending | Pending |
| Bend and reconnect arrows | Waypoints and relationship markers persist | Pending | Pending |
| Switch library language | EN/ES/PT/PT-BR metadata follows selection | Pending | Pending |
| Save, close and reopen | Geometry, labels, containment and edges persist | Pending | Pending |
| Reopen offline | No external glyph, stencil or font download | Pending | Not applicable |
| Other-module regression | Existing palettes remain independently usable | Pending | Pending |

Automated local checks do not establish remote CI success or interactive
acceptance. These diagrams do not execute inference, train models, implement
MCP or certify a deployed system's behavior. [Coverage and sources](ai-coverage.md)
define the technical scope and the explicit MCP revision pin.
