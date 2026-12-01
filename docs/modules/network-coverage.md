# MATIOS Network coverage

30 device shapes and six native link types, each in light and dark: **72 entries**.

| Category | Count | Included shapes |
| --- | ---: | --- |
| Topology | 12 | 24/48-port switch, PoE access switch, core switch, router, firewall, AP, wireless controller, WAN, workstation, IP phone, IP camera |
| Detailed fronts | 7 | 24/48 copper + four uplink switches, 24/48-port patch panels, twelve-position duplex fiber panel, eight-interface router and firewall |
| Rack | 11 | 12U/24U/42U shells, 24/48-port rack switches and patch panels, cable manager, eight-outlet PDU, 1U blank panel, 2U UPS |
| Links | 6 | Copper, fiber, wireless, logical VLAN trunk, management and power |

The topology symbols communicate device roles. Their abbreviated sockets are
decorations. Detailed fronts and compact rack devices have individual native
connection targets. Ports, labels, equipment and rack shells remain editable;
there are no raster/image cells in Network.

## Examples

| Scenario | Demonstrates |
| --- | --- |
| Office network | WAN, routing, firewall, access and endpoints |
| Campus network | Core/distribution, fiber and a separate logical VLAN view |
| Wireless access | Ethernet/PoE, Wi-Fi associations and management |
| Topology collection | All twelve topology symbols and all six connector styles |
| Copper fronts | Both port counts for switches and patch panels |
| Fiber and edge | Twelve duplex positions and generic router/firewall interfaces |
| Port-to-port patching | Five actual copper-port attachments and an uplink |
| 12U rack | Office equipment, organizer, blank, PDU and UPS |
| 24U rack | Dense 48-port equipment and power devices |
| 42U rack | Mixed equipment with explicit, nonoverlapping U placement |

Ten scenarios × EN/ES/PT × light/dark = **60 examples**, each delivered as
DRAWIO/XML/SVG/PNG. [Gallery](../../src/Matios.Architecture.Kit.Network/gallery.html)
and [usage guide](../../src/Matios.Architecture.Kit.Network/README.md).

The equipment is generic, not a catalog of vendor models. No performance,
electrical, rack-fit or standards-compliance certification is implied. Native
rack containment is provided; automatic rack occupancy enforcement in the editor
and connection validation against real equipment specifications are outside scope.
