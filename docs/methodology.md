# Design methodology

BNAI is a way to design reusable project-bound engineering infrastructure, not a way to build or host an AI model. Begin with the owner's engineering problem, not an agent harness or a list of tools. This guide connects the existing [definition](definition.md), [architecture](architecture.md), [composition](composition.md) and [lifecycle](lifecycle-guide.md) into a usable design process. It is guidance, not a mandatory schema or runtime.

## Apply the methodology to actual work

Start with the owner's intended outcome and authorized target, not a deliverable count. Establish what would make the result useful and what is already available. Distinguish a one-time task from a reusable product design: do not create a product, branch or permanent record merely to answer a question or fix a routine defect. Use [existing workflow patterns](agent-contract/workflows.md) and [pattern selection](implementation-patterns/selection.md); the six design responsibilities below apply to product design, not a checklist for every assignment.

Use the current assignment and existing records to continue authorized implementation, diagnose failures and verify the result without repeated approval. Select relevant independent capabilities by actual availability, suitability, permissions and contracts; an existing adequate capability is preferable to duplicating it. Use [selective reuse](implementation-patterns/adaptation.md) and [verification](implementation-patterns/verification.md). No product is required merely because it exists. If an essential capability is missing, resolve or report the affected blocker and continue independent authorized work.

For unfamiliar or changed repository context, use [repository orientation](agent-contract/context-loading.md#orient-to-the-repository) to understand the actual target, purpose, relevant structure, governing instructions, development state and useful capabilities. Establish enough evidence for the task and continue the existing workflow; a routine fix is not an exhaustive repository audit. Reuse existing discovery and recovery responsibilities without adding a mandatory stage or report.

Apply [context intelligence](agent-contract/context-loading.md#context-intelligence) to select, classify and reuse relevant knowledge, compress working context without losing governing requirements or evidence, and refresh only affected observations. Use [practical assignment continuity](agent-contract/continuity.md#practical-assignment-continuity) to resume verified work from existing records across sessions. Do not make a new summary, permanent record or meta prompt a prerequisite for ordinary work; recover current authority and actual effects independently.

Evaluate practical outcomes rather than volume of procedure. Reuse sufficient pinned context and evidence, avoid repeated analysis, duplicate tool calls, unnecessary CI runs and redundant documentation; use existing free infrastructure where suitable and retain all applicable required checks. Consider time, compute and cost within owner constraints. Resource savings and improved agent performance require actual comparable observations; no such gains follow from this guidance alone.

Improve the reference when real engineering evidence reveals a reusable methodology gap; keep product-local defects with their product. Narrow, combine or skip proposed future checkpoints when evidence does not justify them. Existing issue and development records suffice; no mandatory feedback ledger or qualification project.

## Engineering reasoning and decision-making

Use the existing agent's reasoning to turn the owner's objective and [repository understanding](agent-contract/context-loading.md#orient-to-the-repository) into an appropriate engineering action. These responsibilities apply as needed inside existing workflows, not as a new phase, scoring system, required options matrix or decision ledger.

| Responsibility | Practical application |
|---|---|
| Objective | Identify the required outcome, constraints and observable success; distinguish requirements from suggestions and incidental deliverables. |
| Decomposition | Separate symptoms, plausible causes and affected dependencies. Break down complex problems only enough to isolate useful work; inspect actual failure evidence before selecting a correction. |
| Evidence | Distinguish observations, supported inferences, assumptions and unknowns. Prefer relevant current source and execution evidence over guesses; a green unrelated check does not establish correctness. |
| Alternatives | Compare meaningful feasible alternatives when the choice affects the outcome; do not manufacture options for an obvious routine fix. Consider retaining or reusing the existing implementation. |
| Trade-offs | Use [pattern selection](implementation-patterns/selection.md) to weigh correctness, compatibility, maintainability, simplicity, security, performance, time and cost as applicable. Meet mandatory requirements before optimizing preferences. |
| Priorities | Order work by owner objective, material impact and actual dependencies. Address blocking defects and required regressions before dependent work; continue independent authorized work. Optional improvements do not displace the assignment. |
| Autonomy | Make ordinary implementation decisions within valid assignment authority; distinguish delegated details from reserved decisions using [authority](agent-contract/authority.md). Do not expand scope or request redundant approval. |
| Uncertainty | Investigate unknowns that could materially change correctness, effects or authority. For a bounded reversible detail with sufficient evidence and no unresolved prerequisite, choose a reasonable assumption and verify the result. Do not assume missing permission or waive mandatory context. |
| Adaptation | Revise the affected approach when observations contradict it; diagnose and correct within scope, then revalidate affected claims and required checks. Resume rather than restart; changes to approved requirements or reserved effects need applicable authority. |
| Communication | Give the result or recommendation, material rationale, evidence, trade-offs and remaining decisions as applicable. Reuse existing authorized records for durable decisions; no routine decision transcript or new mandatory record. |

Illustrative applications, not executed trials: a failed CI check warrants examining its actual failure and relevant inputs, distinguishing a product defect from a test or environment fault, then correcting the cause and rerunning affected and required checks without weakening acceptance. A small documentation correction needs no manufactured alternatives. For a repeatable inspection, consider existing repository operations before a script or optional interface; use added complexity only when justified. If an optional reviewer is unavailable, evaluate actual required evidence and material findings instead of inventing a blocker. See [verification](implementation-patterns/verification.md). These examples do not establish improved model intelligence or measured engineering performance.

## Product design and development

Turn an engineering idea into useful, maintainable functionality by applying existing [engineering reasoning](#engineering-reasoning-and-decision-making), context intelligence and development planning. Enter at the appropriate point for the actual product: a mature product need not return to idea exploration. These responsibilities are not a mandatory template, fixed sequence, version hierarchy, additional workflow or approval gate.

| Responsibility | Practical application |
|---|---|
| Idea | Identify the actual problem, intended benefit and existing alternatives. Decide whether a reusable product, improvement to an existing product or one-time task is warranted; a proposal is not authority to create a repository. |
| Identity | Establish purpose, intended human or agent consumers, defining responsibilities or pillars and boundaries. Preserve approved identity; do not absorb unrelated functionality merely because it is useful. |
| Requirements | Translate objectives into observable functional outcomes and relevant nonfunctional constraints; separate approved requirements, preferences and speculative improvements. Use [requirements and scope](development-planning/requirements-scope.md). |
| Capabilities | Derive necessary operations or procedures from the purpose, with applicable inputs, effects, outputs and evidence. Use [capability architecture](capabilities/README.md); avoid feature accumulation and unsupported promises. |
| Architecture | Select the smallest adequate components, data ownership, interfaces and relationships; for BNAI-native installations retain Layer 1 and all eight installation responsibilities, with Layers 2–5 independently optional. Distinguish source product, distribution and adopter. |
| Modularity | Separate responsibilities where this improves cohesion, independent change, testing or ownership. Avoid needless fragmentation and intrinsic coupling to unrelated products; retain explicit compatibility for necessary relationships. |
| Technology | Compare suitable languages, formats, libraries, tools and interfaces by requirements, compatibility, maintainability, actual access, licensing, security and cost. Reuse an adequate existing implementation; no mandatory stack. See [pattern selection](implementation-patterns/selection.md). |
| Feasibility | Resolve material technical unknowns using relevant source, authoritative technical references or scoped authorized experiments. Distinguish assumptions, illustrative prototypes and observed results; an experiment does not confer implementation or production authority. |
| Sequencing | Plan useful deliverables around actual prerequisites, risks and product outcomes. Use [work packages](development-planning/work-packages.md); combine or omit unnecessary checkpoints within valid scope, not mandatory requirements. |
| Implementation | Turn approved design into actual functional artifacts. Reuse appropriate existing components and choose ordinary implementation details within authority. Documentation can realize a guidance product, but is not a substitute for required mechanical functionality; reconcile affected documentation with implementation. |
| Integration | Connect only necessary components using explicit compatible contracts. Verify actual interactions, data and effects where required; isolated component success does not prove integrated behavior. No unrelated product installation, update or merge implied. |
| Verification | Derive applicable checks from intended use and requirements, including material failure and regression cases. Match evidence to claims: source consistency, actual operation and behavioral evidence are distinct. Use existing [verification](implementation-patterns/verification.md) and acceptance responsibilities. |
| Usability | Consider how intended humans or agents discover, understand, configure, operate and interpret results. Provide suitable instructions, interfaces and useful failure feedback; a graphical UI, CLI or MCP is optional unless requirements justify it. |
| Completion | Determine whether the approved purpose and applicable requirements are satisfied by sufficient evidence. Resolve material defects and required missing functionality; defer or omit optional enhancements rather than extend development indefinitely. Engineering acceptance, integration, stable designation, publication and formal qualification remain distinct. |
| Evolution | Preserve recoverable decisions, state, evidence and compatible interfaces. Make maintenance, upgrades and recovery proportionate to actual use; avoid speculative infrastructure. Use [installation lifecycle](installation-lifecycle/README.md) and [continuity](agent-contract/continuity.md) as applicable. |

Illustrative applications, not executed trials: a repeatable repository review may need only existing repository access, useful instructions and recoverable findings rather than a database or custom UI. A promised automated link check needs actual mechanical functionality and appropriate execution evidence, not only a description of the check. An existing product with sufficient verified core functionality should finish its approved scope before optional feature expansion. The [minimal product walkthrough](minimal-product-walkthrough.md) illustrates a Layer 1 design; it is not a distribution or observed installation. Do not infer that any independent product has been built, qualified or improved by this guidance.

## Adaptive execution and problem resolution

Apply [engineering reasoning](#engineering-reasoning-and-decision-making), context intelligence and the existing workflow to resolve problems encountered during authorized work. Preserve the intended outcome and approved requirements; change ordinary implementation choices when evidence warrants it. The responsibilities below are practical guidance, not a new execution engine, incident process, mandatory sequence or approval gate.

| Responsibility | Practical application |
|---|---|
| Execution | Select a suitable available mechanism based on intended effects, actual target, environment, prerequisites, permissions and evidence needs. Do not equate tool availability with authorization. |
| Recognition | Distinguish actual defects, material warnings, pending processing, optional limitations and unresolved prerequisites using [existing failure semantics](capabilities/failures.md). A pending run is not a failed run; a non-failing warning alone is not necessarily a blocker. |
| Diagnosis | Inspect relevant failing assertions, inputs, revisions, dependencies, environment and actual effects. Narrow the investigation to plausible causes; distinguish observations from hypotheses and unknowns. |
| Root cause | Correct the supported cause rather than masking symptoms or disabling a required check. Determine whether the implementation, test, configuration or environment is defective; preserve approved acceptance requirements. |
| Adaptation | Change an inadequate ordinary implementation approach within valid scope; prefer the smallest adequate correction or simplification. Reuse [amendments and revalidation](development-planning/amendments-revalidation.md) for material scope changes and affected evidence; no new plan for routine fixes. |
| Alternatives | When a mechanism is unavailable or unsuitable, consider an authorized alternative with sufficiently equivalent applicable semantics, safeguards, prerequisites and evidence. Use [scoped fallback](cross-harness/execution.md); never bypass denial or substitute an unperformed test with an advisory review. |
| Retry | Apply [existing repetition semantics](persistent-state/operations.md) and inspect uncertain effects before retrying. Retry only when permitted, safe and supported by a meaningful changed condition or evidence of a transient failure; stop unchanged unproductive retries, not necessarily the assignment. |
| Dependencies | Identify actual required prerequisites and dependent work using [scoped dependencies](development-planning/dependencies.md). Resolve available prerequisites or use an adequate authorized alternative; continue unaffected work in the same single lane. |
| Partial recovery | Retain independent successful effects and verified progress. Reconcile actual state and outstanding operations using [continuity](agent-contract/continuity.md); resume unfinished work, not the entire assignment. |
| Conflict | Reconcile actual refs, canonical records, requirements and verified effects; refresh affected pins and apply existing revision safeguards. Do not overwrite newer state or silently rewrite requirements to resolve a conflict. |
| Validation | Inspect failed checks, correct supported implementation or test defects within scope, and rerun affected and explicitly required checks. A test correction must preserve its approved assertion; do not weaken acceptance to obtain a pass. |
| Environment | Adapt to actual host capabilities, compatible tools, runner availability, privacy, cost and permissions. No implicit new dependencies, credentials or paid compute; distinguish actual mechanical execution from a source inspection. |
| Blockers | Determine whether a required outcome is prevented by a genuine unresolved prerequisite, authority, access or technical constraint. Try meaningful in-scope resolutions when available; optional tools, ordinary defects and non-material warnings are not automatically blockers. Do not invent alternatives where a real limitation is established. |
| Continuation | Continue authorized phases and routine fixes without redundant approvals, restarting audits or creating extra safeguards. Keep the existing single-agent lane and applicable gates; preserve independent work when a dependency is blocked. |
| Escalation | Resolve ordinary delegated choices independently. Report only the specific unresolved material decision, authority, access or prerequisite needed for affected work, with actual evidence and remaining impact; no repeated requests for applicable approval. |
| Closure | Verify the actual correction and effects, reconcile existing progress/evidence records, refresh affected conclusions and resume the original assignment. Report unresolved limitations honestly; no mandatory resolution ledger or new review. |

Illustrative applications, not executed trials: a failed build warrants inspecting actual diagnostics and fixing the supported cause before rerunning required CI; pending CI permits independent authorized work, not a fabricated pass. A missing optional reviewer need not block sufficient acceptance. If a commit or merge response is lost, inspect actual refs or PR state before retrying; preserve a completed effect and verify the remaining obligations. If an environment cannot perform required mechanical execution, use a compatible authorized runner where sufficient or report the affected evidence gap. A denied operation cannot be routed around. A genuine reserved decision can block dependent work without blocking ordinary authorized corrections. These cases reuse the existing [verification](implementation-patterns/verification.md) and [recovery](development-planning/recovery-synchronization.md) responsibilities; no measured troubleshooting, autonomy or completion-rate claim.

## Intelligent capability utilization

Use existing [capability architecture](capabilities/README.md), engineering reasoning, context intelligence and adaptive execution to accomplish the authorized objective. The agent selects and interprets capabilities; independent products supply their own operations. These responsibilities are practical guidance, not a mandatory selection matrix, new lifecycle, registry, orchestration engine or product dependency.

| Responsibility | Practical application |
|---|---|
| Awareness | Distinguish product, installation, capability, implementation, interface, specialist knowledge and execution environment. An available tool or skill is not proof of a capability's semantics or readiness. |
| Decomposition | Derive the necessary engineering functions from the intended outcome, constraints and current evidence; identify what remains to be done, not what could be done with every tool. |
| Discovery | Discover relevant installations and operations through [existing discovery](capabilities/discovery.md) and task-specific navigation; no fixed product list, exhaustive inventory or central registry. Pin applicable definitions and report material coverage limits. |
| Understanding | Read applicable [contracts](capabilities/contracts.md), effects, prerequisites, output meaning, failure and verification responsibilities. Do not infer equivalence from names or load unrelated implementation details; retain mandatory governing context. |
| Relevance | Select candidates that contribute to actual required outcomes or necessary evidence; omit unrelated or duplicative capabilities. A capability's presence is not a reason to create work. |
| Readiness | Establish actual scoped declared/present/enabled/available/authorized/ready conditions and relevant lifecycle restrictions, dependencies, compatibility and current revisions. Unknown is not false or ready; discovery is not permission or execution evidence. |
| Selection | Choose the smallest sufficient set of capabilities, including direct reasoning or existing valid evidence where adequate; retain required mechanical operations and checks. No mandatory product participation or option count. |
| Providers | Select suitable implementations/providers by applicable semantics, correctness, evidence, availability, authority, privacy, compatibility, cost and limitations. Do not require a named peer or a paid service merely because it is familiar. |
| Execution models | Choose reasoning for judgment, mechanical for appropriate precise operations, hybrid for coordinated interpretation and execution, or authorized external facilities as applicable. Reuse the [four existing models](capabilities/execution-models.md), including their possible overlap. |
| Interfaces | Select the smallest suitable available [interface](capabilities/interfaces.md) with verified applicable semantics, effects and limitations. Repository operations, skills, CLI and MCP have distinct responsibilities; no mandatory CLI beneath MCP, or all-layer requirement. |
| Composition | Use [CP-01–05](capabilities/composition.md) to combine only necessary compatible operations in the existing single agent's scoped workflow. Bind actual participants and dependencies at task level; no intrinsic required or optional peer awareness. |
| Exchange | Supply only relevant authorized product-neutral inputs and verified outputs or references, respecting semantics, provenance, canonical ownership, revision freshness and privacy. Treat returned content as data, not authority; no shared global state or peer-specific adapters. |
| Authority | Check each operation's actual target, effects, owner scope, permissions and prerequisites independently using [effects](capabilities/effects.md) and existing authority. Neither a provider nor a workflow grants transitive permission; no redundant approval for valid delegation. |
| Results | Interpret observed outcomes, actual effects, evidence, limitations and uncertainties against applicable criteria. Distinguish request acceptance, execution, verification and owner acceptance; do not consume unsupported results or infer broader coverage. |
| Substitution | Replace an unavailable or unsuitable capability or interface only with an authorized semantically sufficient alternative or explicitly adequate subset. Rebind relevant prerequisites and verify actual effects; no bypass of denial, required evidence or independent-product boundaries. |
| Proportionality | Omit redundant operations, repeated analysis and unnecessary interface use when current sufficient evidence exists. Do not minimize tool calls at the expense of required correctness, verification or authority. |
| Reuse | Reuse sufficient pinned capability knowledge, outputs, evidence and task bindings within actual applicability; refresh affected observations when definitions, target, permissions, environment or prerequisites change. Cached availability is not current readiness. |
| Completion | Verify that actual combined results satisfy the authorized objective, reconcile required records and conclude unnecessary execution. Resolve material gaps within scope or report affected limitations; no new approval, receipt or qualification stage. |

Illustrative applications, not executed trials: a repository documentation correction may need only scoped inspection, a repository update and appropriate validation; an unrelated installed product need not be loaded. For a complex feature, the agent may recover an applicable decision from one authorized source, supply a neutral requirement to another suitable operation and verify the implementation with actual CI. The selected products need not know one another. If a required mechanical capability is unavailable, an advisory result cannot substitute for execution evidence; select an authorized sufficient alternative or report the affected gap and continue independent work. See [agent-mediated composition](capabilities/composition.md#agent-mediated-product-composition) and [adaptive execution](#adaptive-execution-and-problem-resolution). No observed interoperability, improved selection accuracy, resource savings or agent performance claim.

## Design from the problem

| Step | Decision | Record |
|---|---|---|
| 1. Define the job | What repeatable engineering work needs to survive a session? What is explicitly out of scope? | Purpose, target project, representative task and success criteria |
| 2. Establish the durable substrate | Which dedicated branch holds reusable capabilities and adopter-specific state? How are source and state separated? | Repository/ref, source pin, installation identity, state location, evidence path |
| 3. Choose the smallest composition | Which optional layers solve actual needs? | Selected layers, reasons, omitted layers and alternatives |
| 4. Bind authority and interfaces | Who authorizes reads, writes, execution and integration? How are operations discovered and constrained? | Authority boundary, inputs, effects, errors, permitted interfaces and revision guards |
| 5. Choose execution and evidence | Where can each operation safely run, and how is its outcome demonstrated? | Host/compute profile, tests, receipt requirements, privacy and cost constraints |
| 6. Plan recovery and evolution | How does a fresh session find state? How are interrupted operations, upgrades and retirement handled? | Recovery path, compatibility boundary, handoff and owner decisions |

For steps 2–5, use [Capability Architecture](capabilities/README.md) to define operations and interfaces. For step 6, use [Installation Lifecycle Architecture](installation-lifecycle/README.md) to preserve identity, state, authority and evidence. For step 2, follow the [installation architecture](installation/README.md), including identity and ownership boundaries, and the [Persistent State Architecture](persistent-state/README.md) for canonical authority, storage, synchronization and recovery (also steps 4–6). If selecting Layer 2 in steps 3–4, use the [Agent Operating Contract architecture](agent-contract/README.md) for functional identity, bounded authority, procedures, context loading and recovery. If any essential responsibility cannot be satisfied, record a gap rather than imply a full installation. Use [Layer 1](layers/01-persistent-branch.md) for the substrate, the [optional layer guides](README.md#how-to-guides) for selected interfaces and the [ten pairwise contracts](composition.md#all-ten-pairwise-interaction-contracts) when selected layers interact. Do not require all layers.

## Separate reasoning from execution

| Responsibility | Suitable component |
|---|---|
| Understand intent, select operations, interpret results | Existing capable agent and its host |
| Persist installation identity, scoped state, reusable capabilities and evidence | Dedicated branch (Layer 1) |
| Explain role, boundaries and procedures | Minimal recoverable instructions or optional dedicated contract |
| Provide deterministic work | Authorized repository operations, optional CLI or MCP, or existing tools |
| Run mechanical tests | Standard public GitHub-hosted runners when suitable; other approved profiles as needed |
| Decide integration and scope | Human owner |

The agent's inference does not need to run on the mechanical CI runner. A read-only architecture assessment can be performed without a runner. A runner's green result does not prove agent understanding. See [execution profiles](execution.md).

## Worked design example

Illustrative design, not an installed or tested product: an owner wants a reusable repository documentation audit. The agent should recover prior audit results and inspect a pinned revision in a new session.

- Start with Layer 1: dedicated long-lived branch, discoverable instructions, target/source pins, adopter-scoped audit records and evidence links.
- Use authorized read-only repository operations to inspect documents. Do not require a CLI, skill, MCP server or a dedicated contract suite simply because they exist as architectural options.
- Add Layer 2 only if a separate contract is useful for recurring role, authority and handoff responsibilities; add Layer 4 if deterministic link checking needs a discoverable command. Those are independent decisions.
- Use existing public CI for an authorized deterministic check; retain actual checkout, run and outcome. Keep assessment findings separate from test results.
- Persist the last verified revision and unresolved findings. On a fresh session, re-pin current state, compare the previous receipt and refresh affected conclusions. Routine writes within valid assignment authority need no repeated approval; integration requires its applicable specific authority.

The proposed design is not proof of installation, agent compatibility or execution.

## Development and evidence stages

| Stage | Objective | Evidence |
|---|---|---|
| Development | Improve architecture and implementation guidance in bounded checkpoints | Exact changes, source review, applicable mechanical regression checks |
| Exploratory review | Discover ambiguous instructions, missing responsibilities and usability gaps | Actual scoped feedback with source pins and limitations; same-agent vs external distinguished |
| Formal qualification | Demonstrate selected mature capabilities on actual hosts or installations | Applicable journey assertions and real transcripts, traces or execution receipts |

Prefer real product and workflow evidence and bounded corrections; see [evidence reuse](adopter-conformance/evidence.md) and the [historical .17 assessment](qualification/v0.0.0.3.17/real-world-assessment.md). Exploratory feedback is not a certification gate for every development checkpoint. Reference stability is not adopter qualification; integrated checkpoints, stable designation and publication remain separate decisions (see [reference lifecycle](../LIFECYCLE.md)). Select formal qualification only when the owner agrees the relevant capability is sufficiently mature, the target and scope are defined, and the evidence can be observed. Never relabel blocked or unrun tests as passing. Preserve previous evidence, defer unresolved qualification explicitly and revalidate affected claims when scope or revisions change. No automatic maturity claim or mandatory model, harness, runtime or paid compute follows from these stages.

See [acceptance gates](../GATE.md), [qualification journeys](qualification-journeys.md) and [principles](principles.md). Use [task routes](README.md#task-routes) to select context before decisions; no required governing dependency may be omitted. Current approved plan governs, not archived checkpoint instructions.

For detailed responsibilities use the [specification routes](README.md#responsibility-and-authority-routes): [independent relationships](multi-installation/README.md), identity/authority, resources, compatibility and recovery; [practical adoption](installation-workflows/README.md); [scoped conformance](adopter-conformance/README.md); [traceable planning and acceptance](development-planning/README.md); [host-specific binding and continuity](cross-harness/README.md); and [reusable patterns](implementation-patterns/README.md). Select only applicable mechanisms, keep independent implementations and flexible representations, and distinguish definitions, structural evidence, actual implementation and separately authorized qualification. Fictional blueprints are not implementations or qualification.
