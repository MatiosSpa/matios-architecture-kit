# MATIOS Icons — Signature preview

**533 distinct icons**, organized into **14 categories**: 287 technology marks,
141 technical concepts and 105 file/format glyphs. Four variants per identity
(icon-only/framed, light/dark) produce **2,132 library entries**.

[Offline searchable gallery](gallery.html) · [Inventory](CATALOG.md) ·
[Sources and notices](THIRD_PARTY_NOTICES.md) ·
[Coverage](../../docs/modules/icons-coverage.md) ·
[Validation](../../docs/modules/icons-validation.md)

## Third-party logos and trademarks

All rights to the included logos, trade names and trademarks belong to their respective owners. MATIOS does not claim ownership of them. They are included solely to identify the represented technologies, without implying affiliation, sponsorship or endorsement by their owners. The MATIOS license does not grant rights to these trademarks.

[English · Español · Português](THIRD_PARTY_NOTICES.md#trademark-notices--enespt)

## Install

1. Open `MATIOS_Icons.xml` with **File → Open Library from → Device** for the
   complete flat icon library. Alternatively import a smaller category XML from
   the `libraries` folder.
2. For a category-organized panel, merge `MATIOS_Icons_Configuration.json` into
   **Extras → Configuration**, preserving unrelated settings. Apply and restart.
   Select **MATIOS Icons** in More Shapes if saved Preferences hide the new panel.
3. The full repository's root `MATIOS_All_Modules_Configuration.json`
   includes Icons as the twelfth MATIOS panel. If previously configured, append
   `matios-icons` to the saved Preferences `libraries` list or enable it in
   More Shapes. The historical eleven-panel acceptance does not cover this new panel.
4. Choose one installation path to avoid duplicate palettes. XML import alone
   does not enable the JSON's `translateDiagrams` setting.

## Find and compose

Search the gallery by product, extension, English, Spanish or Portuguese label.
Filter by category and family, choose a theme and switch between icon-only and
Signature frame previews. Download an SVG, a category XML or the complete XML.
The gallery works from disk, including search, pagination and language changes.

- **Icon-only:** an independent 80×80 SVG image object, ready to scale or place
  inside another component. Technology marks retain a neutral contrast plate.
- **Signature frame:** a 200×150 native Draw.io group with independent glyph,
  editable label, frame and accent. Move the group, edit its label, or ungroup it.
  Remove the label child when a caption is unnecessary.
- **Editability:** SVG internal paths are not individually editable Draw.io
  vertices. Edit their SVG source separately; group frames, labels and native
  connectors remain editable in Draw.io. Technology marks keep their own colors.
- **Themes:** samples save `adaptiveColors="none"`. For imported entries, use
  Adaptive Colors → None on the destination page to preserve authored colors.
- **Languages:** label metadata includes EN/ES/PT/PT-BR. User-written text is not
  translated automatically. Product names remain recognizable across languages.

## Examples

[English](../../samples/en/icons/README.md) ·
[Español](../../samples/es/icons/README.md) ·
[Português](../../samples/pt/icons/README.md)

Seven scenarios × three languages × two themes = **42 editable examples**.
Six toolbox boards demonstrate representative technologies and file formats;
the composition example connects independent groups with bendable native edges.
Every example has matching DRAWIO/XML, vector SVG and PNG exported at 3× scale.
Boards illustrate icon use, not recommended or deployed technology stacks.

## Rebuild

The committed `catalog.json` and `sources` are sufficient for an offline build:

```text
python scripts/build_icons.py
python scripts/build_all_modules_config.py
python scripts/export_icons.py --exe <drawio-executable>
python scripts/package_icons.py
```

Run these commands from the repository root. `scripts/import_icons.py` is only
for deliberate source refreshes: it requires unpacked, pinned Devicon and Lucide
package folders and never downloads or installs software itself. Retain upstream
notices and review the selected artwork before changing source versions.
