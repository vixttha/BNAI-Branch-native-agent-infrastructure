# Recovery, rollback and downgrade

Reuse [state recovery](../persistent-state/recovery.md), [repetition](../persistent-state/operations.md) and [failure classifications](../capabilities/failures.md).

| Method | Purpose |
|---|---|
| Resume | Continue verified intermediate progress |
| Repair | Correct affected information or implementation |
| Rollback | Reverse applicable effects of a specific operation |
| Downgrade | Adopt older compatible distribution |
| Restore | Recover information from a verified reference |
| Reconcile | Align records with actual effects |

Identify actual failure, revisions and effects; read back before retry. Use exact prior package/distribution and state revision references retained through existing evidence responsibilities where available and relevant; verify provenance, retrievability and compatibility before restoration. A reference is not itself an independent backup or authorization to restore. Choose by effects, current state, compatibility, authorization and recoverable references. Restrict affected operations until prerequisites hold. Preserve evidence; use authorized isolated restoration where appropriate, applicable production recovery authority and verified readback. Product rollback is distinct from adopter-state rollback: older product may not read newer records. Block unsafe downgrade. Never silently rewind unrelated records, revive expired authority, resurrect closed work or repeat external effects. Git history is not an independent backup guarantee. Irreversible or unknown effects must be disclosed. If intended effect already occurred, verify and reconcile instead of repeating.

## Interrupted upgrade reconciliation

For an interrupted in-place upgrade, first stop further writes to the affected consistency boundary and inspect the actual canonical branch, current head/tree, changed paths, state revision and any external effects. Compare those observations with the approved preview and expected pre-operation revisions before selecting a disposition.

| Observed result | Safe disposition |
|---|---|
| Expected branch/state revisions remain unchanged and no intended effects occurred | Retry only if absence is established, original authority and prerequisites remain valid, and the same expected revisions are still protected at publication. |
| Exact intended changes and required preservation are present | Verify postconditions and record completed; do not repeat the update or migration. |
| Some intended effects occurred | Record partial, preserve verified progress, refresh affected pins/authority and plan only the remaining safe work. |
| Branch moved or valid later commits/unrelated changes exist | Preserve later work. Reconcile the intended delta against the actual head; never reset, force-update, delete or restore an older snapshot over it. |
| Readback is incomplete, inaccessible or ambiguous | Record unknown and block affected writes until the actual effects and authority can be established. |
| External migration or service effect may already have occurred | Inspect/correlate the external result before any repetition; do not assume repository state proves external absence. |

Recovery is not automatic rollback. Product-file rollback and adopter-state rollback are distinct, may have different compatibility, consistency and authority requirements, and can be unsafe after later work. Prefer reconciliation or a separately authorized, scoped repair. Resume only verified remaining safe work; no blind retry, broad restoration, universal rollback promise or history rewrite.
