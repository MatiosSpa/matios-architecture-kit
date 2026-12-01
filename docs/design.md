# MATIOS Design Standard

## Principles
Native groups and connectors, explicit editable labels, vendor-neutral visual semantics, optional modules, offline usage and stable identifiers. Preserve source geometry and avoid rasterizing native components. Use a consistent sans-serif (Helvetica/Arial), high contrast and text labels as well as color.

| Responsibility | Accent |
|---|---|
| User/system | #2563EB |
| Service | #7951C6 |
| Data | #008C77 |
| Infrastructure | #007FA5 |
| Security | #CD4C54 |
| Observability | #C17B18 |
| External | #64748B |

C4 notation: label each element's type and purpose, technologies where applicable, explicit directed relationships, boundaries and a legend. A C4 container is an application or data store, not necessarily Docker. Views are maintained manually. Use distinct line styles for synchronous, asynchronous and exception flows; label protocols and meanings. Sample architectures are fictional, not production specifications.

See https://c4model.com/diagrams/notation and https://www.drawio.com/docs/reference/format-custom-shape-library/. Original historic standards remain under legacy/.

## UML2 Signature treatment

UML2 carries the same visual identity through native layered badges, subtle
shadows, accent rails and tinted headers. Classifiers retain rectangular
compartments; member signatures use Consolas at a font size of at least 18.
Names and types remain separate editable labels. Badge detail is reduced for
lifelines, states and actions. Initial/final nodes, decisions, fork/join bars,
ports and relationship markers retain their conventional geometry without badges.

Responsibility accents follow the table above. Light and dark surfaces have
separate contrast tokens; accents used for dark-theme text are brighter than
their borders. Decorative cells cannot become connection endpoints. Relationships
attach to the native semantic parent, and their arrows/dashes retain their meaning.

## BPMN Signature treatment

BPMN extends the same task badges, responsibility accents and depth while keeping
standard event rings, gateway outlines and activity borders recognizable. Catch
markers are unfilled; throw/end markers are filled. Dashed event boundaries mean
non-interruption, the double activity border means a transaction and the thick
activity border means a call. No decorative badge replaces a technical marker.

Sequence, message and data flows retain distinct arrowheads/dashes. Conversation
links use native open-ended double lines. Choreography participant bands identify
initiators and responders. Pools, lanes and expanded subprocesses retain native
containment; boundary events move with their activity. Labels use at least 18
canvas units; vector previews and 3× PNGs preserve readable detail. See the
[BPMN coverage guide](modules/bpmn-coverage.md) for modeling rules.

## Cloud Signature treatment

Cloud uses layered vector badges, responsibility rails, high-contrast type and
editable scope containers. Region/zone placement remains distinct from logical
network or account scope. Traffic, control, replication, recovery and alternate
routes retain their own arrow/dash contracts. Decorative elements cannot become
connection endpoints. See the [Cloud guide](modules/cloud-coverage.md).

## AI Signature treatment

AI uses the same layered vector badges, semantic rails and native containers.
Inference, retrieval, action proposals, authorized execution and observations
retain distinct connector contracts. Untrusted content never becomes authority
because it is inside a context card. Native host/client containment and explicit
step budgets make responsibility visible. Text remains editable; previews use
vector SVG and 3× PNG. See the [AI guide](modules/ai-coverage.md).

## Data Signature treatment

Data preserves the layered badges, role accents and native scopes. Entity/table,
fact and dimension cards add editable field compartments; cardinalities use
native crow's-foot markers without decorative substitutes. Batch, stream,
change, metadata, query and policy edges retain distinct contracts. Field text
and ornaments are non-connectable; relationships attach to semantic parents.
See the [Data guide](modules/data-coverage.md) for keys, grains and flow semantics.

## DevOps extension

The optional [DevOps vocabulary](modules/devops-coverage.md) covers reviewed source,
isolated builds, artifact identity, delivery and recovery. It preserves native
Signature cards/scopes, inline glyphs, bendable edges and fixed page colors.
Its 96 examples live in the DevOps group under each language; no runtime plugin
or external palette dependency is introduced.

## Optional Integration vocabulary

Integration adds 74 shape kinds and 15 relationship kinds in both themes.
Its 16 scenarios distinguish ingress, routing, delivery and recovery contracts.
Native scopes distinguish one local transaction from independent saga participants;
confirmations and acknowledgements remain separate. See the
[coverage guide](modules/integration-coverage.md) and
[validation evidence](modules/integration-validation.md).

## Optional Observability vocabulary

Observability adds 68 shape kinds and 13 relationships in both themes. Native
scopes and inline signal glyphs distinguish instrumentation, pipelines, objectives
and response. Examples preserve population, missing-data and action-authority
contracts. See [coverage](modules/observability-coverage.md) and
[validation](modules/observability-validation.md).

## Reusable Blocks

Blocks combines native grouped fields and editorial review structures with
embedded vector glyphs. Separate labels and values remain editable. Profiles use
Signature accent rails, inset headers, divider rules and an offset shadow surface.
Workspace lanes are native non-collapsible drop containers with real child
parentage, not decorative rectangles. Containers preserve child sizes; resizing
requires deliberate lane layout. No visual checklist or metric runs application
logic. See [Blocks coverage](modules/blocks-coverage.md).

## Network equipment

Network shares Signature surfaces, accent rails, offset topology shadows and
fixed light/dark palettes. Topology symbols are compact; detailed fronts expose
numbered native connection targets. Rack fronts use a separate dense 96-unit U
scale with 12 px port numbers; detailed front numbers and other captions start
at 18 px. Racks contain actual equipment groups, with U1 at the bottom. The
generator checks occupancy; the editor does not enforce rack placement. Physical
copper/fiber/power lines have no default arrows; logical VLAN, wireless and
management lines retain distinct dashes. See [Network coverage](modules/network-coverage.md).
