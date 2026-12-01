# MATIOS Network — Signature preview

**30 equipment shapes · 6 link types · 72 light/dark entries · 60 editable examples.**

Topology symbols, numbered front views and rack elevations share the MATIOS
Signature palette. All artwork consists of native editable Draw.io cells.
There are no embedded bitmaps, vendor logos, external fonts or runtime plugins.

[Offline gallery](gallery.html) · [Coverage](../../docs/modules/network-coverage.md) ·
[Validation and editor acceptance](../../docs/modules/network-validation.md)

## Install

Open [MATIOS_Network.xml](MATIOS_Network.xml) through **File → Open Library from →
Device**. Alternatively merge [MATIOS_Network_Configuration.json](MATIOS_Network_Configuration.json)
into **Extras → Configuration**, apply and restart. Preserve unrelated settings.
Choose one installation method to avoid duplicate libraries.

The full repository's `MATIOS_All_Modules_Configuration.json` includes Network as
panel fourteen. Existing profiles may retain an older palette selection: enable
MATIOS Network in More Shapes or append `matios-network` to the saved Preferences
`libraries` string, apply and restart. Changing `defaultLibraries` alone does not
replace a saved selection. The standalone package includes only Network.

## Choose the right representation

| View | Purpose | Connection targets |
| --- | --- | --- |
| Topology symbol | Readable logical/network architecture | Complete device group; small socket marks are decorative |
| Detailed front | Port mapping, patching and equipment inventory | Individual numbered native port cells |
| Rack elevation | Placement in 12U, 24U or 42U racks | Equipment groups and their compact port cells |

The switch front variants contain 24 or 48 copper ports plus four S1–S4 uplinks.
Patch panels have exactly 24 or 48 copper ports. The fiber panel has twelve
duplex positions, each with independent A and B endpoints. Router/firewall fronts
have eight generic interfaces. PDU has eight outlets plus IN; UPS has two shown
power outlets. These are fictional generic layouts, not manufacturer models.

Uplink media and capacity depend on the selected transceiver. The example fiber
links assume suitable fiber transceivers; the drawing does not assign speeds,
transceiver compatibility, PoE budgets or electrical ratings.

## Edit and connect

1. Insert the light or dark variant matching your diagram. Set the destination
   page's Adaptive Colors to None to preserve authored colors.
2. Select a label or port inside its group to edit it. Port metadata is available
   as shape data (`networkRole`, `portKind`, `portNumber`). Numeric port labels
   are shared across languages; equipment captions include EN/ES/PT/PT-BR metadata.
3. Connect a cable endpoint to a numbered port. The port-to-port example attaches
   to actual port IDs, so moving the equipment retains those attachments.
4. Bend connectors using their native waypoints. Copper, fiber and power are
   solid; wireless, logical VLAN and management relationships use distinct dashes.
   Physical links have no direction arrows by default. A logical line does not
   imply an additional physical cable.
5. Move the outer device group to preserve its parts. Decorative chassis, rails,
   sockets in topology symbols and labels are not connection targets.

## Rack placement

U1 is at the bottom. Rack examples contain equipment as actual children of the
rack group. A 1U item uses 96 canvas units vertically; UPS uses 192 (2U). Equipment
starts at x=80 inside the rack. To place an item of height `h` rack units with
its bottom at U`b` in an `N`U rack, use y=`84 + (N - b - h + 1) * 96`.

The generator rejects overlap and out-of-range placements. The editor does not
execute that validator, snap automatically to U positions or track occupancy.
After dragging, reparenting or resizing equipment, check placement and occupied
units yourself. Examples demonstrate containment; interactive drag/drop acceptance
is tracked separately. Do not proportionally resize a rack if you want to retain
the supplied U scale.

A real rack unit is 1.75 inches (44.45 mm), but this canvas is schematic and is
not a physical installation drawing. Width, depth, airflow, load, cable bend radii,
power and mounting compatibility must come from the actual equipment specification.

Detailed fronts use 18 px port labels. Compact rack fronts use 12 px port numbers
to fit dense 48-port equipment; open the SVG at full size or zoom in Draw.io.
Other labels are 18 px or larger. PNG previews are exported at 3× resolution;
SVG remains vector at any zoom. Tall rack cards scroll in the gallery.

## Examples

[English](../../samples/en/network/README.md) ·
[Español](../../samples/es/network/README.md) ·
[Português](../../samples/pt/network/README.md).

Ten scenarios cover office and campus networks, Wi-Fi management, all topology
symbols and link styles, copper fronts, fiber/edge fronts, actual port patching,
and 12U/24U/42U elevations. Each has light/dark themes and DRAWIO, identical XML,
official Draw.io SVG and high-density PNG outputs. The wireless example assumes
a Wi-Fi-capable camera; IP cameras can also use wired Ethernet.

## Rebuild from the full repository

```text
python scripts/build_network.py
python scripts/build_all_modules_config.py
python scripts/build_sample_index.py
python scripts/export_network.py --exe <drawio-executable>
python scripts/package_network.py
python -m unittest discover -s tests -p test_network.py
```

The generator reuses the existing native Signature drawing helpers at build time.
The generated library, examples and offline gallery are self-contained. Desktop
and web interaction still require the owner acceptance checks in the validation guide.

## References

- [Draw.io rack diagrams](https://www.drawio.com/docs/diagram-types/rack-diagrams/)
- [Draw.io network diagrams](https://www.drawio.com/docs/diagram-types/network-diagrams/)
- [Draw.io connectors](https://www.drawio.com/docs/manual/connectors/)
- [Hammond rack FAQ: rack units](https://www.hammfg.com/dci/faq)

All Network equipment illustrations are original MATIOS drawings, distributed
under the repository [license](../../LICENSE). No third-party marks are added.
