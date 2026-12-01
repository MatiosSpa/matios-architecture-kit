# MATIOS Blocks validation

## Automated checks

`python -m unittest discover -s tests -p test_blocks.py` checks native graph IDs,
references, translated library fields, non-connectable ornaments, child bounds,
workspace containment, example coverage, editable edge endpoints, embedded SVG
safety, source hashes, deterministic regeneration and standalone package closure.
The normal combined-configuration and sample-catalog tests include this module.

`python scripts/export_blocks.py --exe <drawio-executable>` renders examples
through the official Draw.io CLI. PNG is exported at 3×; SVG retains native
geometry and embedded vector icons. Offline gallery checks cover language/theme
selection, category filters, search, empty results and mobile width.

## Owner acceptance on Desktop and web

The previous owner confirmation of eleven panels does not cover Icons or Blocks.
Keep this checklist separate from automatic validation and CLI rendering:

1. Import the XML or merge the JSON, restart, and enable `matios-blocks` in saved
   Preferences if necessary. Record editor version and installation method.
2. Insert a card and edit a key, a value and its title independently. Replace the
   SVG icon, update its caption, then move and resize the complete group.
3. Insert each workspace, drop an existing Core/C4 component into a lane, move
   the lane and the complete workspace, and check real containment. Resize lanes
   deliberately; no automatic layout redistribution is promised.
4. Open the service/event example, bend/reconnect its arrow and confirm ornament
   cells are not offered as meaningful endpoints. Edit the checklist manually.
5. Test all three languages, PT-BR metadata and both fixed themes; save, close
   and reopen. Verify embedded icons remain visible without external source files.
6. Review marks and source notices before any public distribution. No publication
   or change to the earlier JGraph proposal is implied by this local delivery.

No interactive acceptance is claimed until the owner records actual results.
