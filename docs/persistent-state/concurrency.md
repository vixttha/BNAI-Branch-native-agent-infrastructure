# Concurrency and stale writes

Select the smallest suitable mechanism based on actual writers, shared invariants, storage guarantees and operational risk. An agent instruction or check-then-write sequence is not a mechanical atomicity guarantee.

| ID | Approach | Required protection |
|---|---|---|
| CC-01 | Single writer | Actual serialization of all relevant writers |
| CC-02 | Optimistic concurrency | Mechanically enforced expected revision |
| CC-03 | Scoped record ownership | Non-conflicting writes and shared-invariant protection |
| CC-04 | Transactional updates | Actual storage transaction guarantees |
| CC-05 | Manual reconciliation | No blind overwrite of conflicting state |

Single writer is adequate where serialization is real, including external/human writers. A declared single lane alone cannot stop other writers. Record ownership does not eliminate shared index or uniqueness conflicts. A transaction is only as broad as its real boundary. Manual reconciliation still requires safe publication or verified exclusive write scope; if no suitable protection is available, restrict to advisory inspection rather than claim safe mutation.

## Illustrative stale-write case

Two agents observe state revision 10. Agent A conditionally writes against revision 10; the storage accepts revision 11. Agent B's expected revision 10 is rejected at the write boundary. B reloads revision 11, reconciles intended changes, rechecks authorization and prerequisites, and retries only if still appropriate. Do not refresh an expected revision and blindly resubmit a stale payload.

Expected revision must protect the relevant resource and consistency boundary. A per-file revision may not protect a multi-file invariant; a Git ref guard may protect one branch update but not a separate service. Prefer atomic publication of related records where supported; otherwise define staged operations, recoverable partial states and readback. No cross-system atomicity is implied. Never force overwrite or bypass a denial.

If an operation outcome is uncertain, inspect actual state before retry. If a lease/lock is used, define ownership, expiry, recovery and actual enforcement; a stale lock label alone is not protection. No universal lock service or multi-agent engine is required. See [operations](operations.md), [synchronization](synchronization.md).

For [shared-resource contention](../multi-installation/concurrency.md), identify all actual writers and consistency boundaries, not merely installation branches. No cross-system atomicity is implied.
