# Persistent engineering patterns

RIP-C04. Apply [pattern contract](pattern-contract.md) and [selection](selection.md). Illustrative design only, no executed operation, permission or actual qualification.

## RIP-04 — Persistent record and catalog

| Responsibility | Design guidance |
| --- | --- |
| RIP-PC01 | RIP-04 at applicable pinned reference revision; Persistent record and catalog. |
| RIP-PC02 | Need durable records and discoverable derived views. |
| RIP-PC03 | Record-based engineering with clear ownership. |
| RIP-PC04 | No domain records needed or existing authoritative source suffices. |
| RIP-PC05 | [Storage patterns](../persistent-state/storage-patterns.md), [canonical state](../persistent-state/canonical-state.md), [operations](../persistent-state/operations.md). |
| RIP-PC06 | Bound identity, actual authorization, revision and concurrency protection. |
| RIP-PC07 | Select A consolidated, B record-oriented, C ledger/projection only with explicit event/current authority and replay rules, or D branch-backed external with durable bindings. Define IDs, references, updates and rebuild. |
| RIP-PC08 | Name canonical owner per responsibility; provider/Git facts retain authority; projection not competing copy. |
| RIP-PC09 | Explicit record creation/update effects; real guards and duplicate prevention. |
| RIP-PC10 | RIP-06 evidence, RIP-08 maintenance; RIP-10 only for actual relationship. |
| RIP-PC11 | Verify IDs, references, preservation and readback; deterministic projections only per declared equivalence. |
| RIP-PC12 | Stale revision or lost response: inspect actual records, reconcile unknown effect before retry. |
| RIP-PC13 | Smallest adequate storage; no mandatory JSON, ledger, database or service. |
| RIP-PC14 | Version record semantics/migrations independently; preserve history. |

## RIP-05 — Governed development checkpoint

| Responsibility | Design guidance |
| --- | --- |
| RIP-PC01 | RIP-05 at applicable pinned reference revision; Governed development checkpoint. |
| RIP-PC02 | Bounded changes require acceptance before integration. |
| RIP-PC03 | Actual development with defined owner scope and criteria. |
| RIP-PC04 | Advisory or routine maintenance not needing checkpoint. |
| RIP-PC05 | [W3](../agent-contract/workflows.md), [planning](../development-planning/README.md), [gates](../development-planning/gates.md). |
| RIP-PC06 | Approved plan/baseline/scope/criteria, resources and actual permitted lane. |
| RIP-PC07 | BNAI uses sequential Head → Worker → Validate → Internal Auditor → Head. Deliver bounded packages, verify exact candidate and proposed integration, adjudicate review, reconcile then accept. Separate G6 approval, G7 actual merge and checks, G8 closure; products may select their own appropriate workflows. |
| RIP-PC08 | Plan/owner, Git, CI/provider, Head and issue closure each own facts; progress derived. |
| RIP-PC09 | Candidate-only effects until separate production authority; acceptance not merge or release. |
| RIP-PC10 | RIP-03 optional, RIP-06, RIP-11; W3 and CP-04/05, no parallel agent implied. |
| RIP-PC11 | Assess independent criteria, actual checkouts/logs, external evidence separately from adjudication, exact readback. |
| RIP-PC12 | Bounded correction; pending provider blocks dependent acceptance; lost merge response inspect PR/main. |
| RIP-PC13 | Existing ACC/WPC and gates; no mandatory VIB or tracking engine. |
| RIP-PC14 | Preserve prior plans/evidence and explicit amendments; affected revalidation. |

## RIP-06 — Evidence and recoverable progress

| Responsibility | Design guidance |
| --- | --- |
| RIP-PC01 | RIP-06 at applicable pinned reference revision; Evidence and recoverable progress. |
| RIP-PC02 | Progress must survive sessions without inflated claims. |
| RIP-PC03 | Operations with meaningful evidence and recovery needs. |
| RIP-PC04 | Sufficient durable receipts already exist; do not invent duplicate ledger. |
| RIP-PC05 | [History](../persistent-state/history.md), [evidence](../adopter-conformance/evidence.md), [progress](../development-planning/progress.md). |
| RIP-PC06 | Known operation, scope, pins and actual access to evidence. |
| RIP-PC07 | Separate expected assertions from actual observations, run/attempt/job/checkout as applicable, effects/limitations. Retain existing logs/receipts and derive projection with independent execution, acceptance, dependency, freshness. |
| RIP-PC08 | Provider/Git facts and actual decisions authoritative by responsibility, not projection. |
| RIP-PC09 | Read only within scope; privacy-safe receipts, authorized sync. |
| RIP-PC10 | Supports RIP-04/05/07/08/09/11; no mandatory evidence service. |
| RIP-PC11 | Check revision-bound sufficiency, readback; VE-01/02 not VE-03/04/05. |
| RIP-PC12 | Stale/missing/contradictory evidence blocks affected claim; reconcile projection without repeating effect. |
| RIP-PC13 | Use existing records/provider artifacts, preserve before expiry. |
| RIP-PC14 | Keep historical outcomes, revalidate affected claims only. |
