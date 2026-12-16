# Collision handling and safe publication

| Condition | Disposition |
|---|---|
| Absent destination | Create only with approved baseline, expected absence and safe mechanism |
| Existing matching installation | Inspect for no-op or authorized lifecycle operation |
| Same ref name, wrong identity or ref-prefix collision | Stop and resolve |
| Stale source selection or target | Re-pin and reconcile; no blind resubmission |
| Adopter file exists | Preserve; reconcile jointly managed material |
| Unknown ownership/required material/provenance/license | Block affected writes pending resolution |
| Optional material unavailable | Omit only if requirements remain met |
| Permission denied or no actual safeguard | Stop affected mutation; advisory only |

Reuse [CC-01–05](../persistent-state/concurrency.md): actual serialization, mechanically enforced expected revision, scoped ownership plus shared-invariant protection, actual transaction, or manual reconciliation with safe publication/verified exclusive scope. Check all actual writers including humans and external systems. A branch name is not security; a read-before-write is not atomic; per-file guard is not multi-file protection. Prefer guarded atomic publication of related changes where supported; otherwise verify safe staged intermediate states and recovery. No force writes, destructive default cleanup, automatic main merge or cross-system atomicity claim. Reconfirm authority and relevant pins before effects; read back actual result. See [shared-resource contention](../multi-installation/concurrency.md).

## Existing canonical installation upgrade

An upgrade targets the already discovered canonical installation branch, not a newly named version branch. Bind the exact current branch head and relevant state revisions, then publish only the approved path-level delta to that same branch.

Use a mechanically enforced expected-head/non-force update or another actually sufficient CC-01–05 safeguard for all relevant writers. Recheck the expected head and authority at the write boundary. If staging is used, its intermediate state must be safe and recoverable and promotion must revalidate the canonical target. A read-before-write check alone is insufficient.

If the branch moved, reject the stale update and rebuild the preview from actual current state. Do not force, reset, delete/recreate the canonical branch, merge it into host main, or modify sibling installations. If the available interface cannot protect publication and no verified exclusive write scope or safe staged procedure exists, stop affected mutation at advisory preparation.
