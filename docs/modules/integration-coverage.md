# Integration coverage and design contracts

The optional MATIOS vocabulary covers connectivity, routing, messaging and
reliability. It uses native Signature cards, inline vector glyphs, nested
containers and orthogonal editable edges. Inventory: 68 component kinds,
six scopes and 15 relationships; 178 palette entries across both themes.

## Scenario matrix

Every scenario has EN/ES/PT and light/dark variants: 96 native examples.

| View | Scenario | Review focus |
| --- | --- | --- |
| Connectivity | api-request-reply | Authorize the operation, map contracts and correlate explicit outcomes |
| Connectivity | verified-webhook | Verify signed bytes and replay policy before durable acceptance |
| Connectivity | legacy-anticorruption | Adapt legacy channels while protecting independent domain semantics |
| Connectivity | managed-file-exchange | Validate complete files, bound parsing and report batch outcomes |
| Routing | content-based-routing | Select one destination with an explicit unmatched-message path |
| Routing | split-aggregate | Track distinct child identities, completeness and late results |
| Routing | scatter-gather | Select recipients and bound full/partial response collection |
| Routing | enrich-and-minimize | Separate whole-message selection from field minimization |
| Messaging | pubsub-fanout | Give each durable subscription its own delivery state |
| Messaging | competing-consumers | Deliver an attempt to one worker and acknowledge committed effects |
| Messaging | transactional-outbox | Commit business state and pending publication in one local database |
| Messaging | idempotent-inbox | Commit the unique processed identity and local business effect atomically |
| Reliability | bounded-retry-dlq | Classify failures, bound retries and review dead-letter replay |
| Reliability | circuit-breaker | Separate concurrency limits, admission state and half-open probes |
| Reliability | saga-orchestration | Persist coordination and compensate a definitive payment rejection |
| Reliability | claim-check-retention | Authorize payload reads and retain content for permitted replay |

## Native relationship semantics

`request` is a command or request directed to its receiver; `response` returns
an outcome. `publish` submits a message and `deliver` moves an accepted message
to a recipient. `confirm` travels from broker to publisher; `ack` travels from
the consuming side to the broker. An `event` conveys an observation rather than
execution authority. `transform` changes representation; `read` requests content
and `write` persists state. `reference` carries an opaque content identifier.
`control`, `reject`, `retry` and `compensate` remain distinct policies or outcomes.

Broker details are abstracted. The examples do not equate persistence, routing,
replication and processing acknowledgements. Specify actual broker guarantees,
returned-message handling and durability settings before implementation.

Scopes describe verified ingress, an integration workspace, one correlated batch,
independent subscriptions, one local database transaction or separate saga
participants. A saga scope is deliberately not a transaction scope. Drawing a
boundary does not implement authorization, isolation or atomicity.

The outbox relay advances its publication checkpoint only after confirmation;
crash recovery can still duplicate a published event. The inbox pairs a unique
identity with the local effect in one commit. External effects need separate
idempotency or an outbox. These are application contracts, not broker features.

The saga shows a committed inventory reservation followed by a definitive payment
rejection. Compensation releases the reservation; failure leads to manual
resolution. An uncertain timeout needs reconciliation before a business decision.
Diagram edges describe possible interactions, not executable concurrency or
sequencing. Durable transition guards and dispatch must implement the stated order.

## Primary references

- [Enterprise Integration Patterns: Aggregator](https://www.enterpriseintegrationpatterns.com/patterns/messaging/Aggregator.html)
  supplies correlation, completeness and aggregation concepts.
- [Recipient List](https://www.enterpriseintegrationpatterns.com/patterns/messaging/RecipientList.html)
  informs explicit recipient selection and fan-out.
- [Idempotent Receiver](https://www.enterpriseintegrationpatterns.com/patterns/messaging/IdempotentReceiver.html)
  motivates repeated-message handling without repeated business effects.
- [Claim Check](https://www.enterpriseintegrationpatterns.com/patterns/messaging/StoreInLibrary.html)
  motivates replacing large payloads with references to separately stored content.
- [RabbitMQ acknowledgements and confirms](https://www.rabbitmq.com/docs/confirms)
  separates publisher confirmation from consumer processing acknowledgement.
- [RabbitMQ dead-letter exchanges](https://www.rabbitmq.com/docs/dlx)
  documents failure routing and the limits of republishing safety.
- [Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html)
  informs atomic local state/event storage and duplicate-capable relay publication.
- [Saga](https://microservices.io/patterns/data/saga.html)
  informs local transactions, orchestration and compensating business operations.
- [GitHub webhook validation](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries)
  supports verification of signed content before processing. The generic example's
  timestamp/replay rules must match the actual sender's signed delivery contract.
- [Microsoft Circuit Breaker](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker)
  informs open/closed/half-open behavior and bounded recovery probes.

These are primary design references, not a claim that all providers implement
identical semantics. Scenarios and vector glyphs are original MATIOS compositions;
they do not reproduce the proprietary EIP icon set or vendor diagrams.

## Reuse and exclusions

Core/C4 describe system boundaries; UML2 and BPMN describe behavior and processes;
Security supplies threat/access views; Cloud supplies infrastructure; AI and Data
cover their workloads; DevOps covers software delivery. Integration describes
communication and consistency between these systems. Generator code reuses native
geometry, but the delivered palette does not require other palettes at runtime.

Excluded: executable workflow definitions, broker provisioning, ESB deployment,
database changes, live endpoints, credentials, production traffic and exhaustive
protocol/vendor compatibility. Observability remains a separate planned module.
