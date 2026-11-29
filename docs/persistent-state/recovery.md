# Snapshots and authorized restoration

For installation-specific application, see [lifecycle recovery](../installation-lifecycle/recovery.md); this guide remains canonical for state restoration.

A snapshot identifies a recoverable state, not necessarily a complete independent backup. A Git revision may suffice for repository-native history but cannot guarantee recovery if the entire repository is unavailable. Choose recovery mechanisms for actual failure modes; no universal backup service.

| Snapshot responsibility | Purpose |
|---|---|
| Installation identity | Correct adopter and namespace |
| Product/source revision | Compatible installed capabilities |
| Applicable contract revision | Instructions where applicable |
| State revision | Exact recoverable state or consistent revision set |
| Schema versions | Interpretation and compatibility |
| External references | Required dependencies, versions and access |
| Integrity information | Verify recovered content |
| Recovery limitations | Identify missing, unavailable or inconsistent material |

Use an exact Git revision, pinned references, authorized backup or combination. Establish consistency across dependent records; independent timestamps do not prove a consistent cross-system snapshot. Freeze or serialize writers, or use supported consistent snapshots where needed. Record partial snapshots as such; never claim full recoverability without evidence. Verify external retention, access and privacy.

## Restoration procedure

1. Identify recoverable snapshot, provenance and exact revisions.
2. Establish authorized restoration scope, intended changes and records to preserve. Preserve current state/recovery reference where possible.
3. Check schema, installed source and dependency compatibility; identify expired authority and already completed external effects.
4. Restore to an authorized isolated destination where appropriate. This is a write and requires authorization before execution, even in a disposable environment.
5. Verify integrity, relationships and applicable representative operations; record actual checks or limitations.
6. Obtain applicable production recovery authorization (standing delegation only if it covers the exact operation; otherwise reserved approval).
7. Reconcile current canonical state with actual external facts, publish safely and read back result; retain evidence and unresolved limitations.

Do not blindly reset a live branch to old state, restore revoked approvals, resurrect finished work or repeat completed external effects. No destructive restore or migration without appropriate authority. Prefer preserving history and reconciling affected changes. See [lifecycle guide](../lifecycle-guide.md), [concurrency](concurrency.md) and [operations](operations.md). This is a design procedure, not a performed restore or formal qualification.
