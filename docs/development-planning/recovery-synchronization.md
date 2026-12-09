# Recovery and progress synchronization

| Condition | Disposition |
| --- | --- |
| Observed defect | Bounded correction under applicable authority |
| Ambiguous definition | Clarify intent; do not silently rewrite |
| Pending provider | Preserve candidate; obtain actual completion evidence |
| Unavailable prerequisite | Block affected responsibility |
| Stale evidence | Revalidate affected claims |
| Unknown operation effect | Read actual state before retry |
| Synchronization discrepancy | Reconcile derived state only; preserve actual effects |
| Missing authority | Stop at applicable gate |

Reuse [continuity](../agent-contract/continuity.md), [operations](../persistent-state/operations.md), [canonical state](../persistent-state/canonical-state.md) and [synchronization](../persistent-state/synchronization.md). A replacement session recovers exact plan/version, owner decisions and current authority, active assignment/scope, actual target/candidate/state pins, delivered packages, per-criterion evidence/results/freshness, pending dependencies and uncertain effects, last verified gate and next permitted action. Check actual state before resuming; never rely solely on chat or handoff claims. No blind retry or automatic rollback.

| Responsibility | Possible canonical source |
| --- | --- |
| Approved definitions and authority | Versioned plan plus verifiable owner decisions |
| Actual source/target and integration | Git refs, commits and PR readback |
| Actual CI | Execution run/attempt/job/checkout/results |
| External review | Provider revision coverage and findings |
| Engineering acceptance | Actual Head disposition receipt |
| Issue closure | Actual issue state/readback |
| Displayed progress | Derived projection from applicable canonical facts |

Each canonical owner is scoped to its responsibility; a checkbox does not override actual source or review. Preserve original plan definitions independently of mutable projection. Bind projection to observed revisions and receipts, compare actual readback, detect stale, conflicting or partial updates; reconcile under actual revision/serialization safeguards. An update failure may leave actual merge or issue closure intact; report exact partial outcome, not a fabricated atomic rollback. Reconcile only affected representation, no repeated merge. For G5 reconcile applicable criteria under the current approved plan, record Head acceptance, then project final acceptance; see [gates](gates.md) and [historical DPA mapping](../../MAINTAINER-HISTORY.md). For G8 read actual closure, project through closure and reference the reconciliation receipt, without circular self-proof. A logged unresolved discrepancy is not successful reconciliation.
