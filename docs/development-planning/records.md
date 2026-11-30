# Logical records and fictional scenarios

| Record | Recoverable responsibilities |
| --- | --- |
| Development plan | Versioned requirements/decisions, scope/authority references, deliverables/packages, criteria, dependencies, verification methods/evidence expectations, gate definitions and amendments |
| Development progress | Actual package execution, criterion applicability/results/freshness, dependency availability, evidence references, unresolved effects, current gate and next permitted action |
| Development acceptance | Scoped gate decisions, actual candidate/base, approval references, observed integration/closure effects and limitations, historical disposition |

These may reuse existing files, issue records, reports and receipts; no mandatory physical representation or duplicate canonical ledger. Plan definitions immutable by default; progress mutable with actual evidence; acceptance history retained. An illustrative plan is not authorization. Link [plan](../examples/development-plan.json), [progress](../examples/development-progress.json) and [acceptance](../examples/development-acceptance.json) by explicit identity/version. All are fictional, unexecuted, no actual authority, observed effects or passing evidence. A hypothetical pending provider condition is not observed provider state.

## Scenario A — Pending external review

Hypothetically a guide is delivered and internal evidence is sufficient but external processing is pending. Keep delivery complete; external acceptance not-run or blocked, freshness unresolved for missing evidence. Preserve candidate; no corrective work solely because of pending processing. The linked JSON records describe an unexecuted variant of this scenario, not actual delivered output.

## Scenario B — Actual defect

Hypothetically an observed path exceeds the approved boundary. Record fail at the checked revision and hold affected gate. Classify, reconcile actual effects, obtain applicable correction authority and change only affected work; preserve original criterion.

## Scenario C — Stale evidence

Hypothetically a passing review is bound to an earlier head. A relevant change requires affected-claim and exact-head gate revalidation. Keep original pass with stale freshness, current conclusion not established.

## Scenario D — Authorized plan amendment

Hypothetically the owner approves a new requirement and scope successor. Retain original plan/approval and evidence, record new identity/version, effects and revalidation. A proposal alone cannot authorize changes.

## Scenario E — Interrupted integration

Hypothetically the response to a merge is lost. Read actual PR and main, parents and tree; if already integrated, verify actual production checks rather than repeat. If uncertain, stop affected action and reconcile. Never infer authority from recovery.

## Scenario F — Closure discrepancy

Hypothetically integration, snapshot and issue closure succeeded but derived progress still shows old status. Preserve canonical actual closure, report partial operational closure, reconcile only projection and verify readback. Merely documenting discrepancy does not pass final reconciliation.

All six examples are hypothetical, not actual test or qualification receipts.
