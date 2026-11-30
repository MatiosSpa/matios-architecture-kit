# Security coverage and semantics

The optional module uses **MATIOS Signature** to express defensive security design
reviews. It contains 55 shape kinds, ten connector kinds and 130 light/dark palette
entries. Labels support EN/ES/PT and the PT-BR alias. Sixteen scenarios produce
96 examples. This is a custom drawing vocabulary, not an official security notation.

## Four review views

| View | Scenario IDs | Review purpose |
| --- | --- | --- |
| Threats | `threat-model`, `stride-analysis`, `attack-tree`, `risk-treatment` | Decompose data flows, identify threats, examine alternatives and record treatment evidence |
| Identity | `identity-lifecycle`, `authorization-code`, `passkey-authentication`, `access-policy` | Provision/revoke identities, review protocol boundaries and enforce contextual permissions |
| Zero Trust | `zero-trust`, `service-mtls`, `network-segmentation`, `secret-rotation` | Separate policy and data paths, establish workload identity, restrict crossings and rotate credentials |
| Operations | `detection-pipeline`, `incident-response`, `recovery-assurance`, `software-supply-chain` | Triage evidence, respond, test recovery and verify software origin/integrity |

## Symbols and relationships

The [palette inventory](../../src/Matios.Architecture.Kit.Security/CATALOG.md) lists
every stable identifier. Role accents distinguish systems (blue), identity and
policy (purple), controls/data (teal), infrastructure (cyan), threats (red) and
review evidence (amber). Meaning also appears in text and glyphs, not color alone.
Badges use self-contained vector paths. Decorative cells cannot receive connectors.

Trust boundaries and security zones are native containers with separate labels.
A boundary identifies a change in trust assumptions; a zone groups responsibility
and does not itself confer trust. DFD processes, external entities and stores use
simple distinct native outlines. Attack-tree diamonds carry explicit AND/OR text:
AND requires all children; OR requires any child. Dependency arrows point from a
goal toward the conditions it requires; they are not network traffic.

| Connector | Meaning |
| --- | --- |
| Data flow | Directed transfer of data; label the protocol and protection assumptions |
| Request / response | Directed request or reply; dashed open responses remain distinct |
| Control plane | Directed policy/configuration or explicitly documented review-step order |
| Identity flow | Identity/credential-related exchange; label exactly what is transmitted |
| Telemetry | Observed events/signals; not an authorization grant |
| Threatens | Threat toward affected asset |
| Mitigates | Candidate control toward the threat it reduces |
| Depends on | Goal or design element toward its prerequisite |
| Association | Undirected explanatory relationship |

All connectors are native and accept waypoints. Sample relationships retain actual
source/target IDs. Protocol arrows connect to editable lifelines; their explanatory
labels are separate editable cells. Move a complete protocol group when rearranging
that view, or reposition its labels after changing lifeline spacing.

## Primary references and deliberate choices

- [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final): the Zero Trust
  example separates policy engine (PE), policy administrator (PA) and enforcement
  point (PEP). PE + PA constitute the logical decision point. The data path passes
  through PEP; location alone grants no trust. mTLS authenticates peers, while
  application authorization still determines permitted actions.
- [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html):
  DFD boundaries and the six STRIDE prompts support threat discovery. The example
  threat/control pairs are illustrative, not exhaustive. Risk treatment remains
  qualitative; no fabricated numerical likelihood or acceptance is supplied.
- [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) and
  [RFC 7636](https://www.rfc-editor.org/rfc/rfc7636.html): the public-client example
  uses authorization code with PKCE S256. The verifier reaches only the token
  exchange; tokens do not appear in redirect URLs. TLS, exact redirect matching,
  state/issuer checks and resource authorization are explicit. OAuth is not by
  itself a login protocol. Refresh, client authentication and OIDC are out of scope.
- [W3C WebAuthn Level 2](https://www.w3.org/TR/webauthn-2/): the authentication
  example assumes a registered credential and requires user verification. The
  relying party checks challenge, origin, RP ID hash, signature and required flags.
  Private keys are not transmitted. Registration, recovery and sync-provider
  security are separate concerns; the example does not classify every passkey as MFA.
- [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html):
  the access-policy view checks each resource/action request and denies by default.
  Role membership is narrowed by trusted context. Evaluation errors cannot create
  access. Identity disablement is accompanied by session/grant revocation review.
- [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html):
  the credential lifecycle separates creation, consumer switch, verification and
  old-value revocation. Normal rotation and emergency revocation differ. Secret
  values are absent from logs and examples; this is not an encryption-key migration.
- [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final): preparation,
  detection, response, recovery and improvement inform the incident review.
  The example is an original review workflow, not a reproduction of a NIST lifecycle.
  Containment requires accountable decisions; evidence work may occur concurrently.

The recovery and supply-chain examples are original review checklists: test actual
restoration and key access; distinguish inventory, provenance and vulnerability
assessment. Neither a signature nor an SBOM proves that an artifact is safe.

## Reuse and preservation

Core/C4 actors, services, data stores and boundaries remain available unchanged.
Security adds explicit roles for trust, policy, credentials, threats and evidence.
UML2 may describe implementation structure or detailed sequences; BPMN may describe
organizational workflows. These remain independent palettes, with no shared runtime
state or synchronized semantic model. Development utilities are shared without
regenerating any previous module or original installer.

## Exclusions and acceptance

No runtime controls, protocol stack, compliance claim, quantified risk model,
exploitation procedure, real credentials or connection to external accounts is
provided. DRAWIO/XML represents editable geometry, not executable security policy.
Source-backed examples still require review for the actual system being designed.
Official Draw.io CLI exports establish rendering evidence; the interactive
Desktop/web import, edit, language and save/reopen matrix is a separate gate.
