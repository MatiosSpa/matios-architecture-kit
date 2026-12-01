# MATIOS Network validation

## Automated and rendered evidence

`python -m unittest discover -s tests -p test_network.py` validates the complete
catalog, localized labels, native graph references, exact port counts, real
port attachments, rack containment, U numbering, placement bounds and collision
rejection, child geometry, label widths, complete example coverage, deterministic
regeneration and reproducible standalone packaging with closed navigation.
Combined-configuration and global sample/theme tests include Network.

`python scripts/export_network.py --exe <drawio-executable>` exports the 60 examples
through official Draw.io CLI at SVG/3× PNG. Strict SVG checks reject raster images,
scripts and foreign objects. The offline gallery is checked for EN/ES/PT and both
themes, category/search/empty states, local links and narrow-screen layout.

## Owner acceptance on Desktop and web

The earlier confirmation of eleven panels does not cover Icons, Blocks or Network.
CLI exports and automated graph checks do not replace interactive editor acceptance.

1. Import XML or merge JSON. Apply, restart and enable `matios-network` in saved
   Preferences if needed. Record editor version and installation method.
2. Insert topology symbols and detailed 24/48-port fronts. Select and edit labels
   and port numbers inside groups, then move and resize the whole device.
3. Open the port-to-port example. Move each device, reconnect to another numbered
   port, bend the link, save and reopen; confirm the attachment persists.
4. Insert a rack and 1U/2U equipment. Check child containment when dropping/moving,
   U1 at the bottom and U alignment. Check occupied units after changes: no editor
   collision detection or automatic packing is promised.
5. Test EN/ES/PT labels, PT-BR metadata, both fixed themes and zoomed SVG/PNG output.
6. Save, close and reopen in Desktop and web. Verify no external image dependency.

No interactive acceptance or publication is claimed by this local preview.
