# MATIOS Blocks — Signature preview

**16 reusable blocks · 32 light/dark entries · 48 editable examples.**
Blocks combine independent icons with native fields, frames and workspaces.
They complement Core/C4 and the technical modules with richer composition and
review structures, rather than adding another generic service or database symbol.

[Browse examples and inventory](gallery.html) ·
[Coverage](../../docs/modules/blocks-coverage.md) ·
[Validation](../../docs/modules/blocks-validation.md) ·
[Third-party notices — EN/ES/PT](THIRD_PARTY_NOTICES.md)

## Install

Open [MATIOS_Blocks.xml](MATIOS_Blocks.xml) using **File → Open Library from →
Device**. Alternatively merge [MATIOS_Blocks_Configuration.json](MATIOS_Blocks_Configuration.json)
into **Extras → Configuration**, apply and restart. Preserve unrelated settings.
Enable **MATIOS Blocks** in More Shapes, or append `matios-blocks` to the saved
Preferences `libraries` string when a previous palette selection hides it.

The repository's `MATIOS_All_Modules_Configuration.json` includes Blocks as
panel thirteen. The standalone package contains only this module. Choose XML
or JSON installation to avoid duplicate libraries. No plugin or Icons panel
installation is required: vector artwork is embedded in each block.

## Use and edit

1. Drag a block into a diagram with the matching light/dark palette. Set the
   destination page's Adaptive Colors to None to preserve authored colors.
2. Select a field inside its group and edit the text. Captions and values are
   separate objects. The library supplies translated EN/ES/PT/PT-BR labels;
   sample files contain the chosen language. User-entered text is not translated.
3. Select the embedded image to replace the technology icon. The default stack
   uses the accurately named historical .NET Core mark, PostgreSQL and Docker.
   Change names and images together. Their SVG paths are not native Draw.io cells.
4. Move the outer group to keep its fields and decorations together. Decorative
   cells cannot be connection targets; native connections attach to the group.
5. Drop shapes inside a workspace lane. The examples show real parent/child
   relationships. Lanes are non-collapsible native containers; moving a lane
   moves its contents. Increasing a workspace's size does not automatically
   redistribute lanes or reflow contents: adjust the lane sizes and positions.
6. A checklist is editable diagram content. Change its empty squares and status
   text explicitly; it does not execute checks or toggle application state.

Cards resize as groups; inspect text after substantial resizing. Workspaces
retain child sizes. Labels, frames, checkboxes, lane boundaries and example
connectors remain native and editable. Nothing executes workflows or measures
the values shown in a metric card.

## Included blocks

| Category | Blocks |
| --- | --- |
| Profiles and contracts | Technology profile, service contract, data product, event contract, agent boundaries, external dependency |
| Composition workspaces | Platform workspace, environment comparison, delivery board |
| Decisions and review | Architecture decision, risk assessment, assumption to validate, review checklist, measurement card |
| Presentation and technology | Diagram context header, technology stack strip |

Examples: [English](../../samples/en/blocks/README.md) ·
[Español](../../samples/es/blocks/README.md) ·
[Português](../../samples/pt/blocks/README.md).

Eight scenarios × three languages × two themes. Every example includes matching
DRAWIO/XML plus official Draw.io SVG and 3× PNG exports. These examples demonstrate
block composition and editable fields; they are not executable deployments.

## Third-party logos and trademarks

All rights to the included logos, trade names and trademarks belong to their respective owners. MATIOS does not claim ownership of them. They are included solely to identify the represented technologies, without implying affiliation, sponsorship or endorsement by their owners. The MATIOS license does not grant rights to these trademarks.

The notices file and gallery provide this notice in English, Spanish and Portuguese.

## Rebuild from the full repository

```text
python scripts/build_blocks.py
python scripts/build_all_modules_config.py
python scripts/export_blocks.py --exe <drawio-executable>
python scripts/package_blocks.py
python -m unittest discover -s tests -p test_blocks.py
```

The generator reuses vendored Icons artwork at build time. The generated library,
configuration, examples and offline gallery are self-contained in the standalone
distribution. Interactive Desktop/web acceptance remains separate from CLI export
and automated checks.
