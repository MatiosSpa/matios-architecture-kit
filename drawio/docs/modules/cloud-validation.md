# Cloud validation

Run development commands from the Draw.io edition directory (`drawio/` in the repository).

Scope: the independent MATIOS Cloud preview with 126 palette entries, 53 shape
kinds, ten connector kinds and 96 localized examples across four views.

## Reproduction

Run from the Draw.io edition root (`drawio/` in this repository):

```sh
python scripts/build_cloud.py
python scripts/build_cloud.py --export "<Draw.io executable>"
python scripts/package_cloud.py
python scripts/validate.py
python -m unittest discover -s tests
```

The nine Cloud tests check palette/configuration equality, stable IDs,
translations, complete scenario/theme/language coverage, semantic connection
endpoints, child containment, source regeneration, vector label preservation,
PNG scale, manifest paths, gallery links and independent archive reproducibility.
Behavioral graph checks distinguish a single writer from replicas, queue redrive
from successful processing, autoscaling from user requests, and recovery from
ordinary replication. The archive tests verify internal documentation links.

## Rendering

Draw.io Desktop 28.0.4 produces authoritative SVG and PNG. SVG contains native
vector shapes and text, with an explicit light/dark background. PNG is exported
at 3× scale with a DPI consistency check. Labels use at least 18 canvas units.
The exporter validates staged outputs before replacing repository previews.
Library badges use embedded vector stencils rather than external icons or fonts.

## Local evidence

- Nine Cloud checks pass locally; full repository discovery covers 49 tests.
- All 96 official SVG and PNG pairs passed native-label, vector-content,
  background and scale checks. PNG width is 3002 pixels, with heights from
  4718 to 6008 pixels.
- Reviewed the six language/theme contact sheets, the 126 palette entries in
  light/dark sheets and the Spanish multi-zone architecture at full resolution.
- Verified 1800 pre-existing diagram, image, palette and archive files are
  byte-for-byte unchanged. Cloud is the fifth real sample group per language.
- Checked 5996 repository Markdown/HTML local links, including Cloud gallery
  targets. Archive checks verify its documentation and previews resolve internally.
- The independent archive contains 396 files with deterministic metadata and a
  SHA-256 sidecar. It includes the library, configuration, manifest, gallery,
  catalog, README, 96 DRAWIO/XML/SVG/PNG sets, language indexes, guides and license.

No remote CI or interactive editor acceptance is inferred from these checks.

## Manual editor acceptance

| Check | Expected result | Desktop | Web |
| --- | --- | --- | --- |
| Import XML palette | One optional Cloud palette with 126 entries | Pending | Pending |
| Merge JSON configuration | Cloud panel appears without replacing other panels | Pending | Pending |
| Open examples | Labels, shapes and connections remain editable | Pending | Pending |
| Move nested regions/zones | Native children move with their container | Pending | Pending |
| Bend and reconnect arrows | Waypoints and relationship markers persist | Pending | Pending |
| Switch library language | EN/ES/PT/PT-BR metadata follows the selected language | Pending | Pending |
| Save, close and reopen | Geometry, labels, containment and connections persist | Pending | Pending |
| Reopen offline | No external glyph, stencil or font download is needed | Pending | Not applicable |
| Other-module regression | Existing palettes remain independently usable | Pending | Pending |

This is a drawing preview, not proof of a production deployment's resilience,
security, recovery objectives or provider conformance.
