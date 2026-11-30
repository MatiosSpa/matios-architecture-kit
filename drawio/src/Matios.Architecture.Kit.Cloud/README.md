# MATIOS Cloud

A provider-neutral **cloud architecture drawing library** in the **MATIOS
Signature** style. Native vector badges, responsibility colors, editable nested
boundaries and flexible connectors describe placement, execution, data and
hybrid resilience in light and dark themes.

**[Offline gallery](gallery.html)** · [English examples](../../samples/en/cloud/README.md) ·
[Spanish examples](../../samples/es/cloud/README.md) · [Portuguese examples](../../samples/pt/cloud/README.md)

## Included

- **126 palette entries**: 53 shape kinds and ten connector kinds, each in two themes.
- **Four views**: foundations, compute, data and hybrid resilience.
- **16 scenarios / 96 editable examples** across EN/ES/PT and light/dark themes.
- Matching DRAWIO/XML, vector SVG and official 3× PNG for every example.
- Region, zone, account, network, subnet, cluster, on-premises and edge containers.
- Compute, serverless, storage, replication, private access, routing and recovery.

[![Multi-zone Cloud architecture](../../samples/en/cloud/multi-zone-web/dark/architecture.svg)](../../samples/en/cloud/multi-zone-web/dark/architecture.svg)

[![Hybrid connectivity](../../samples/en/cloud/hybrid-connectivity/light/architecture.svg)](../../samples/en/cloud/hybrid-connectivity/light/architecture.svg)

Click a preview to open its full vector size. The gallery filters language,
theme and view. Every scenario is a fictional design review, with a checkpoint
that identifies assumptions or operational decisions still required.

## Install

1. In Draw.io Desktop or diagrams.net, use **File → Open Library from → Device**
   and select `MATIOS_Cloud.xml` from this directory.
2. Drag a light/dark entry onto a diagram. Searchable titles include EN/ES/PT.
3. Library labels carry English fallback and EN/ES/PT/PT-BR metadata. Use
   **Extras → Diagram Language** when the editor supports this setting.

The optional `MATIOS_Cloud_Configuration.json` defines a single `matios-cloud`
panel. Back up your configuration and merge its library entry before using
**Extras → Configuration**. Importing the XML library is the simplest option.
Cloud does not require another MATIOS palette to be installed. The base kit's
Core/C4 configuration and original installer remain unchanged.

## Open and edit

Use **File → Open from → Device** and choose a DRAWIO file from the centralized
sample folders. XML is the identical diagram, not Terraform, ARM, CloudFormation
or an executable deployment description. SVG/PNG files are previews.

Move a region or zone to move its native children. Connect arrows to semantic
cards, not badge ornaments. The connectors are native orthogonal edges with
editable waypoints: select an edge and drag its route or reconnect its endpoint.
Dashed borders identify scopes; they do not automatically enforce isolation.

See the [palette inventory](CATALOG.md), [coverage and primary sources](../../docs/modules/cloud-coverage.md),
and [validation / editor acceptance](../../docs/modules/cloud-validation.md).

## Reproduce

From the Draw.io edition root (`drawio/` in this repository):

```sh
python scripts/build_cloud.py
python scripts/build_cloud.py --export "<Draw.io executable>"
python scripts/package_cloud.py
python -m unittest discover -s tests
```

Use Python with `-X utf8` on Windows and install `requirements-dev.txt` for
export validation. `--output` selects a workspace root containing `src` and
`samples`. `--language`, `--theme` and `--sample` narrow image exports.
The generator is deterministic and never recreates another module's examples.

The independent `MATIOS_Cloud_preview.zip` includes this module, its centralized
sample folders, both guides and the license. Extract the whole archive while
preserving its directory layout. The adjacent SHA-256 file identifies the build.

## Scope

Cloud covers the documented architecture vocabulary and scenario matrix. It is
not a catalog of every provider product, a deployment engine, a capacity model
or a claim of SLA, cost, compliance or recovery guarantees. Provider-specific
network scope, storage consistency and failover behavior must be verified for
the chosen service. See the separate Desktop/web acceptance matrix before
claiming complete editor compatibility.
