# Failure and recovery semantics

Use meaningful classifications and actionable descriptions, not mandatory numeric codes or a universal error schema. Preserve actual outcomes, revision bindings and uncertainty.

| ID | Classification | Disposition |
|---|---|---|
| CF-01 | Invalid input | Reject or correct malformed/missing input |
| CF-02 | Wrong target | Resolve intended installation or target before action |
| CF-03 | Unauthorized | Stop affected operation; no bypass |
| CF-04 | Unavailable | Report missing interface, environment or dependency |
| CF-05 | Conflict | Refresh/reconcile relevant state |
| CF-06 | Execution failed | Inspect actual failure and effects |
| CF-07 | Verification failed | Do not claim accepted completion |
| CF-08 | Partial completion | Reconcile completed and outstanding effects |
| CF-09 | Outcome unknown | Read back before retrying |
| CF-10 | Cancelled | Establish actual cancellation and residual effects |

Multiple classifications may apply. A timeout may leave effects unknown. A cancellation request is not proof of cancellation. Execution failure does not prove no mutation occurred; successful execution does not prove verification passed. Report details without exposing secrets or private data.

For [adaptive problem resolution](../methodology.md#adaptive-execution-and-problem-resolution), investigate actual diagnostics and effects using the applicable existing classification; distinguish pending processing, non-material warnings and optional limitations from observed failures and genuine blockers. Correct the supported cause, not the symptom. A retry should have an appropriate operation-specific justification, such as a corrected input, changed condition or evidence of a transient failure; establish relevant authority, current prerequisites and known effects. Repeated unchanged failure calls for reassessment or an affected blocker, not an infinite retry loop. No universal retry count, new error taxonomy or mandatory incident log. Preserve successful independent effects; verify the correction and reconcile outstanding work.

Reuse [OP-01–OP-05](../persistent-state/operations.md): read-only within current scope; convergent under valid prerequisites; resumable from verified progress; record-creating with duplicate prevention; non-repeatable requiring reconciliation. An operation ID does not enforce idempotency. Do not automatically retry every failure, substitute an operation with broader effects or overwrite newer state. Inspect actual effects and correlation, verify authority/revisions, retry only through an appropriate safe mechanism. If uncertain effects cannot be resolved, stop affected mutation and report. Preserve independent successful work; compensation or rollback requires its own applicable authority. See [concurrency](../persistent-state/concurrency.md) and [continuity](../agent-contract/continuity.md).
