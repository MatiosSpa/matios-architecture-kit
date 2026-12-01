# MATIOS Icons validation

## Reproducible local checks

Run `python -m unittest discover -s tests` and `python scripts/validate.py` from
the repository root. Icon tests validate source hashes, SVG safety, native graph
references, IDs, language metadata, all four variants, category membership,
embedded artwork, generated output consistency and deterministic packaging.

`python scripts/export_icons.py --exe <drawio-executable>` exports the 42 sample
diagrams through Draw.io Desktop. PNG uses scale 3; SVG permits only embedded SVG
images, not raster screenshots, remote artwork, scripts or foreignObject labels.
The legacy exporter retains its stricter check for modules with no SVG glyphs.

The standalone package includes the source and generated libraries, category
libraries, offline gallery, source artwork, licenses, provenance, all examples,
module documentation and root MIT license. It excludes caches and private state.

## Manual acceptance remains separate

No claim of complete interactive acceptance is made for this new module. The
prior confirmation of eleven MATIOS panels applies to the earlier configuration.
The owner can record these checks for Desktop and web:

1. Import the complete Icons XML and one category XML separately; inspect counts.
2. Merge the Icons configuration, restart, and enable the new category panel.
   Test upgrading a profile with the original eleven palettes without resetting
   unrelated Preferences. Record the editor version and installation method.
3. Insert an icon-only mark, a concept and a format glyph. Scale them up and
   confirm vector sharpness. Insert a framed variant, edit its label and move
   the group; verify child positions remain relative to the frame.
4. Test label metadata in EN, ES and PT/PT-BR; open localized samples and both
   themes. Confirm page Adaptive Colors → None preserves authored colors.
5. Open the composition sample, bend/reconnect native edges, save, close and
   reopen. Verify glyphs persist without access to the original SVG files.
6. Review logo identification, legibility, source notices and distribution scope
   before making a public release or expanding the JGraph proposal.

CLI exports, structural checks and gallery browser checks do not substitute for
these user-driven editing and installation checks.
