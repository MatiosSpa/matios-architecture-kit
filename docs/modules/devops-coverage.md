# DevOps coverage and design contracts

The optional provider-neutral MATIOS vocabulary covers source controls, builds,
delivery and operational change. It reuses the Signature card/container system,
inline vector glyphs, native orthogonal connectors and EN/ES/PT metadata.
Inventory: 55 component kinds, six scopes and 13 relationships; 148 palette entries.

## Scenario matrix

Each scenario has EN/ES/PT and light/dark variants (96 native examples).

| View | Scenario | Review focus |
| --- | --- | --- |
| Source | reviewed-merge | Review the exact revision and validate the queued merge candidate |
| Source | untrusted-ci | Isolate external code; do not grant privileged execution from test output |
| Source | dependency-control | Lock inputs, inventory components, review policy exceptions |
| Source | reusable-workflows | Pin automation revisions and restrict caller permissions |
| Build | build-test-package | Test produced bytes; isolate cache writers; retain immutable outputs |
| Build | artifact-attestation | Verify digest, signature, builder and expected build policy |
| Build | oidc-delivery | Validate job claims before issuing scoped temporary access |
| Build | iac-plan-apply | Review a saved plan, serialize state access and reject stale execution |
| Delivery | immutable-promotion | Promote the same digest across environments |
| Delivery | gitops-reconciliation | Pull desired state; observe actual state; reconcile continuously |
| Delivery | blue-green-release | Separate preview traffic from production switching and recovery |
| Delivery | canary-analysis | Route 90/10 example traffic; analyze evidence before advancing |
| Operations | feature-flag-release | Separate deployment from exposure and authorization |
| Operations | expand-contract-schema | Expand, validate, migrate, reconcile, then contract |
| Operations | ephemeral-preview | Bound identities/data/lifetime and verify cleanup |
| Operations | release-recovery | Approve compatible recovery and verify effective results |

## Native semantics

Connectors have explicit source/target semantics and remain editable. A `read`
edge represents a fetch request where it points from consumer to source; an
`artifact` or `commit` return edge identifies the corresponding content transfer.
`evidence` carries observations rather than execution authority. `approved` and
`rejected` are decision outcomes. `deploy`, `control`, `reconcile` and `rollback`
are actions, while `traffic` represents application requests.

The GitOps example draws the pull request and returned desired revision on
separate lanes. Blue-green depicts blue serving production before promotion,
green receiving preview traffic and an approved control instruction to select
green; the recovery instruction restores blue when compatible. The canary 90/10
split is an illustrative step, not a universal rollout policy. Real thresholds,
minimum sample size, analysis windows and failure handling require implementation.

Scopes are native containers for reviewed integration, untrusted CI, isolated
build work, a production environment, coexisting revisions and an infrastructure
workspace. They express logical responsibility; drawing a boundary does not
implement isolation, permissions or networking.

## Primary references

- [GitHub secure use](https://docs.github.com/en/actions/reference/security/secure-use):
  motivates untrusted-code isolation, pinned automation and least privilege.
- [GitHub OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect):
  separates workflow identity, provider trust validation and temporary access.
- [SLSA 1.2 artifact verification](https://slsa.dev/spec/v1.2/verifying-artifacts):
  informs the explicit digest, signature and trusted-builder checks. These diagrams
  do not claim attainment of a SLSA level.
- [OpenGitOps principles 1.0](https://opengitops.dev/): desired state is declarative,
  versioned, automatically pulled and continuously reconciled.
- [Argo Rollouts blue-green](https://argo-rollouts.readthedocs.io/en/stable/features/bluegreen/):
  informs preview versus active traffic and retention during selector propagation.
- [Argo Rollouts canary](https://argo-rollouts.readthedocs.io/en/stable/features/canary/):
  distinguishes traffic routing from approximate replica ratios.
- [Terraform plan](https://developer.hashicorp.com/terraform/cli/commands/plan) and
  [state locking](https://developer.hashicorp.com/terraform/language/state/locking):
  support reviewed saved plans, sensitive plan handling and backend-dependent locking.

These sources inform architecture examples; vendor-specific configuration and
feature support must be checked for an actual deployment. The scenarios are
original illustrative compositions rather than copies of vendor diagrams.

## Reuse and exclusions

Core/C4 describe system context and containers; UML2 models detailed behavior;
BPMN expresses business-process coordination; Security covers threat and access
models; Cloud describes infrastructure; Data covers data-platform mechanics;
AI covers model and agent architecture. DevOps connects reviewed changes to
verified releases, without replacing those modules or depending on their palettes
at editor runtime. Python generators reuse their native geometry implementation.

Excluded: executable workflow YAML, Terraform plans, shell commands, credentials,
account access, deployments, production traffic changes, vulnerability assessment,
license certification, exhaustive pipeline products and guaranteed recovery.
Integration and Observability remain separate planned modules.
