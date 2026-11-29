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

Identify actual failure, revisions and effects; read back before retry. Choose by effects, current state, compatibility, authorization and recoverable references. Restrict affected operations until prerequisites hold. Preserve evidence; use authorized isolated restoration where appropriate, applicable production recovery authority and verified readback. Product rollback is distinct from adopter-state rollback: older product may not read newer records. Block unsafe downgrade. Never silently rewind unrelated records, revive expired authority, resurrect closed work or repeat external effects. Git history is not an independent backup guarantee. Irreversible or unknown effects must be disclosed. If intended effect already occurred, verify and reconcile instead of repeating.
