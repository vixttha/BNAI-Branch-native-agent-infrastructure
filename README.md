# Branch-Native Agent Infrastructure (BNAI)

**An architectural methodology for persistent, composable agent engineering.**

Design and use durable project-bound engineering infrastructure in version-control branches. Preserve context, select relevant capabilities and verify exact revisions without requiring a particular model, harness or provider. Use the [practical engineering outcomes](docs/methodology.md#apply-the-methodology-to-actual-work) guidance, not new layers or runtime.

**Specification:** v0.0.0.7.1 development candidate (main remains v0.0.0.7 until separately approved integration) · [Version history](CHANGELOG.md) · [PolyForm Strict 1.0.0](LICENSE) · [Reuse terms](NOTICE.md)

[Read the specification](docs/README.md) · [Review a project with BNAI](AGENTS.md) · [Explore source examples](examples/README.md)

## The architecture

```mermaid
flowchart TD
  L2[2 · Agent operating contract] --- L1[1 · Persistent branch infrastructure]
  L3[3 · Skills and plugins] --- L1
  L4[4 · LLM-first CLI] --- L1
  L5[5 · MCP connectivity] --- L1
```

Layer 1 is required; each of Layers 2–5 is independently optional. Lines show possible composition, not dependency order. Execution, security and evidence apply across the selected layers.

| Layer | Responsibility |
|---|---|
| [1 · Persistent branch infrastructure](docs/layers/01-persistent-branch.md) | Source, installation, state, tests and evidence |
| [2 · Agent operating contract](docs/layers/02-agent-contract.md) | Identity, authority, procedures and recovery |
| [3 · Skills and plugins](docs/layers/03-skills-plugins.md) | Specialist knowledge and distribution |
| [4 · LLM-first CLI](docs/layers/04-cli.md) | Bounded mechanical commands and structured results |
| [5 · MCP connectivity](docs/layers/05-mcp.md) | Typed tools and contextual resources |

Use Layer 1 alone, 1 + 3, 1 + 2 + 4, or any of the [16 possible compositions](docs/composition.md). Minimal identity, authority and recoverability still apply without a dedicated Layer 2. Standard public GitHub-hosted runners are the primary qualification profile; [private, local, cloud and runner-free options](docs/execution.md) are independent of layer selection.

BNAI-derived products must be designed to remain mutually unaware: a compatible operating agent should be able to discover and combine relevant authorized capabilities without intrinsic peer-specific integration. These are architectural requirements, not verified interoperability; practical witnesses remain unexecuted. See [independent product architecture](docs/multi-installation/README.md#independent-product-architecture).

## Start here

Choose your goal:

| Reader goal | Route |
|---|---|
| Understand or use BNAI | [Definition](docs/definition.md) · [Agent instructions](AGENTS.md) · [review workflow](WORKFLOW.md) |
| Build a product | [Construction](docs/implementation-patterns/selection.md#practical-product-construction) · [Patterns](docs/implementation-patterns/README.md) · [Walkthrough](docs/minimal-product-walkthrough.md) · [Methodology](docs/methodology.md) · [Adoption entry requirements](docs/installation/distribution.md#current-product-adoption-entry) |
| Install an existing product | Start with the product's own current adoption entry; then use [BNAI adoption responsibilities](docs/installation-workflows/shared-workflow.md#practical-independent-adoption) · [Workflows](docs/installation-workflows/README.md) · [Installation architecture](docs/installation/README.md) |
| Work or recover across hosts | [Task readiness](docs/cross-harness/capability-mapping.md#practical-task-readiness) · [Cross-harness portability](docs/cross-harness/README.md) |
| Coordinate or maintain products | [Independent installations](docs/multi-installation/README.md) · [Lifecycle](docs/installation-lifecycle/README.md) |
| Plan or verify work | [Development planning](docs/development-planning/README.md) · [Conformance](docs/adopter-conformance/README.md) |
| Explore detailed contracts | [Agent contract](docs/agent-contract/README.md) · [Persistent state](docs/persistent-state/README.md) · [Capabilities](docs/capabilities/README.md) · [Specification guide](docs/README.md) |
| Check rules and evidence | [Standard](STANDARD.md) · [Gates](GATE.md) · [Journeys](docs/qualification-journeys.md) · [Examples](examples/README.md) |
| Improve the reference | [Documentation strategy](docs/documentation-strategy.md) · [Contribution rules](CONTRIBUTING.md) |

## BNAI Mode

[First-use onboarding](docs/agent-contract/activation.md#first-use-onboarding): human goals, agent entry, first result and safe exit.

Explanation needs no activation. Advisory review needs a compatible agent, authorized reference/target read access and a known target repository/branch; no installation, shell or runner. Authorized engineering work additionally needs actual assignment authority, applicable facilities and checks; review access alone grants no write authority. Read [AGENTS.md](AGENTS.md) for the four pinned core documents and [applicable task context](docs/README.md#task-routes). Load target instructions, safety dependencies and evidence before action. [Maintainer history](MAINTAINER-HISTORY.md) is not mandatory activation context.

Copy this instruction into the agent (replace OWNER/REPO and BRANCH):

```text
Use BNAI to review OWNER/REPO at BRANCH.
Read https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure
at an exact main-branch revision. Follow AGENTS.md.
Read-only; report reference and target revisions, detected layers,
findings, evidence, untested claims and owner decisions.
```

First identify both full SHAs, read-only scope and observed layers. Report revisions, scope, permissions, composition, execution profile, evidence, findings and limitations. If required pins or instructions are missing, report the blocker; see [activation and recovery](AGENTS.md) and [lifecycle](LIFECYCLE.md).

One agent follows **Head → Worker → Validate → Internal Auditor → Head**. Say `Turn BNAI off` to exit. `$BNAI` is explicit intent, not a registered universal command. Instructions grant no authority; the owner retains reserved decisions. Valid assignments permit routine work without repeated approval. See [standard](STANDARD.md) and [gates](GATE.md).

## Scope and evidence

BNAI is a reference specification, not an adopter installation, agent harness, runtime, certification body or mandatory product. Converium is a historical ecosystem example, not a required catalog. Do not install BNAI into itself or a project to consult this reference.

| Evidence | Scope |
|---|---|
| [Source observations](examples/README.md) | Exact historical source revisions; not runtime qualification |
| [Structural checks](scripts/check_foundation.py) | Intended documentation checks; consult actual runs |
| [GitHub Actions runs](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/actions) | Check exact candidate or main revision and outcome |
| [Historical trials](docs/qualification/v0.0.0.3.2/README.md) and [real-world assessment](docs/qualification/v0.0.0.3.17/real-world-assessment.md) | Scoped source and prior workflow evidence; formal agent trials and practical independent-product witnesses deferred, unexecuted |

VERSION identifies reference content, not approval, integration or publication. Verify actual merge for integrated checkpoints; stable designation and formal release require separate owner decisions. No stable release or universal certification asserted. Design, implementation, installation, operation and qualification are distinct; formal qualification requires separate authority. See [development and evidence stages](docs/methodology.md#development-and-evidence-stages). [Primary sources](docs/sources.md) · [Security](SECURITY.md) · [Contribute](CONTRIBUTING.md).

## Cite this reference

Use the title *Branch-Native Agent Infrastructure (BNAI)*, the version in [VERSION](VERSION), the full commit SHA actually consulted and its commit-pinned repository URL. No DOI, personal author identity, or formal release is asserted. For reuse, read [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md); source-available does not mean open source or unrestricted copying.
