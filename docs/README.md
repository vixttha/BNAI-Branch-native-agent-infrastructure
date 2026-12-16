# Specification guide

## Explanation
[Definition and boundaries](definition.md) · [Five-layer architecture](architecture.md) · [Principles](principles.md).

## How-to guides

Choose the [practical adoption foundation](methodology.md#practical-adoption-foundation) by actual goal: [first-use onboarding](agent-contract/activation.md#first-use-onboarding), [product construction](implementation-patterns/selection.md#practical-product-construction), [distribution preparation](installation/distribution.md#practical-distribution-preparation-and-adoption), [independent adoption](installation-workflows/shared-workflow.md#practical-independent-adoption) or [task readiness](cross-harness/capability-mapping.md#practical-task-readiness). Explanation is non-operational; advisory review defaults to read-only; authorized work follows the current assignment and actual facilities. No reference installation required.

| Goal | Guide |
|---|---|
| Design and adopt a minimal product | [Practical walkthrough](minimal-product-walkthrough.md) |
| Apply BNAI to engineering or design an installation | [Practical engineering](methodology.md#apply-the-methodology-to-actual-work) · [Design methodology](methodology.md) |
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

## Responsibility and authority routes

For operational BNAI, [AGENTS](../AGENTS.md) governs activation/context, [STANDARD](../STANDARD.md) governs architectural invariants, [WORKFLOW](../WORKFLOW.md) governs sequential work responsibilities and [GATE](../GATE.md) governs reference acceptance. Detailed guides elaborate these responsibilities; read all applicable governing dependencies. These are responsibility owners, not a new precedence system: owner scope, actual permissions and host/target rules still apply. Resolve contradictions before affected actions; history and examples grant no authority. Dated checkpoint dispositions in guides describe their original scope, not today's assignment, issue status or qualification.

| Responsibility | Detailed guide |
|---|---|
| Independent cooperation and relationships | [Multi-Installation Architecture](multi-installation/README.md) |
| Human/agent adoption and manifests | [Installation Workflows & Portable Manifests](installation-workflows/README.md) |
| Scoped assessment | [Reusable Adopter Conformance](adopter-conformance/README.md) |
| Bounded plans and acceptance | [Development Planning & Acceptance Architecture](development-planning/README.md) |
| Host entry, binding and continuity | [Cross-Harness Portability Architecture](cross-harness/README.md) |
| Apply existing responsibilities | [Reusable Implementation Patterns](implementation-patterns/README.md) |


## Task routes

For operational BNAI start with the four pinned documents in [AGENTS](../AGENTS.md); apply [context loading](agent-contract/context-loading.md). Read all applicable dependencies, target rules, authority and state before action. Routes are illustrative starting points, not exhaustive checklists.

| Goal | Additional reference starting points | Required task evidence |
|---|---|---|
| Explain BNAI (non-operational) | [Home](../README.md), [Standard](../STANDARD.md), applicable explanation | Reference pin; no activation or write implied |
| Start or resume using BNAI | [First-use onboarding](agent-contract/activation.md#first-use-onboarding), [context loading](agent-contract/context-loading.md), [continuity](agent-contract/continuity.md), applicable authority and host guides | Actual intent, reference/target pins, governing dependencies, scope and access, first useful result or specific blocker; no new onboarding gate |
| Orient to a repository | [Repository orientation](agent-contract/context-loading.md#orient-to-the-repository) | Task-relevant target pin, purpose, structure, governing context, relevant state/capabilities and limitations; no extra gate |
| Manage context and continue work | [Context intelligence](agent-contract/context-loading.md#context-intelligence), [practical assignment continuity](agent-contract/continuity.md#practical-assignment-continuity) | Relevant current authority, pins, evidence, unfinished work and limitations; no mandatory handoff or meta prompt |
| Review a product | [Architecture](architecture.md), [composition](composition.md), [execution](execution.md), relevant layer guides | Target pin, instructions, scope, permissions, observations |
| Resolve a routine engineering task | [Practical methodology](methodology.md#apply-the-methodology-to-actual-work), [workflow patterns](agent-contract/workflows.md), affected procedures | Authorized scope, relevant state, sufficient result evidence; no new checkpoint merely for routine work |
| Apply advanced engineering intelligence | [Integrated four-pillar foundation](methodology.md#advanced-engineering-intelligence-foundation), [knowledge](methodology.md#engineering-knowledge-intelligence), [complex reasoning](methodology.md#complex-reasoning-and-decision-intelligence), [execution effectiveness](methodology.md#engineering-autonomy-and-execution-effectiveness), [simplification](methodology.md#apply-simplification-and-optimization); select applicable guides | Actual outcome, material uncertainty/dependencies, proportionate decisions, authorized effects and claim-specific evidence; no new role or gate |
| Interpret and apply engineering knowledge | [Knowledge intelligence](methodology.md#engineering-knowledge-intelligence), [historical decisions](persistent-state/history.md#historical-decision-interpretation), [context intelligence](agent-contract/context-loading.md#context-intelligence) | Relevant pinned claims, supported relationships and rationale, applicability, uncertainty and actionable conclusion; no mandatory new record |
| Resolve a complex engineering decision | [Complex reasoning](methodology.md#complex-reasoning-and-decision-intelligence), applicable contracts and [evidence review](development-planning/evidence-review.md) | Supported causal relationships, feasible alternatives, material uncertainty, authority and original outcome evidence; no new gate |
| Make an engineering decision | [Engineering reasoning](methodology.md#engineering-reasoning-and-decision-making), [pattern selection](implementation-patterns/selection.md) | Relevant objective, evidence, constraints and material rationale; no mandatory decision matrix |
| Design/adopt a minimal product | [Walkthrough](minimal-product-walkthrough.md), applicable installation guides | Source/target pins, rights, scope, preview and authority |
| Construct a functional product | [Practical product construction](implementation-patterns/selection.md#practical-product-construction), [blueprints](implementation-patterns/blueprints.md), [functional evidence](implementation-patterns/verification.md#functional-construction-evidence) | Current product condition, required outcomes, selected responsibilities, actual implementation, applicable evidence and independent source/distribution boundaries; no mandatory template or new gate |
| Design and develop a product | [Product development](methodology.md#product-design-and-development), [requirements](development-planning/requirements-scope.md), [work packages](development-planning/work-packages.md), applicable architecture and verification guides | Actual purpose, required outcomes, feasible design, authorized scope and sufficient implementation evidence; no mandatory product template |
| Prepare independent distribution or adoption | [Current product adoption entry](installation/distribution.md#current-product-adoption-entry), [distribution preparation](installation/distribution.md#practical-distribution-preparation-and-adoption), [practical adoption](installation-workflows/shared-workflow.md#practical-independent-adoption), [material selection](installation-workflows/distribution-manifest.md#practical-material-and-record-selection), [readback](installation-workflows/recovery-verification.md#practical-adoption-evidence) | Product-owned current status and supported route, actual reusable source, trusted exact distribution, rights, selected files, authorized target/baseline, preservation and actual scoped evidence; no automatic publication or activation |
| Adopt an existing product | Start from the product's [current adoption entry](installation/distribution.md#current-product-adoption-entry), then use [installation workflows](installation-workflows/README.md), [distribution](installation/distribution.md) and [conformance](adopter-conformance/README.md) | Supported distribution and route, trusted source, exact target/baseline, reuse rights, selected material, preview and authority, actual readback and scoped evidence |
| Develop a version | [Development planning](development-planning/README.md), [methodology](methodology.md), affected guides | Approved plan, current issue/state, candidate and regression evidence |
| Utilize engineering capabilities | [Intelligent capability utilization](methodology.md#intelligent-capability-utilization), [discovery](capabilities/discovery.md), [composition](capabilities/composition.md), [execution models](capabilities/execution-models.md), applicable contracts and authority | Task-relevant pinned definitions, actual readiness, sufficient selected operations, verified neutral exchange and objective evidence; no mandatory registry or combination library |
| Coordinate products | [Multi-installation](multi-installation/README.md), [capabilities](capabilities/README.md) | Independent pinned identities, contracts, authority and state |
| Assess operational environment readiness | [Task readiness](cross-harness/capability-mapping.md#practical-task-readiness), [environment selection](cross-harness/execution.md#practical-environment-readiness), [continuation](cross-harness/continuity.md#practical-continuation-after-environment-change), applicable authority and verification | Actual task, exact bindings, facilities, permissions, sufficient mapping, execution evidence or precise blocker; no mandatory new tool or gate |
| Advance an authorized assignment to completion | [Execution effectiveness](methodology.md#engineering-autonomy-and-execution-effectiveness), [authority](agent-contract/authority.md), [continuity](agent-contract/continuity.md), applicable gates | Actual unfinished obligations, current authority, next useful action, pending effects, sufficient outcome evidence or precise blocker; no new workflow |
| Resolve an execution problem | [Adaptive execution](methodology.md#adaptive-execution-and-problem-resolution), [failure semantics](capabilities/failures.md), [scoped fallback](cross-harness/execution.md), applicable workflow and verification guides | Actual failure/effects, scoped dependencies, authorized correction or sufficient alternative, affected and required verification; no additional gate |
| Recover work | [Persistent state](persistent-state/README.md), [continuity](cross-harness/continuity.md), [lifecycle](../LIFECYCLE.md) | Current authority, actual outstanding effects, revisions, handoff |
| Improve engineering quality and efficiency | [Quality and efficiency](methodology.md#engineering-quality-and-efficiency), [simplification](methodology.md#apply-simplification-and-optimization), [selection](implementation-patterns/selection.md), [verification](implementation-patterns/verification.md), [evidence and review](development-planning/evidence-review.md) | Actual required outcomes, smallest adequate implementation, meaningful affected and required checks, valid evidence reuse and resource constraints; no mandatory quality framework |
| Improve engineering maturity and ecosystem reliability | [Maturity foundation](methodology.md#engineering-maturity-foundation), [installation continuity](installation-lifecycle/continuity.md), [upgrades](installation-lifecycle/upgrades.md), [maintenance](installation-lifecycle/maintenance.md) | Actual product/installation condition, authorized change or no change, stable installation identity, preservation and applicable evidence; no new layer or gate |
| Maintain or evolve a product | [Product evolution and long-term maintenance](methodology.md#product-evolution-and-long-term-maintenance), [maintenance](installation-lifecycle/maintenance.md), [upgrades](installation-lifecycle/upgrades.md), [pattern evolution](implementation-patterns/lifecycle.md), applicable compatibility and recovery guides | Actual condition, justified change or no change, authorized source/installation boundaries, preservation and affected plus required verification |
| Merge approved candidate | [Completion gates](development-planning/gates.md), [lifecycle](../LIFECYCLE.md) | Exact candidate/base, specific approval, current CI and review, actual integration evidence |

Resolve applicable dependencies before effects. No mandatory registry, CLI, MCP or paid service. [Maintainer history](../MAINTAINER-HISTORY.md) is non-operative historical evidence, retrieved only when relevant. Current plan and actual state govern.
