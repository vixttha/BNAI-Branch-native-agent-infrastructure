# Development Planning & Acceptance Architecture

Reference methodology, not a development management runtime or additional layer. Reuse [workflow](../../WORKFLOW.md), [authority](../agent-contract/authority.md), [persistent state](../persistent-state/README.md) and [adopter conformance](../adopter-conformance/README.md). Historical design provenance: the v0.0.0.3.11 checkpoint implemented the owner-approved design from [issue #24, DPA-PLAN-001 r1](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/24#issuecomment-7267443049); [implementation authority](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/24#issuecomment-7267498891) was limited to that reference candidate, not integration or release. These records are historical, not current authorization. The current approved plan and [completion gates](gates.md) govern new work. Independent products may use the methodology without adopting a format or runtime.

## Approved decisions

| ID | Option | Decision |
| --- | --- | --- |
| DPA-D01 | C | Shared methodology, independent implementations |
| DPA-D02 | C | Stable versioned requirement contracts |
| DPA-D03 | C | Explicit flexible traceability relationships |
| DPA-D04 | C | Revision-bound authorized scope |
| DPA-D05 | C | Explicit outcomes and artifact responsibilities |
| DPA-D06 | C | Standard responsibilities reusing existing check contracts |
| DPA-D07 | C | Independently verifiable, proportionate objectives |
| DPA-D08 | C | Bounded deliverable-oriented contracts |
| DPA-D09 | C | Explicit scoped prerequisites |
| DPA-D10 | C | Existing workflow roles and authority |
| DPA-D11 | C | Separate execution, acceptance, dependency and freshness dimensions |
| DPA-D12 | C | Reuse VE-01–05 and actual receipts |
| DPA-D13 | C | Explicit external dependency and adjudication responsibilities |
| DPA-D14 | C | Applicable mandatory requirements and scoped conclusions |
| DPA-D15 | C | Distinct engineering, verification, integration and closure gates |
| DPA-D16 | C | Authorized versioned plan changes |
| DPA-D17 | C | Bounded correction and persistent recovery |
| DPA-D18 | C | Affected-claim and exact-revision verification |
| DPA-D19 | C | Canonical responsibility ownership and derived progress |
| DPA-D20 | C | Flexible representations and independent product evolution |

## Twelve planning components

| ID | Component | Responsibility |
| --- | --- | --- |
| DPA-01 | Requirement | Stable source and outcome |
| DPA-02 | Decision | Alternatives, selection and authority |
| DPA-03 | Scope | Permitted effects, targets and resources |
| DPA-04 | Deliverable | Expected artifact or outcome |
| DPA-05 | Work package | Bounded execution and delivery |
| DPA-06 | Acceptance criterion | Independently assessable objective |
| DPA-07 | Dependency | Explicit prerequisite condition |
| DPA-08 | Verification plan | Method and evidence expectations |
| DPA-09 | Evidence binding | Actual scoped observations |
| DPA-10 | Progress | Separate status dimensions |
| DPA-11 | Gate | Evidence-bound milestone |
| DPA-12 | Closure | Actual production and reconciled state |

These are logical responsibilities, not required separate files or a new state machine. Select proportionate coverage; preserve the existing five layers, six laws, optional interfaces, sequential roles and owner-controlled authority.

## Reader routes

| Guide | Purpose |
| --- | --- |
| [requirements-scope](requirements-scope.md) | Requirements, decisions, scope and deliverables |
| [traceability](traceability.md) | Typed mappings and coverage |
| [work-packages](work-packages.md) | Work package contracts |
| [acceptance-criteria](acceptance-criteria.md) | Acceptance criterion contracts |
| [dependencies](dependencies.md) | Prerequisite conditions |
| [progress](progress.md) | Independent status dimensions |
| [evidence-review](evidence-review.md) | Evidence and external review |
| [gates](gates.md) | Completion gates |
| [amendments-revalidation](amendments-revalidation.md) | Versioned changes and freshness |
| [recovery-synchronization](recovery-synchronization.md) | Continuity and projections |
| [records](records.md) | Logical records and fictional scenarios |

Reference development uses VE-01/02 evidence and standard free GitHub-hosted public structural CI; no actual adopter execution, advanced qualification, independent-agent trial, VIB assignment or release. Candidate delivery is not engineering acceptance; exact owner approval is required before production integration.
