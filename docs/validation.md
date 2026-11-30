# Validation

Run `python scripts/validate.py` and `python -m unittest discover -s tests` from the repository root. The checks cover 185 compressed native library graphs, references, 315 translated objects, eight edges with waypoints, the two JSON palettes, 66 sample documents, identical XML counterparts, PNG signatures, SVG parseability, README links and the installer ZIP. They do not prove exact rendering or editor behavior. The included local preview renderer is approximate; use Draw.io Desktop CLI for authoritative exports. Manual checks are listed in [RELEASING.md](../RELEASING.md).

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
repository images. `--language` and `--sample` can limit a review export.

The preview tests check all 66 PNG dimensions, vector-only SVG content, minimum
font sizes, bounded canvas widths, explicit backgrounds, matching editable XML,
and repeatable layouts that preserve diagram semantics. Browser review should
also check text bounds, overlapping labels, arrowheads and theme contrast at the
actual README column width. These checks do not replace the pending interactive
library-import and editing matrix.

The legacy approximate renderer is not the source of the README previews. Running
it over the samples would replace the authoritative exports; regenerate with the
Draw.io export script before committing any sample image changes.
