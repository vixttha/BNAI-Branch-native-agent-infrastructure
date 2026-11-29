# Repeated operations and interruption recovery

For capability-specific failure classifications and invocation contracts, use [Capability Architecture](../capabilities/README.md).

Identify how each sensitive operation behaves when repeated. A logical operation ID correlates intent and effects; it does not itself enforce idempotency.

| ID | Classification | Repetition semantics |
|---|---|---|
| OP-01 | Read-only | Repeat within scope; re-pin if current facts required |
| OP-02 | Convergent | Repetition converges toward the intended result, under applicable preconditions |
| OP-03 | Resumable | Continue from verified intermediate progress |
| OP-04 | Record-creating | Create only when intended, with duplicate prevention |
| OP-05 | Non-repeatable | Reconcile actual effects before retry |

Classification is product-specific and may combine properties. Even convergent operations can have ancillary effects or stale inputs. Verify authorization and applicable prerequisites for repeat operations; never repeat solely because a prior response was lost.

A product may record operation ID, installation/target, intended effect, expected revision, status and evidence through existing records or provider mechanisms. Define how to correlate requests with effects, how duplicate requests are prevented/detected, and when retries are safe. Where no reliable correlation or protection exists, report uncertainty and stop the affected mutation.

[Illustrative operation record](../examples/state-operation.json) represents an unknown outcome, not an execution receipt or permission. Its logical record revision is not a mechanical guard.

## Interrupted creation example

An authorized issue-creation request loses its response. Recover the assignment, operation correlation and actual target; search accessible results for the intended effect, respecting pagination and ambiguity. If a unique verified matching issue exists, record its identity and reconcile instead of creating another. If absence is reliably established and the original authorization and prerequisites still apply, retry only through the safe product mechanism. If result is ambiguous or access incomplete, report uncertainty and do not create a duplicate.

For an interrupted merge, inspect actual PR/main and verify the resulting revision before retry; a merged PR requires post-merge checks rather than another merge. Preserve independent completed effects and identify partially performed operations. Use [AOC continuity](../agent-contract/continuity.md), [transitions](transitions.md) and [concurrency](concurrency.md). No mandatory operation ledger.
