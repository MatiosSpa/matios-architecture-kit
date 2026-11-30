# Mermaid coverage

The first collection covers 23 scenarios across eleven groups and five native
grammars. Each scenario has EN/ES/PT and light/dark variants: 138 source files,
138 SVG previews and 138 PNG previews. Group names describe modeling topics;
see [compatibility](compatibility.md) for notation limits.

| Group | Scenario | Native grammar | Example |
|---|---|---|---|
| CORE | Reliable event delivery | `flowchart` | [Source](../samples/en/core/event-delivery/dark/architecture.mmd) |
| CORE | Service landscape | `flowchart` | [Source](../samples/en/core/service-landscape/dark/architecture.mmd) |
| C4 | Container view | `flowchart` | [Source](../samples/en/c4/container-view/dark/architecture.mmd) |
| C4 | System context | `flowchart` | [Source](../samples/en/c4/system-context/dark/architecture.mmd) |
| UML2 | Order domain classes | `classDiagram` | [Source](../samples/en/uml2/domain-classes/dark/architecture.mmd) |
| UML2 | Order lifecycle | `stateDiagram-v2` | [Source](../samples/en/uml2/order-lifecycle/dark/architecture.mmd) |
| UML2 | Idempotent request sequence | `sequenceDiagram` | [Source](../samples/en/uml2/request-sequence/dark/architecture.mmd) |
| BPMN | Approval process | `flowchart` | [Source](../samples/en/bpmn/approval-process/dark/architecture.mmd) |
| BPMN | Compensation process | `flowchart` | [Source](../samples/en/bpmn/compensation-process/dark/architecture.mmd) |
| SECURITY | Threat review | `flowchart` | [Source](../samples/en/security/threat-review/dark/architecture.mmd) |
| SECURITY | Zero Trust request | `flowchart` | [Source](../samples/en/security/zero-trust-request/dark/architecture.mmd) |
| CLOUD | Multi-zone service | `flowchart` | [Source](../samples/en/cloud/multi-zone-service/dark/architecture.mmd) |
| CLOUD | Recovery plan | `flowchart` | [Source](../samples/en/cloud/recovery-plan/dark/architecture.mmd) |
| AI | Grounded retrieval | `flowchart` | [Source](../samples/en/ai/grounded-retrieval/dark/architecture.mmd) |
| AI | Tool authority boundary | `flowchart` | [Source](../samples/en/ai/tool-authority/dark/architecture.mmd) |
| DATA | Relational order model | `erDiagram` | [Source](../samples/en/data/order-model/dark/architecture.mmd) |
| DATA | Quality-gated publication | `flowchart` | [Source](../samples/en/data/quality-pipeline/dark/architecture.mmd) |
| DEVOPS | Canary decision | `flowchart` | [Source](../samples/en/devops/canary-decision/dark/architecture.mmd) |
| DEVOPS | Verified delivery | `flowchart` | [Source](../samples/en/devops/verified-delivery/dark/architecture.mmd) |
| INTEGRATION | Transactional outbox | `flowchart` | [Source](../samples/en/integration/transactional-outbox/dark/architecture.mmd) |
| INTEGRATION | Webhook receiver | `flowchart` | [Source](../samples/en/integration/webhook-receiver/dark/architecture.mmd) |
| OBSERVABILITY | Burn-rate response | `flowchart` | [Source](../samples/en/observability/burn-rate-response/dark/architecture.mmd) |
| OBSERVABILITY | Telemetry pipeline | `flowchart` | [Source](../samples/en/observability/telemetry-pipeline/dark/architecture.mmd) |

## Modeling assumptions

Examples are fictional design views, not executable services, controls, deployment
pipelines or compliance claims. Their localized design contracts document the
key assumption for each view.

- Class, sequence and state examples cover three UML families, not all UML2.
- Process diagrams explain approval and compensation without BPMN-specific event semantics.
- C4 context/container views use explicit textual types and flowchart boundaries.
- Data keys and cardinalities are design constraints, not generated database enforcement.
- Distributed delivery is at least once where stated; idempotency and deduplication are explicit.
- Recovery, tool execution and deployment retain separate authorization steps.
