# Specification guide

## Explanation
[Definition and boundaries](definition.md) · [Five-layer architecture](architecture.md) · [Principles](principles.md).

## How-to guides

| Goal | Guide |
|---|---|
| Design and adopt a minimal product | [Practical walkthrough](minimal-product-walkthrough.md) |
| Design an installation from requirements | [Design methodology](methodology.md) |
| Design a permanent product installation | [Installation architecture](installation/README.md) |
| Design persistent state and recovery | [Persistent State Architecture](persistent-state/README.md) |
| Design reusable capabilities | [Capability Architecture](capabilities/README.md) |
| Build a persistent branch | [Layer 1](layers/01-persistent-branch.md) |
| Define an agent contract | [Agent Operating Contract architecture](agent-contract/README.md) · [Layer 2](layers/02-agent-contract.md) |
| Package specialist skills | [Layer 3](layers/03-skills-plugins.md) |
| Expose deterministic commands | [Layer 4](layers/04-cli.md) |
| Expose MCP tools | [Layer 5](layers/05-mcp.md) |
| Evolve an installation | [Installation Lifecycle Architecture](installation-lifecycle/README.md) |
| Upgrade or recover | [Lifecycle and recovery](lifecycle-guide.md#upgrade-preflight) |
| Choose compute | [Execution profiles](execution.md) |

## Reference
[All compositions](composition.md#all-layer-1-compositions) · [Pairwise interactions](composition.md#all-ten-pairwise-interaction-contracts) · [Illustrative interface](interface-example.md) · [Agent contract artifacts](agent-contract.md) · [Source example catalog](../examples/README.md) · [Primary sources](sources.md).

## Qualification
[Real-world product and workflow assessment](qualification/v0.0.0.3.17/real-world-assessment.md) — bounded historical evidence and practical guidance refinements, not advanced qualification.
[15 reference qualification journeys](qualification-journeys.md) — evidence requirements, failure cases and execution boundaries. [Issue #6 checkpoint record](qualification/v0.0.0.3.2/disposition.md) — methodology development, exploratory review and deferred formal trial record.

## Maintain the specification
[Locked documentation strategy](documentation-strategy.md) · [Contributions](../CONTRIBUTING.md) · [Version history](../CHANGELOG.md) · [Home](../README.md).

Read [Multi-Installation Architecture](multi-installation/README.md) for independent installation cooperation, relationships, authority and recovery.

For human/agent adoption and portable manifests read [Installation Workflows & Portable Manifests](installation-workflows/README.md).

For scoped adopter assessment read [Reusable Adopter Conformance](adopter-conformance/README.md).

For bounded development plans and evidence-bound acceptance read [Development Planning & Acceptance Architecture](development-planning/README.md).

For host-native entry, portable instructions, capability mapping and continuity across harnesses read [Cross-Harness Portability Architecture](cross-harness/README.md).

For applying existing architectural responsibilities to product designs, use [Reusable Implementation Patterns](implementation-patterns/README.md).

## Task routes

For operational BNAI use start with the four pinned documents in [AGENTS](../AGENTS.md); apply [context loading](agent-contract/context-loading.md). Read all applicable dependencies, target rules, authority and state before action. Routes are illustrative starting points, not exhaustive checklists.

| Goal | Additional reference starting points | Required task evidence |
|---|---|---|
| Explain BNAI (non-operational) | [Home](../README.md), [Standard](../STANDARD.md), applicable explanation | Reference pin; no activation or write implied |
| Design/adopt a minimal product | [Walkthrough](minimal-product-walkthrough.md), applicable installation guides | Source/target pins, rights, scope, preview and authority |
| Review a product | [Architecture](architecture.md), [composition](composition.md), [execution](execution.md), relevant layer guides | Target pin, instructions, scope, permissions, observations |
| Develop a version | [Development planning](development-planning/README.md), [methodology](methodology.md), affected guides | Approved plan, current issue/state, candidate and regression evidence |
| Recover work | [Persistent state](persistent-state/README.md), [continuity](cross-harness/continuity.md), [lifecycle](../LIFECYCLE.md) | Current authority, actual outstanding effects, revisions, handoff |
| Coordinate products | [Multi-installation](multi-installation/README.md), [capabilities](capabilities/README.md) | Independent pinned identities, contracts, authority and state |
| Merge approved candidate | [Completion gates](development-planning/gates.md), [lifecycle](../LIFECYCLE.md) | Exact candidate/base, specific approval, current CI and review, actual integration evidence |

Resolve applicable dependencies before effects. No mandatory registry, CLI, MCP or paid service. [Maintainer history](../MAINTAINER-HISTORY.md) is non-operative historical evidence, retrieved only when relevant. Current plan and actual state govern.
