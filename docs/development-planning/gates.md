# Completion gates

| Gate | Milestone | Required evidence |
| --- | --- | --- |
| G1 | Plan authorized | Exact plan, scope, baseline and actual implementation authority |
| G2 | Implementation delivered | Actual scoped outputs produced; delivery execution only |
| G3 | Mechanical verification | Applicable structural/mechanical evidence at exact candidate and proposed integration |
| G4 | Review complete | Semantic, scope, regression and applicable external review evidence reconciled |
| G5 | Engineering accepted | Applicable pre-integration criteria established and actual Head decision |
| G6 | Integration authorized | Separate owner decision binds exact candidate and applicable baseline |
| G7 | Production integration verified | Actual production parents/tree/ref and post-integration checks |
| G8 | Operational closure | Exact snapshot, actual issue closure and final projection reconciliation |

These specialize [ST-01–08](../persistent-state/transitions.md) and [reference gates](../../GATE.md); not a mandatory universal state machine. G2 delivery does not redefine the existing engineering-complete milestone. G5 is accepted engineering. G6 is reserved; no production effects based on G2–5 alone. Formal release remains separately authorized.

For each checkpoint, the current approved plan binds G1–G8 to its own acceptance criteria and packages. G5 reconciles prior criteria before recording its own disposition; never require its own pass in advance. A subsequent projection refers to the Head receipt. G7 requires actual integration and actual post-integration verification; proposed integration evidence alone is insufficient. The earlier DPA-specific mapping is retained in [maintainer history](../../MAINTAINER-HISTORY.md).

At G8 verify required pre-closure obligations (including snapshot), perform authorized issue closure and read back actual closed state, then reconcile and read back required final derived progress. If a dependent projection fails, retain actual integration/issue closure and report partial operational closure. Do not repeat merge or claim the final reconciliation criterion passed because a discrepancy was logged. Final projection reflects canonical observations through actual closure and references the reconciliation receipt; no requirement for self-referential proof. Verify actual effects and safeguards. See [synchronization](recovery-synchronization.md).


## AIBCR-001 — Agent identity and branch classification

For work that creates, installs, discovers, classifies or coordinates agents or relevant branches, apply AIBCR-001 within these existing gates. At G1 bind the applicable agent architecture type and persistent identity, canonical Repo Agent home or BNAI installation, relevant branch purposes, target/revision, state and authority. At G3 verify the exact candidate's identity, installation-discovery and branch-purpose assertions through the existing checker and applicable evidence. At G4 adversarially check default-branch assumptions, branch-name inference, overlapping purposes, Repo Agent versus BNAI installation confusion, copied identities, session changes and authority inheritance. G5 accepts only evidence-backed applicable requirements. Missing or conflicting evidence blocks affected writes; it is not a pass. This is a scope-specific application of G1–G5, not a new gate, mandatory schema, registry or runtime.
