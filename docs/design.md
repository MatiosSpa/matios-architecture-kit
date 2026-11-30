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
