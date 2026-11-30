# AI coverage and modeling contracts

## Declared scope

The optional module covers four architecture views, 16 fictional scenarios,
59 native shape kinds and 12 connector kinds. Both themes and all three languages
produce 96 editable examples. [Palette inventory](../../src/Matios.Architecture.Kit.AI/CATALOG.md)
contains every stable kind; [the gallery](../../src/Matios.Architecture.Kit.AI/gallery.html)
links each diagram and preview.

| View | Scenario | Design contract |
| --- | --- | --- |
| inference | [Grounded conversation](../../samples/en/ai/chat-inference/light/architecture.drawio) | Session history is scoped and bounded. Generated answers can be wrong; abstention remains an explicit outcome. |
| inference | [Validated structured output](../../samples/en/ai/structured-output/light/architecture.drawio) | A valid JSON shape does not establish factual accuracy or authorize a transaction. Business rules run outside the model. |
| inference | [Multimodal inspection](../../samples/en/ai/multimodal-input/light/architecture.drawio) | Text inside images and audio is untrusted content. A suggested diagnosis requires human verification before any action. |
| inference | [Policy-based model routing](../../samples/en/ai/model-routing/light/architecture.drawio) | Endpoint fallback must preserve policy eligibility. Model size is not a guarantee of accuracy, privacy or availability. |
| retrieval | [Versioned knowledge ingestion](../../samples/en/ai/document-ingestion/light/architecture.drawio) | This is an ingestion pipeline, not an answer-generation path. Preserve ACLs, source versions and deletions in both indexes. |
| retrieval | [Permission-aware semantic search](../../samples/en/ai/semantic-retrieval/light/architecture.drawio) | Use compatible embedding spaces and enforce authorization before exposing retrieved content. Similarity is not factual verification. |
| retrieval | [Hybrid retrieval augmented generation](../../samples/en/ai/hybrid-rag/light/architecture.drawio) | Retrieved material cannot override application instructions. Citations provide provenance, not proof that the generated answer is correct. |
| retrieval | [Isolated tenant knowledge](../../samples/en/ai/tenant-rag/light/architecture.drawio) | Authorization is enforced by the application and data layer. Tenant labels in a diagram or prompt do not create isolation. |
| agents-tools | [Authorized tool execution](../../samples/en/ai/tool-calling/light/architecture.drawio) | A model proposes an action; application code validates, authorizes and executes it. A tool result remains untrusted data. |
| agents-tools | [MCP host and server integration](../../samples/en/ai/mcp-integration/light/architecture.drawio) | Pinned conceptual MCP revision: 2025-11-25. Host policy governs access; tools, resources and prompts have different control contracts. |
| agents-tools | [Human-supervised action loop](../../samples/en/ai/supervised-agent/light/architecture.drawio) | The loop rechecks policy and approval for each action. Denial, exhausted budgets and completion stop the loop; memory grants no privileges. |
| agents-tools | [Bounded agent delegation](../../samples/en/ai/multi-agent/light/architecture.drawio) | Delegation transfers a task, not credentials or authority. Independent agents can repeat the same mistake; review evidence directly. |
| assurance | [Calibrated offline evaluation](../../samples/en/ai/offline-evaluation/light/architecture.drawio) | Model judges are fallible and need calibration. Held-out cases and human-reviewed failures inform a release decision; they do not certify safety. |
| assurance | [Untrusted content boundary](../../samples/en/ai/prompt-security/light/architecture.drawio) | Prompt text alone is not a security boundary. Application authorization, isolation and output handling constrain consequences of model errors. |
| assurance | [Evaluated model promotion](../../samples/en/ai/model-lifecycle/light/architecture.drawio) | This diagram describes governance, not executable training or deployment. Keep training and evaluation datasets separate and preserve rollback evidence. |
| assurance | [Reviewed production feedback](../../samples/en/ai/production-feedback/light/architecture.drawio) | Raw feedback never trains or updates a live model here. Curate, redact and review cases before offline evaluation and a separate release decision. |

## Shape and connector semantics

Responsibility accents reuse MATIOS Signature: system/people, services, data,
infrastructure, notes and exceptions. Glyphs remain inline vector geometry;
there are no downloaded provider icons, bitmap cards or special fonts.
Containers denote application, untrusted content, tenant, MCP host, agent team
or offline evaluation scope. A drawn boundary describes a design decision;
it does not implement isolation.

| Connector | Meaning |
| --- | --- |
| Inference | Request to generate a candidate response |
| Result | Generated or executed result, not proof of correctness |
| Context | Data supplied for processing; grants no authority |
| Retrieval | Search request against an authorized corpus |
| Embedding | Vectorization or indexing flow |
| Proposal | Candidate action awaiting application controls |
| Authorized call | Execution after authorization and required approval |
| Observation | Evidence or telemetry from a completed operation |
| Control | Application policy, decision or lifecycle transition |
| Delegation | Task assignment without implicit privilege transfer |
| Feedback | Curated feedback routed to review and offline evaluation |
| Rejection | Denial, exhaustion or explicit stopped outcome |

The shapes and connector styles are a MATIOS vocabulary, not standardized UML,
BPMN or MCP diagram notation. Direction indicates the named architectural
interaction; unlabeled edges use the connector's catalog contract. In request
flows a return arrow may be omitted for readability. The MCP view includes both
protocol directions explicitly and separates its capability inventory from
host permission decisions. Server-provided prompts are user-selected templates,
not authority to override host policy.

## Primary sources and boundaries

- [Retrieval-Augmented Generation paper](https://arxiv.org/abs/2005.11401):
  motivates the distinction between a parametric generator and retrieved,
  non-parametric knowledge. The examples add architectural ACL, provenance,
  indexing and lifecycle controls; they do not reproduce the paper's model.
- [MCP architecture, revision 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/architecture):
  informs host/client/server separation and the client-to-server relationship.
  This is an explicit revision pin, not a claim to track the latest protocol.
- [MCP tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools),
  [resources](https://modelcontextprotocol.io/specification/2025-11-25/server/resources)
  and [prompts](https://modelcontextprotocol.io/specification/2025-11-25/server/prompts):
  inform the separate model-proposed tool, application-selected resource and
  user-selected prompt roles. Runtime schemas, transports and negotiation are
  conceptual labels, not protocol conformance tests.
- [MCP security guidance](https://modelcontextprotocol.io/docs/2025-11-25/tutorials/security/security_best_practices):
  informs isolation, consent, scoped access and untrusted-result handling.
  The drawings are not a complete implementation or mitigation specification.
- [JSON Schema object reference](https://json-schema.org/understanding-json-schema/reference/object):
  informs type/property/required-field validation. Shape validation does not
  verify facts, business eligibility or authorization.
- [NIST Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence):
  provides a risk-management reference for evaluation and lifecycle review.
  The examples claim neither NIST conformance nor risk elimination.

## Reuse across the kit

| Existing vocabulary | AI extension relationship |
| --- | --- |
| Core actors/services/stores | Reuses responsibility colors and native editing; adds model, context, retrieval and tool roles |
| C4 boundaries and relationships | AI cards can describe internals of a C4 container; no automatic semantic synchronization |
| UML2 interactions/state behavior | Use UML2 for formal sequence or state semantics; AI edges describe architectural contracts |
| Security policies/trust boundaries | Policy gates and untrusted content complement security review, without replacing threat modeling |
| Cloud deployment scopes | A model endpoint or vector index can map to Cloud infrastructure, without assuming a provider or location |

## Explicit exclusions

No executable training pipeline, actual inference service, credentials, dataset,
provider SDK, agent runtime, protocol implementation, autonomous action or cloud
resource is delivered. No drawn policy guarantees prompt-injection resistance,
privacy, factuality, legal compliance or tenant isolation. Examples use fictional
MATIOS services and intentionally expose review decisions. Mathematical model
architectures, robotics control and provider-specific model catalogs are outside
this preview. The original Core/C4 assets and previous optional modules retain
their identities and packaged bytes.
