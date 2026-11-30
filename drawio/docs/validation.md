# Validation

The [cross-module editor review of 2026-11-30](editor-review-2026-11-30.md)
records web catalog loading, XML library import, representative translations,
editing and web/Desktop exchange. Its scoped results do not close the broader
manual acceptance matrices.

Run `python scripts/validate.py` and `python -m unittest discover -s tests` from the Draw.io edition root (`drawio/` in this repository). The checks cover 185 compressed native library graphs, references, 315 translated objects, eight edges with waypoints, the two JSON palettes, 66 sample documents, identical XML counterparts, PNG signatures, SVG parseability, README links and the installer ZIP. They do not prove exact rendering or editor behavior. The included local preview renderer is approximate; use Draw.io Desktop CLI for authoritative exports. Manual checks are listed in [RELEASING.md](../../RELEASING.md).

## README preview readability

The 66 sample previews use compact layouts with larger native components and
labels. The sample libraries are unchanged. The layout script preserves cell IDs,
parent relationships, relationship endpoints, text and translations; only sample
geometry, routing and presentation styles change. Dark samples use brighter text
colors while preserving the component palette.

Draw.io Desktop 28.0.4 was used for the current PNG and SVG exports. PNG previews
are exported at 3× scale. SVG previews contain native vector shapes and SVG text,
without rasterized labels or `foreignObject` fallbacks. Explicit backgrounds
preserve light/dark contrast in hosted Markdown viewers.

To reproduce the previews, apply `scripts/layout_samples.py`, then run
`scripts/export_drawio.py --exe <Draw.io executable>`. Use Python with `-X utf8`
on Windows. Exporting requires Pillow (listed in `requirements-dev.txt`) and Arial
or DejaVu Sans for consistent explicit line wrapping. These are development-only
requirements. Both export formats use the same temporary plain-text copy of each
native diagram. The script validates every staged output before replacing the
repository images. `--language`, `--family`, `--sample` and `--theme` can limit a review export.
Samples use the catalog paths described in [the sample guide](../samples/README.md).
`--sample` accepts a scenario (both available themes) or a legacy dark slug.
Run `python scripts/build_sample_index.py` to rebuild the grouped language galleries.

The preview tests check all 66 PNG dimensions, vector-only SVG content, minimum
font sizes, bounded canvas widths, explicit backgrounds, matching editable XML,
and repeatable layouts that preserve diagram semantics. Browser review should
also check text bounds, overlapping labels, arrowheads and theme contrast at the
actual README column width. These checks do not replace the pending interactive
library-import and editing matrix.

The legacy approximate renderer is not the source of the README previews. Running
it over the samples would replace the authoritative exports; regenerate with the
Draw.io export script before committing any sample image changes.

## Gallery validation results — 2026-11-29

The gallery correction in commit `cc998f8` passed the following checks:

- Structural validation: `python -X utf8 scripts/validate.py` passed.
- Unit tests: `python -X utf8 -m unittest discover -s tests` passed all seven tests.
- All 66 PNG files passed image integrity checks; widths range from 2375 to
  3054 pixels. SVG canvas widths range from 818 to 1045 units.
- At an 830-pixel README column width, the smallest text in each SVG renders
  between 13.36 and 17.25 pixels.
- All 951 local README links resolved. Native diagram identities, labels,
  translations, parents and connection endpoints were preserved, and applying
  the layout script again produced identical files.
- Browser review covered all 22 examples in English, Spanish and Portuguese.
  The final text-bound and label-overlap checks reported no findings across
  the 66 previews; visual review also covered routing and theme contrast.

Browser review used local gallery pages. Live GitHub rendering was not verified
because the page returned an error during review. Interactive Desktop/web
library import, editing, language switching and offline acceptance remain
separate pending release checks in [RELEASING.md](../../RELEASING.md).

## Optional notation modules

The full unittest discovery also runs the optional module checks. See
[UML2 evidence](modules/uml2-validation.md),
[BPMN evidence](modules/bpmn-validation.md),
[Security evidence](modules/security-validation.md),
[Cloud evidence](modules/cloud-validation.md),
[AI evidence](modules/ai-validation.md),
[Data evidence](modules/data-validation.md),
[DevOps evidence](modules/devops-validation.md),
[Integration evidence](modules/integration-validation.md) and
[Observability evidence](modules/observability-validation.md) for their inventories, deterministic
generation, official export review, package checks and separate manual acceptance
matrices. The base validator above continues to check the preserved Core/C4 kit.

## Fixed sample theme regression

The catalog-wide theme tests cover all 642 DRAWIO files and identical XML
counterparts, including the expected light/dark backgrounds. Export preparation
must preserve the page color policy in every group and both themes. Existing
generator and layout repeatability tests prevent regeneration from losing it.

The correction changes only `adaptiveColors` on native diagram pages; shape
styles, labels, geometry and connections stay identical. SVG/PNG previews and
palette libraries remain unchanged. All six optional archives are rebuilt from
the corrected native sources.

Local verification on 2026-11-30: 69 tests passed. The reported Data ELT example
was reproduced in Draw.io Desktop with automatic dark appearance, then checked
with the correction in both light and dark editor appearances. Its dark and
light pages kept their respective palettes. A C4 dark example also retained its
colors in both editor appearances. This focused regression check does not close
the separate, full Desktop/web acceptance matrices.
