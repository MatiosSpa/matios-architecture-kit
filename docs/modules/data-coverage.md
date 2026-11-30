# Data coverage and modeling contracts

## Declared scope

Four views, 16 fictional scenarios, 63 native shape kinds and 14 connector kinds.
The EN/ES/PT and light/dark matrix contains 96 editable diagrams. Every palette
kind is exercised by an example. [Inventory](../../src/Matios.Architecture.Kit.Data/CATALOG.md)
records stable kind IDs; [the gallery](../../src/Matios.Architecture.Kit.Data/gallery.html)
links native sources and official previews.

| View | Scenario | Design contract |
| --- | --- | --- |
| modeling | [Relational order model](../../samples/en/data/relational-orders/light/architecture.drawio) | Keys and cardinalities are explicit. Receipt.order_id is unique; at least one order line requires a separate business rule, not just a foreign key. |
| modeling | [Sales star schema](../../samples/en/data/dimensional-sales/light/architecture.drawio) | Fact grain: one posted sale line. Dimension keys identify the historical version at sale time; measures must be aggregated at their declared grain. |
| modeling | [Bounded document aggregate](../../samples/en/data/document-aggregate/light/architecture.drawio) | Embed bounded data that shares an update boundary. Reference growing histories separately; a document reference does not enforce a relational foreign key. |
| modeling | [Compatible schema evolution](../../samples/en/data/schema-evolution/light/architecture.drawio) | Compatibility depends on the serialization format and reader/writer direction. Test actual consumers; a version number alone does not guarantee compatibility. |
| movement | [Validated batch ETL](../../samples/en/data/batch-etl/light/architecture.drawio) | ETL transforms before loading the serving target. Quarantined rows do not enter the accepted path; replay uses batch identity and idempotent writes. |
| movement | [Warehouse ELT orchestration](../../samples/en/data/warehouse-elt/light/architecture.drawio) | ELT lands data before transformation in the analytical platform. A successful load does not imply that the modeled data passed its publication checks. |
| movement | [Snapshot and change capture](../../samples/en/data/change-data-capture/light/architecture.drawio) | Snapshot handoff, log retention and restart offsets are explicit. Duplicate delivery is possible; sink idempotency and delete handling are required. |
| movement | [Event-time window processing](../../samples/en/data/streaming-windows/light/architecture.drawio) | Watermarks estimate event-time progress, not wall-clock deadlines. Late events still occur; end-to-end guarantees depend on the sink and recovery protocol. |
| platforms | [Governed lakehouse zones](../../samples/en/data/lakehouse-zones/light/architecture.drawio) | Zone names describe governance stages, not automatic isolation. Table metadata and snapshots add transactional structure; a snapshot is not a separate backup. |
| platforms | [Consistent analytical consumption](../../samples/en/data/warehouse-marts/light/architecture.drawio) | Data marts have explicit grains. Reconcile measures through conformed dimensions and documented rules; joining different grains can multiply totals. |
| platforms | [Polyglot data projections](../../samples/en/data/polyglot-storage/light/architecture.drawio) | One authoritative source feeds independent projections. Declare staleness, idempotency and rebuild behavior; multiple stores do not imply an atomic distributed write. |
| platforms | [Owned data product](../../samples/en/data/data-product/light/architecture.drawio) | A data product combines ownership, contracts and a supported interface. Discovery metadata does not grant access or prove a freshness objective is met. |
| governance | [Quarantine before publication](../../samples/en/data/quality-gates/light/architecture.drawio) | Publication follows the declared acceptance policy. Quarantined data is isolated; a review or repair must create a traceable revalidation, not bypass the gate. |
| governance | [Dataset lineage and impact](../../samples/en/data/lineage-impact/light/architecture.drawio) | A job definition, a run and a dataset have different identities. Lineage records dependencies and observed execution; it does not prove data correctness. |
| governance | [Controlled data lifecycle](../../samples/en/data/privacy-retention/light/architecture.drawio) | This is a design review, not a legal retention schedule. Masking does not erase source data; deletions, recovery copies and holds need explicit lifecycle policies. |
| governance | [Safe replay and reconciliation](../../samples/en/data/replay-recovery/light/architecture.drawio) | Replay needs retained inputs, pinned transformations and an idempotent sink. Advance the accepted checkpoint after commit; failed reconciliation keeps the prior version. |

## Native notation

Entity, table, fact and dimension cards use field compartments with illustrative
keys, types and constraints. They preserve MATIOS Signature badges, rails and
role accents without replacing cardinality markers. Column annotations are
plain text, not SQL generation or database enforcement.

Crow's-foot endpoints are native `ERmandOne`, `ERoneToMany`, `ERzeroToMany` and
`ERzeroToOne` markers. Cardinalities describe the count at the marked end per
instance at the other end. The semantic relationship remains attached to the
whole table; columns are non-connectable labels. Key correspondence is explicit
in field names, not a synchronized relational model.

| Kind | Contract |
| --- | --- |
| Batch | Bounded data transfer |
| Stream | Ordered-by-key or partition event stream; no global-order claim |
| Change | Captured insert/update/delete information |
| Transform | Derived data produced by a transformation |
| Query | Reader requests data from the target; response may be omitted |
| Metadata | Catalog, provenance, run or lineage information |
| Control | Policy, scheduling, acceptance or lifecycle decision |
| Approved | Data accepted by the declared gate |
| Rejected | Quarantined, denied or held outcome |
| Reference | Logical reference; not implicit relational enforcement |
| One-to-many | Exactly one at source; one or more at target |
| One-to-zero-or-many | Exactly one at source; zero or more at target |
| One-to-zero-or-one | Exactly one at source; zero or one at target |
| Replay | Deliberate reprocessing of a bounded retained input range |

Domain, pipeline, raw/curated/serving zones, product and document aggregate
containers represent design scope. Their boundaries do not automatically imply
network isolation, transaction boundaries or access control. The document view
uses a scoped representation of embedded fields; its connectors distinguish
embedding references from the separately stored order history in the labels.

The palette is a MATIOS architecture vocabulary with conventional crow's-foot
relationships, not a claim that all pipeline and governance shapes are an
industry-standard notation. Diagrams are intentionally provider-neutral.

## Primary references

- [PostgreSQL constraint documentation](https://www.postgresql.org/docs/current/ddl-constraints.html)
  informs primary keys, uniqueness, foreign keys and nullability. The examples
  use these relational concepts without generating vendor-specific DDL. A
  foreign key alone does not require every parent to have a child row.
- [Debezium PostgreSQL connector](https://debezium.io/documentation/reference/stable/connectors/postgresql.html)
  informs the snapshot-to-log transition and durable log position in the CDC
  example. Exact connector options, privileges and failure behavior remain
  implementation-specific; no connector is configured by these files.
- [Apache Kafka delivery semantics](https://kafka.apache.org/41/design/design/)
  informs the separation of publishing, consuming and downstream effects.
  Transactions inside a broker ecosystem do not automatically extend to
  arbitrary destination systems; recovery depends on the complete protocol.
- [Apache Flink event time and watermarks](https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/time/)
  informs progress markers, out-of-order input and the explicit late-event path.
  The diagram does not equate a watermark with a guarantee that no late input
  can arrive, or with a wall-clock service deadline.
- [Apache Iceberg specification](https://iceberg.apache.org/spec/)
  informs versioned table metadata, committed snapshots and reference-aware
  retention. The lakehouse drawing is conceptual, not an implementation of
  the specification or a claim that snapshots replace independent backups.
- [OpenLineage object model](https://openlineage.io/docs/spec/object-model/)
  informs distinct job, run and dataset identities and metadata relationships.
  These drawings do not emit OpenLineage events or prove full capture coverage.
- [W3C DCAT 3](https://www.w3.org/TR/vocab-dcat-3/)
  informs the distinction between catalog descriptions and the datasets or
  services they describe. Discovery and description are separate from enforcing
  application access policies. No RDF catalog is generated here.

## Reuse across modules

| Existing module | Data relationship |
| --- | --- |
| Core | Reuses actor, service, store and infrastructure responsibilities |
| C4 | Data flows can describe container internals; no automatic model synchronization |
| UML2 | Use class/state/sequence diagrams for software semantics; Data adds field keys and cardinalities |
| BPMN | Use BPMN for business processes; Data pipelines are architectural flows, not executable BPMN |
| Security | Access, classification and deletion policies complement threat and identity reviews |
| Cloud | Storage and compute map to deployment scopes without selecting a provider |
| AI | Curated datasets and governed sources feed retrieval/evaluation without duplicating AI orchestration |

## Explicit exclusions

No database connection, real dataset, credentials, SQL execution, production
migration, scheduler, ETL engine, catalog service or deployment is delivered.
Retention and deletion examples illustrate decisions; they prescribe no legal
schedule or compliance guarantee. Query optimization, physical indexes, every
normal form and all vendor-specific storage features are outside this scope.
Original Core/C4 and existing optional diagram, image, palette and archive bytes
remain preserved. Full-kit installer integration needs a separate release decision.
