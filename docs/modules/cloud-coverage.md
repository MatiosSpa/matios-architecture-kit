# Cloud coverage and semantics

Cloud is an optional, provider-neutral MATIOS architecture vocabulary. It covers
the agreed regions, zones, networking, compute, storage and hybrid scope with
53 native shapes, ten connector kinds, two themes and 16 fictional scenarios.
It introduces no cloud account connection or deployment capability.

## Primary sources and interpretation

The sources below informed the drawing semantics. Provider documents illustrate
particular implementations; they are not universal contracts for the palette.
Reviewed on 2026-11-30.

| Source | Applied interpretation |
| --- | --- |
| [NIST SP 800-145](https://csrc.nist.gov/pubs/sp/800/145/final) | Cloud concepts distinguish shared resources and service/deployment models; a cloud icon alone does not establish those properties. |
| [Azure regions and availability zones](https://learn.microsoft.com/en-us/azure/well-architected/design-guides/regions-availability-zones) | Region and zone choices affect failure isolation, operations, cost and latency. Draw separate scopes and document the selected service's placement guarantees. |
| [AWS subnet route tables](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-route-tables.html) | Explicit route destinations and targets matter. A private label cannot replace route, DNS and access-policy design. AWS-specific subnet scope is not imposed on every provider. |
| [Kubernetes components](https://kubernetes.io/docs/concepts/overview/components/) | Distinguish control-plane reconciliation from worker execution and application traffic. Cloud uses an abstract container platform, not a Kubernetes conformance model. |
| [Lambda retry behavior](https://docs.aws.amazon.com/lambda/latest/dg/invocation-retries.html) | Retry ownership depends on invocation and event-source behavior. The examples explicitly separate synchronous requests, queue redrive and idempotent processing. |
| [Cloud disaster recovery options](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html) | Standby, replication and backup are different strategies. Recovery needs explicit promotion, testing and measured recovery objectives. |

## Vocabulary and reuse

The [palette inventory](../../src/Matios.Architecture.Kit.Cloud/CATALOG.md) lists
all types. IDs use `cloud-shape-<kind>-<theme>` and `cloud-edge-<kind>-<theme>` to avoid
shape/relationship name collisions. They remain independent of Core/C4,
UML2, BPMN and Security IDs. Generated examples expose `cloudKind` metadata.

| Group | Meaning and reuse |
| --- | --- |
| Administrative boundaries | Account/project records ownership and policy scope. It does not imply a subnet or security boundary. |
| Physical placement | Region, availability zone, on-premises and edge sites describe deployment location and failure scope. |
| Logical placement | Virtual networks, subnets and container clusters group native children. Logical and physical scopes can differ by provider. |
| Compute | VM, managed application, container, function, scheduler and autoscaler express execution responsibilities. A C4 container is not necessarily a container workload. |
| Networking | DNS, CDN, load balancer, API gateway, firewall, route table, router, NAT, endpoint, VPN and dedicated link express routing and connectivity decisions. |
| Data | Block/file/object/archive, database/replica/cache/warehouse and backup/restore have different access, durability and recovery contracts. |
| Operations | Federation, policies, keys, secrets, budgets, deployment, telemetry, health and alerts record cross-cutting responsibilities. Detailed security reviews remain in Security. |

Core/C4 supplies system context and responsibility boundaries; Cloud adds
deployment placement. UML deployment views describe software artifacts and
execution nodes. BPMN describes business process behavior. The generation code
reuses the established Signature graph, color tokens and vector glyph helpers;
exported libraries are self-contained and require none of these Python sources.

## Connector semantics

| Kind | Native marker | Meaning |
| --- | --- | --- |
| Request | Solid filled arrow | Caller to service; protocol is a design choice. |
| Async event | Solid open arrow | Event delivery; no exactly-once promise. |
| Control | Long dashed filled arrow | Controller to managed target or desired state. |
| Replication | Short dashed filled arrow | Source to replica; synchrony and lag must be stated. |
| Backup / restore | Dashed open arrow | Recovery copy or restoration, separate from online replication. |
| Telemetry | Dotted open arrow | Operational signal or observation relationship. |
| Private connectivity | Thick open arrow at each end | Bidirectional private path, without implied authorization or encryption. |
| Failover route | Long dashed red arrow | Alternate path activated by a decision or routing policy. |
| Attachment | Solid line without arrow | Attached storage or structural association. |
| Dependency | Short dashed open arrow | Consumer to dependency, not application traffic. |

All relationships use native edges. Decorative cells cannot be connection
targets. Containers preserve parent/child geometry; waypoint arrays remain
editable. A border is an annotation, not an enforced control.

## Scenario matrix

Every row has EN/ES/PT, light/dark, DRAWIO/XML and SVG/PNG outputs.

| View | Scenario | Review focus |
| --- | --- | --- |
| Foundations | Landing zone | Ownership, policy, federation, keys and cost responsibility |
| Foundations | Multi-zone web | Nested region/zones, stateless replicas and one database writer |
| Foundations | Private service | Private DNS, endpoint, routing, public-access policy and credentials |
| Foundations | Hub and spoke | Explicit transit, inspection, outbound NAT and remote connectivity |
| Compute | VM autoscale | Health-aware routing, capacity limits and feedback |
| Compute | Container platform | Image pull, reconciliation, service ingress and storage attachment |
| Compute | Serverless API | Synchronous failure ownership, concurrency and idempotency |
| Compute | Event processing | At-least-once delivery, commit, redrive and reviewed replay |
| Data | Storage access | Block, file and object contracts; archive retrieval |
| Data | Managed database | Writer, synchronous standby and asynchronous read replica |
| Data | Data pipeline | Ingestion, transformation and analytical execution placement |
| Data | Backup / restore | Retained recovery points, isolated restore and measured RPO/RTO |
| Hybrid resilience | Hybrid connectivity | Nonoverlapping networks, dedicated primary, VPN alternate and DNS |
| Hybrid resilience | Edge synchronization | Local durability, intermittent uplink, replay and conflicts |
| Hybrid resilience | Multi-region recovery | Warm standby, asynchronous replication, promotion and failback |
| Hybrid resilience | Cloud operations | Signals, actionable alerts and controlled remediation |

## Boundaries and exclusions

The diagrams are fictional review artifacts. They do not provision resources,
calculate latency/cost, validate IP routing, promise availability, certify an
implementation or represent every provider service. Zone/network relationships
vary by provider; this is why both physical and logical scope shapes exist.
Service-level IAM, encryption, egress, redundancy, retention and consistency
remain explicit deployment decisions. Detailed ETL, CI/CD and telemetry designs
belong to the separately planned Data, DevOps and Observability modules.
