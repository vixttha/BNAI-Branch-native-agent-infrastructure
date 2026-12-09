# Branch-Native Agent Infrastructure (BNAI)

**An architectural methodology for persistent, composable agent engineering.**

Design and use durable project-bound engineering infrastructure in version-control branches. Preserve context, select relevant capabilities and verify exact revisions without requiring a particular model, harness or provider. The .4 generation emphasizes [practical engineering outcomes](docs/methodology.md#apply-the-methodology-to-actual-work), not new layers or runtime.

**Specification:** v0.0.0.4.7 reference checkpoint · [Version history](CHANGELOG.md) · [PolyForm Strict 1.0.0](LICENSE) · [Reuse terms](NOTICE.md)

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

| Reader goal | Route |
|---|---|
| Understand the category | [Definition and scope](docs/definition.md) |
| Build a minimal product | [Practical Layer 1 walkthrough](docs/minimal-product-walkthrough.md) |
| Design an installation | [Design methodology](docs/methodology.md) · [Installation architecture](docs/installation/README.md) · [Layer composition](docs/composition.md) |
| Design an agent operating contract | [Agent Operating Contract architecture](docs/agent-contract/README.md) |
| Design durable engineering state | [Persistent State Architecture](docs/persistent-state/README.md) |
| Design reusable engineering capabilities | [Capability Architecture](docs/capabilities/README.md) |
| Install a product | [Installation Workflows & Portable Manifests](docs/installation-workflows/README.md) |
| Coordinate independent installations | [Multi-Installation Architecture](docs/multi-installation/README.md) |
| Evolve an installation | [Installation Lifecycle Architecture](docs/installation-lifecycle/README.md) |
| Assess adopter conformance | [Reusable Adopter Conformance](docs/adopter-conformance/README.md) |
| Plan and accept development | [Development Planning & Acceptance Architecture](docs/development-planning/README.md) |
| Operate across agent harnesses | [Cross-Harness Portability Architecture](docs/cross-harness/README.md) |
| Apply reusable implementation patterns | [Reusable Implementation Patterns](docs/implementation-patterns/README.md) |
| Build or maintain a layer | [Implementation and lifecycle guides](docs/README.md) |
| Review a project with an agent | [Agent instructions](AGENTS.md) and [review workflow](WORKFLOW.md) |
| Check laws, evidence or examples | [Standard](STANDARD.md), [acceptance gates](GATE.md), [qualification journeys](docs/qualification-journeys.md), [examples](examples/README.md) |
| Understand or propose changes | [Documentation strategy](docs/documentation-strategy.md), [contribution rules](CONTRIBUTING.md) |

## BNAI Mode

Prerequisites: a compatible agent with authorized read access to this reference and the target repository, and a known target repository/branch. No installation, local shell or runner is needed for an advisory review. Read [AGENTS.md](AGENTS.md) for the four pinned core documents and [applicable task context](docs/README.md#task-routes). Load target instructions, safety dependencies and evidence before action. [Maintainer history](MAINTAINER-HISTORY.md) is not mandatory activation context.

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

VERSION identifies reference content, not approval, integration or publication. Verify actual merge for integrated checkpoints; stable designation and formal release require separate owner decisions. No stable release or universal certification asserted. Improve through real usage; reserve formal qualification for mature, explicitly selected capabilities. See [development and evidence stages](docs/methodology.md#development-and-evidence-stages). [Primary sources](docs/sources.md) · [Security](SECURITY.md) · [Contribute](CONTRIBUTING.md).

## Cite this reference

Use the title *Branch-Native Agent Infrastructure (BNAI)*, the version in [VERSION](VERSION), the full commit SHA actually consulted and its commit-pinned repository URL. No DOI, personal author identity, or formal release is asserted. For reuse, read [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md); source-available does not mean open source.
