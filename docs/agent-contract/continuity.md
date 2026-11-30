# Repository-backed continuity

A replacement session must recover authorized work from the permanent installation and its durable references, not depend on chat memory or trust a previous agent's assertion of success. This defines recovery responsibilities, not a storage schema, ledger algorithm or automatic orchestration.

| Handoff information | Purpose |
|---|---|
| Installation identity | Correct product and adopter instance |
| Contract revision | Applicable operating instructions |
| Target and state revisions | Actual project and persistent context |
| Active assignment and scope | Work authorized and excluded |
| Workflow position | Last verified stage and outstanding steps |
| Owner decisions | Verifiable authority, restrictions and reserved approvals |
| Outstanding operations | Pending, failed or uncertain effects |
| Last verified evidence | Distinguish completed work from claims |
| Known blockers | Prevent unauthorized progression |
| Next permitted action | Bounded continuation or explicit stop |

Use canonical adopter records or durable authorized references; do not place secrets in handoffs. Distinguish historical observation from current state, proposed next action from actual authorization, and attempted action from verified outcome.

## Recovery sequence

1. Discover correct installation; establish applicable activation.
2. Resolve current contract revision and trusted instruction dependencies.
3. Resolve target project and relevant state revisions independently.
4. Recover active assignment, scope and exclusions.
5. Verify applicable owner decisions, delegation validity and host permissions.
6. Identify last verified workflow position and supporting evidence.
7. Read back outstanding or uncertain operations; compare actual state, reconcile affected records and refresh stale findings. Do not blindly retry.
8. Determine next permitted action against actual scope and applicable gates.
9. Resume, report blocker, or conclude; record authorized handoff/evidence.

If a previous session lost its response to a merge operation, inspect PR state, actual main and exact merge revision before considering any retry. An already merged PR needs post-merge verification, not another merge. Never assume current authorization from a handoff alone; do not invent missing state or use an unrelated installation. For concurrent changes, use the actual product's revision guards or serialization; check-then-write is not atomic. No mandatory external state service.

See [Layer 1 lifecycle](../lifecycle-guide.md), [authority](authority.md), [activation](activation.md) and [context loading](context-loading.md). Use [Persistent State Architecture](../persistent-state/README.md) for canonical authority, storage patterns, transition responsibilities, concurrency, synchronization and recovery. Product-specific schema implementations and automatic orchestration remain separate.

For development-plan recovery use [planning recovery and synchronization](../development-planning/recovery-synchronization.md): recover exact approved definitions, actual progress/evidence, unresolved dependencies and next permitted action from durable authoritative references.

When the replacement session uses a different host, apply [cross-harness continuity](../cross-harness/continuity.md); independently bind current host facilities, access and applicable authority, reconcile outstanding effects and revalidate affected claims. The durable installation and canonical recovery responsibilities remain unchanged.
