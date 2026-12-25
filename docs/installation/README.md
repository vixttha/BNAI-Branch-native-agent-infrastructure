# Installation architecture

For IR-08, use [Installation Lifecycle Architecture](../installation-lifecycle/README.md). Its five descriptive states and separate activities refine the existing vocabulary without replacing it.

For IR-03, use [Capability Architecture](../capabilities/README.md).

Layer 1 design guidance, not an installer, universal schema or mandatory runtime. Use with the [design methodology](../methodology.md), [definition](../definition.md), [Layer 1 recipe](../layers/01-persistent-branch.md) and [principles](../principles.md). Owner-approved [issue #8](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/8).

## Approved design decisions

| ID | Decision |
|---|---|
| IA-D01 | Dedicated independent branch is canonical. |
| IA-D02 | Standard identity responsibilities, flexible file formats. |
| IA-D03 | Branch discovery and metadata; optional catalog. |
| IA-D04 | Recommended directory patterns, not mandatory paths. |
| IA-D05 | Pinned source branches, tags and packages. |

## Entity boundaries

| Entity | Responsibility |
|---|---|
| Reference | BNAI architectural methodology; not an installation. |
| Product | Stable product identity and declared product version. |
| Agent | Where a persistent agent exists: stable agent identity and declared architecture type, distinct from product, installation, functional role and execution context. |
| Source | Product source repository and exact immutable source revision. |
| Distribution | Authorized release/origin and exact source or artifact identity, provenance and rights. |
| Package | Where defined: versioned selected content set, package identity and exact manifest/content digest. |
| Documentation | If separately versioned: exact documentation revision or version; may evolve independently of the package. |
| Installation | Durable adopter-bound instance with stable identity, canonical branch and independent state. |
| Host repository | Adopter repository identity and observed host branch/revision. |
| Target | Authorized operation repository/ref and observed baseline revision. |
| Schema | Where machine-readable metadata is used: format identity and schema version. |
| State | When persistent adopter state exists: canonical location and observed revision or digest. |
| Execution environment | Authorized host or compute, independent of architecture. |

These are distinct semantic identities, not a required manifest schema or mandatory set of files; not every product defines a persistent agent, separate package, documentation version or schema, or maintains external state. One physical commit or artifact may satisfy more than one role when evidence proves they are identical; record the roles separately rather than infer equivalence. In particular, a source commit does not prove an authorized distribution, a package version does not identify its documentation revision, and the host repository's main revision is not the installed branch head or adopter-state revision. Use the existing [identity responsibilities](identity.md) and [discovery process](discovery.md). A persistent agent identity, when present, is distinct from its product, installation, functional role, model, host/session and operation target. Apply [AIBCR-001](identity.md) and the [branch-purpose classifications](branch-patterns.md); these specialize IR-01 discovery and IR-02 identity without creating a new installation responsibility or universal schema.

```mermaid
flowchart TD
  P[Reusable source product] --> D[Pinned distribution]
  D --> A[Project A dedicated installation]
  D --> B[Project B dedicated installation]
  A --> EA[Authorized execution]
  B --> EB[Authorized execution]
```

A common distribution does not share adopter state, credentials or authority. BNAI does not centrally operate installations.

## Eight installation responsibilities

| ID | Responsibility | Required function | Illustrative artifact |
|---|---|---|---|
| IR-01 | Discovery | Explain purpose and operating entry points | README.md |
| IR-02 | Identity | Bind product, persistent agent where present, distribution, installation and adopter | install-manifest.json |
| IR-03 | Capabilities | Versioned engineering operations or procedures | capabilities/ |
| IR-04 | Configuration | Adopter settings, scope and authorization references | configuration/ |
| IR-05 | Persistent state | Recoverable adopter records or durable references | state/ |
| IR-06 | Verification | Applicable checks, criteria and verification path | tests/ |
| IR-07 | Evidence | Durable revision-bound outcomes and receipts | evidence/ |
| IR-08 | Lifecycle | Initialization, maintenance, recovery and retirement | lifecycle/ |

All functions must be addressed, not necessarily by eight files. A verification path is required, not an always-running job; an initialized installation may have empty state and no executed receipts yet. These responsibilities cover the complete installation, not the eight distinct responsibilities of the optional [agent operating contract](../agent-contract.md). They are not new layers.

## Installation invariants

These refine the existing six laws and isolation/safety principles, not replace them.

| ID | Invariant |
|---|---|
| IA-01 | Recoverable installation identity. |
| IA-02 | Distinguishable source product and adopter installation identities. |
| IA-03 | No transfer of unrelated adopter state. |
| IA-04 | Authority is not inferred from branch ownership or metadata. |
| IA-05 | Discoverable operating entry point. |
| IA-06 | Identifiable canonical state location or durable binding. |
| IA-07 | Explicit product and adopter ownership boundaries. |
| IA-08 | Upgrades preserve applicable adopter state and historical evidence, or explicitly migrate under approval. |
| IA-09 | Layers 2–5 remain independently optional. |
| IA-10 | Recoverable lifecycle and verifiable execution path. |
| IA-11 | Persistent agent architecture identity and relevant branch purposes remain explicit and distinct from product, installation, functional role, host/session, target, discovery status and authority. |

## Lifecycle vocabulary

| State or activity | Meaning |
|---|---|
| Planned | Design approved or proposed; no installation claim. |
| Initialized | Branch, identity and initial state established; not automatically qualified. |
| Active | Owner authorizes operation within verified scope. |
| Suspended | New operations restricted; records and recovery path retained. |
| Retired | Operation ended; retain history and successor or no-successor notice. |
| Upgrading | Bounded activity against existing installation; revalidate affected interfaces. |
| Recovery | Bounded reconciliation or restore; resume only with verified state and authority. |

Descriptive vocabulary, not a mandatory state machine. Activation, suspension, resumption and retirement require applicable authority. Upgrade or branch rename need not change installation identity. Retirement is not deletion. See [lifecycle and recovery](../lifecycle-guide.md).

## Reader routes

| Need | Guide |
|---|---|
| Choose topology | [Branch patterns](branch-patterns.md) |
| Identify source and installation | [Identity](identity.md) |
| Identify agent architecture and branch purposes | [Identity](identity.md) · [Branch patterns](branch-patterns.md) |
| Protect adopter records | [Ownership](ownership.md) |
| Adopt a distribution | [Distribution](distribution.md) |
| Locate installation | [Discovery](discovery.md) |
| Decide whether initialization is safe | [Discovery](discovery.md) · [Initialization](../installation-lifecycle/initialization.md) |
| Select a layout | [Profiles](profiles.md) |

Layouts and manifests are illustrative. No actual installation, behavioral trial or cross-harness result is claimed. Detailed state algorithms, migrations, adapters and shared-branch extensions remain future scope.

For coexistence and cooperation of independently bound installations, see [Multi-Installation Architecture](../multi-installation/README.md).

For practical human/agent adoption see [Installation Workflows & Portable Manifests](../installation-workflows/README.md). Existing identities, invariants and profiles remain unchanged.

For assessment of applicable responsibilities use [Reusable Adopter Conformance](../adopter-conformance/README.md). Installation architecture and identity requirements remain unchanged.

See the [installation home proposal](homes.md) for the dedicated, default and local profiles and their recovery checks. Existing branch requirements remain in force.
