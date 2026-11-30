# MATIOS Data · Signature preview

Native modeling and architecture diagrams for relational and dimensional models,
data movement, analytical platforms and governance. **63 shape kinds + 14
connector kinds**, each in light and dark themes: **154 palette entries** and
**96 editable examples** in English, Spanish and Portuguese.

[Offline gallery](gallery.html) · [Palette inventory](CATALOG.md) ·
[Coverage and sources](../../docs/modules/data-coverage.md) ·
[Validation and editor acceptance](../../docs/modules/data-validation.md)

## Install and open

1. Use **File → Open Library from → Device** in Draw.io Desktop or diagrams.net
   and select `MATIOS_Data.xml` in this directory.
2. Alternatively, back up existing configuration and merge the `matios-data`
   entry from `MATIOS_Data_Configuration.json` into its libraries. Preserve
   other panels and settings. The original installer does not install Data.
3. Open an example using **File → Open from → Device** and select its
   `architecture.drawio` or identical `architecture.xml`.
4. Open `gallery.html` locally to filter by language, theme and view. Click a
   preview for full-size SVG; PNG images use 3× export scale.

The optional preview ZIP retains sibling `src`, `samples` and `docs` directories.
Extract the whole archive to preserve its links. Library XML contains palette
entries; example XML contains a drawing. Neither is executable SQL or a pipeline.

## Examples

[English](../../samples/en/data/README.md) ·
[Spanish](../../samples/es/data/README.md) ·
[Portuguese](../../samples/pt/data/README.md)

Each language has 16 scenarios in two themes: 32 editable diagrams, each with
DRAWIO, XML, vector SVG and high-density PNG. Library objects carry EN/ES/PT/PT-BR
metadata; example labels are fixed in their selected language. Stable folder
names, field identifiers and SQL type/constraint abbreviations remain English.

## Modeling and editing

Table, entity, fact and dimension cards have native editable field rows. `PK`
marks a primary key; `FK` marks a foreign key. Field annotations are illustrative
model contracts, not executable DDL. Edit each row as text, then resize the card
and reposition its rows when adding fields. The default generator supports up
to five visible rows per table card; palette fields are editable placeholders.

Crow's-foot connectors show the multiplicity at **each endpoint**, independently
of direction. A bar means one, a circle means zero, and a fork means many.
The supplied kinds are `1 — 1..*`, `1 — 0..*` and `1 — 0..1`. In the order model,
the receipt's unique foreign key supports optional one-to-one; the requirement
for at least one line per order needs an additional business rule. In the star
schema, each fact references exactly one version of each dimension.

Cards and scopes are native containers. Move the semantic parent to keep labels,
badges and fields together. Decorative cells cannot become connection endpoints.
Connectors remain orthogonal and bendable: drag segments or add waypoints, then
reconnect endpoints to semantic cards. Keep the connector kind while rerouting;
lineage metadata, a query and a batch transfer describe different interactions.

## Interpretation and limits

- ETL transforms before target loading; ELT loads before warehouse-side modeling.
- CDC needs a consistent snapshot/log handoff, retained history, durable offsets,
  idempotent application and explicit deletion propagation.
- Watermarks describe event-time progress. Late events and recovery need explicit
  policies; a stream processor alone cannot promise end-to-end exactly-once effects.
- Lakehouse zones describe governed stages; table snapshots are not independent
  recovery copies. Metadata discovery does not grant consumer authorization.
- Quality gates isolate rejected data. Lineage distinguishes jobs, runs and datasets.
  Replay advances its accepted checkpoint after the accepted output commits.

This is a complete local preview for the declared scope, not an exhaustive data
standard, database engine, migration, pipeline runtime or provider deployment.
It does not execute SQL, read real datasets, enforce privacy policies or certify
correctness, compliance or recovery objectives. Interactive Desktop/web import,
language switching and editing acceptance remain recorded separately.

## Rebuild

From the Draw.io edition root (`drawio/` in this repository):

```sh
python scripts/build_data.py
python scripts/build_data.py --export "<Draw.io executable>"
python scripts/package_data.py
python -m unittest discover -s tests -p test_data.py
```

`--output` is a workspace root containing `src` and `samples`. Generation writes
the complete native matrix; `--language`, `--theme` and `--sample` select only
exports. Official previews come from Draw.io Desktop's native exporter.
