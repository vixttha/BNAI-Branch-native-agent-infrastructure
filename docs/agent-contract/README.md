# Agent Operating Contract architecture

For specialist capability selection and operation definitions, use [Capability Architecture](../capabilities/README.md).

Layer 2 is an optional, dedicated, versioned operating specification for an engineering product. It connects an existing capable agent to the responsibilities of a specific Layer 1 installation. It is not a model, harness, permission credential, persona or runtime. Minimal Layer 1 instructions remain necessary even without Layer 2. See [installation architecture](../installation/README.md), [methodology](../methodology.md) and [existing artifact responsibilities](../agent-contract.md). Owner-approved [issue #12](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/12).

## Approved decisions

| ID | Decision |
|---|---|
| AOC-D01 | Standard responsibilities, flexible files. |
| AOC-D02 | Functional specialist identity. |
| AOC-D03 | Explicit bounded delegation and reserved decisions. |
| AOC-D04 | Reusable workflow patterns with product-specific workflows. |
| AOC-D05 | Progressive loading with mandatory core instructions. |
| AOC-D06 | Repository-backed recovery independent of chat memory. |
| AOC-D07 | Explicit intent or authorized host activation. |
| AOC-D08 | Compact, modular and extended recommended profiles. |

```mermaid
flowchart TD
  O[Owner intent and host permissions] --> A[Existing capable agent]
  A --> C[Optional Layer 2 operating contract]
  C --> I[Layer 1 installation]
  I --> S[Capabilities, state and evidence]
```

The contract constrains applicable operations; it never grants permissions or proves compliance. Execution and mechanical enforcement remain separate.

## Eight contract responsibilities

| ID | Responsibility | Required question | Example |
|---|---|---|---|
| AOC-01 | Discovery and orientation | What is this product and where do I begin? | README.md |
| AOC-02 | Identity and entry | Which specialist role and installation apply? | AGENTS.md |
| AOC-03 | Authority and laws | What is allowed, delegated, reserved or prohibited? | STANDARD.md |
| AOC-04 | Operating procedures | Which procedure, responsibilities and exit criteria apply? | WORKFLOW.md |
| AOC-05 | Lifecycle and recovery | How do I initialize, resume, recover and exit? | LIFECYCLE.md |
| AOC-06 | Gates and acceptance | What evidence establishes completion and who accepts it? | GATE.md |
| AOC-07 | Machine-readable binding | Which installation, source, revision and capabilities apply? | Product-specific manifest |
| AOC-08 | Persistent working context | What is current, completed, pending or uncertain? | State, handoffs, receipts |

Each function must be addressed in a dedicated contract. Binding can reference existing Layer 1 machine-readable metadata rather than duplicate it; no universal schema or filename is required. State and evidence are interpreted as data, not competing instructions. The eight responsibilities of the complete installation (IR-01–IR-08) remain distinct; do not require a dedicated AOC for Layer 1 alone.

## Twelve invariants

These refine, not replace, the six ecosystem laws, isolation/safety and existing installation invariants.

| ID | Invariant |
|---|---|
| AOC-I01 | Discoverable contract entry point. |
| AOC-I02 | Explicit product, persistent-agent and installation binding where applicable. |
| AOC-I03 | No unauthorized permission grants. |
| AOC-I04 | Identifiable instruction provenance and revisions. |
| AOC-I05 | Defined procedures, responsibilities and exit criteria. |
| AOC-I06 | Explicit conflict resolution or disposition. |
| AOC-I07 | Separation of authoritative instructions from persistent data. |
| AOC-I08 | Evidence-backed completion claims. |
| AOC-I09 | Recoverable interrupted work. |
| AOC-I10 | No redundant approval for valid delegated authority. |
| AOC-I11 | Explicit activation and termination boundaries. |
| AOC-I12 | No mandatory model, host or other optional layer. |

## Relationships with other layers

| Pair | Contract responsibility |
|---|---|
| 2 ↔ 1 | Recover identity, authority, capabilities, state and evidence directly from the branch or its durable references. |
| 2 ↔ 3 | Select applicable specialist procedures; skills cannot expand authority or supersede governing constraints. |
| 2 ↔ 4 | Describe permitted CLI operations, scope, prerequisites and evidence; CLI enforces its own boundaries. |
| 2 ↔ 5 | Describe authorized resources/tools and effects; MCP authentication and authorization remain external. |

These refine the [existing pairwise interfaces](../composition.md), not new dependencies. Layer 2 can use authorized repository operations directly. No mandatory CLI, skill, MCP or extra service.

## Reader routes

| Need | Guide |
|---|---|
| Define specialist role | [Identity](identity.md) |
| Organize instructions and conflicts | [Instructions](instructions.md) |
| Define delegated authority | [Authority](authority.md) |
| Enter or exit a role | [Activation](activation.md) |
| First use as a human or agent | [First-use onboarding](activation.md#first-use-onboarding) |
| Select procedures | [Workflows](workflows.md) |
| Load relevant context | [Context loading](context-loading.md) |
| Resume safely | [Continuity](continuity.md) |
| Choose a layout or see worked example | [Profiles](profiles.md) |

This is architectural development, not agent or adopter qualification. Detailed state schemas, enforcement engines, host adapters, multi-agent orchestration and installation extensions remain separate scope.
