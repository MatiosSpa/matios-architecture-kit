# MATIOS Security

An optional **security drawing library** in the **MATIOS Signature** style:
layered vector badges, responsibility colors, clear typography and light/dark
surfaces. Native shapes express threats, identities, policies, trust boundaries
and operational evidence. This module is independent of the Matios.Security
NuGet package.

**[Open the offline gallery](gallery.html)** · [English examples](../../samples/en/security/README.md) ·
[Spanish examples](../../samples/es/security/README.md) · [Portuguese examples](../../samples/pt/security/README.md)

## Included

- **130 palette entries**: 55 shape kinds and ten connectors in two themes.
- **Four views**: threats, identity, Zero Trust and operations.
- **16 scenarios / 96 editable examples** in EN/ES/PT and light/dark.
- Each example has matching DRAWIO/XML, vector-only SVG and official 3× PNG.
- Native trust containers, DFD symbols, AND/OR attack-tree gates, protocol
  lifelines, identity/control/data relationships and bendable connectors.

See the [palette inventory](CATALOG.md), [coverage guide and primary sources](../../docs/modules/security-coverage.md),
and [validation evidence](../../docs/modules/security-validation.md).

## Preview

[![Zero Trust in MATIOS Signature](../../samples/en/security/zero-trust/dark/architecture.svg)](../../samples/en/security/zero-trust/dark/architecture.svg)

[![OAuth code with PKCE](../../samples/en/security/authorization-code/light/architecture.svg)](../../samples/en/security/authorization-code/light/architecture.svg)

Click a preview for its full vector size. The offline gallery filters language,
theme and view; SVG stays sharp when enlarged. PNG is available for raster-only
applications. Open DRAWIO to edit a diagram.

## Install the optional palette

1. In Draw.io Desktop or diagrams.net, use **File → Open Library from → Device**
   and select `MATIOS_Security.xml` from this directory.
2. Drag a light/dark entry onto a diagram. Searchable palette titles include
   EN/ES/PT labels. Shape labels contain native translation metadata, with English
   fallback and `en`, `es`, `pt`, `pt-br` alternatives.
3. In editors supporting it, use **Extras → Diagram Language** to switch library
   labels. The example folders contain separately localized documents.

The optional `MATIOS_Security_Configuration.json` defines one `matios-security`
panel. Back up existing editor configuration and merge its library entry before
applying it through **Extras → Configuration**. Applying the file as a replacement
can remove unrelated settings. XML palette import is the simplest installation.
Neither option requires UML2/BPMN installation. The original Core/C4 installer
and root configuration remain separate.

## Open and edit

Use **File → Open from → Device**, then select an `architecture.drawio` in the
sample folders. The matching XML file is the same diagram, not a palette or
executable security policy. SVG/PNG files are previews.

Select a child label inside a shape to edit its text. Connect to the semantic
shape rather than its decorative badge. Drag a connector segment or use Add
Waypoint to bend it; endpoints remain native references. Trust containers move
their children together. Reposition waypoints after major layout changes.
Protocol arrows attach to lifelines, while message captions are independent
editable text; select them together or adjust captions when moving lifelines.

Data-flow arrows describe transfers; they do not confer trust. In review-step
examples, dashed purple arrows show the order of the review, not credential or
key distribution. AND/OR trees are qualitative. Controls represent design
intentions until tested against a real implementation.

## Scenarios

| Threats | Identity | Zero Trust | Operations |
| --- | --- | --- | --- |
| Data and trust boundaries | Joiner/mover/leaver | PE/PA/PEP and signals | Detection and triage |
| STRIDE review | OAuth code + PKCE | Service identity + mTLS | Incident response |
| Attack tree | Passkey authentication | Layered segmentation | Recovery assurance |
| Risk treatment | Contextual authorization | Secret rotation | Software supply chain |

## Rebuild

Install the repository development requirements. From the Draw.io edition root (`drawio/` in this repository):

```sh
python -X utf8 scripts/build_security.py
python -X utf8 scripts/build_security.py --export "<Draw.io executable>"
python -X utf8 scripts/package_security.py
python -X utf8 -m unittest discover -s tests
```

`--language`, `--theme` and `--sample` limit image export; native generation always
rebuilds the whole collection. The official exporter validates each batch before
replacing images, including the Signature mark scale/crop check. Do not manually
edit generated previews. The standalone archive contains the module, coverage,
validation and license. Rebuilding requires the repository; using the diagrams
requires no external icon assets or module runtime.

## Scope and acceptance

This is a vendor-neutral drawing vocabulary informed by NIST, OWASP, IETF and W3C
references, not an official notation or a compliance certification. It provides
no runtime controls, scanner, numerical risk score or executable protocol stack.
Examples are fictional and contain no credentials. Interactive Desktop/web
acceptance is tracked separately from structural checks and CLI export evidence.
