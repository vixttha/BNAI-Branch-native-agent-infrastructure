# Synchronization and conflict reconciliation

Declare canonical authority per responsibility before synchronizing. A replica or generated view is not automatically authoritative. Read, compare and reconcile only within authorized scope.

| ID | Policy | Direction |
|---|---|---|
| SY-01 | Read-through | Retrieve canonical state when needed |
| SY-02 | Projection | Canonical → derived representation |
| SY-03 | Replication | Canonical → synchronized copy |
| SY-04 | Bidirectional | Reconcile explicitly authorized changes in both directions |
| SY-05 | Manual | Report differences for authorized resolution |

Each selected policy defines source/target bindings, direction, authority per record or field, freshness criteria, revision comparison, conflict rules, failure handling and verification. Bidirectional synchronization does not mean equal authority: define ownership and how proposed changes become accepted canonical updates. Never assume bidirectionality merely because two systems contain similar data.

## Synchronization sequence

1. Discover intended installation and authorized scope.
2. Resolve source, installation, state and relevant target/external revisions.
3. Load authoritative records and applicable policies.
4. Compare dependent records, observed effects and outstanding operations.
5. Reconcile only permitted differences using actual revision guards and conflict rules.
6. Read back resulting state; record verified effects and unresolved discrepancies.
7. Continue only affected work whose prerequisites are established; unrelated safe work need not stop.

| Outcome | Meaning |
|---|---|
| Consistent | Relevant records agree at identified revisions |
| Stale | Secondary representation is behind its source |
| Conflicting | Changes cannot be safely reconciled under current rules |
| Incomplete | Required synchronization is partially performed |
| Inaccessible | Required authoritative information cannot be retrieved |
| Unknown | Evidence cannot establish consistency |

Classifications apply to inspected scope and revisions, not the entire installation. Report multiple applicable limitations. A timestamp alone is not a conflict resolver. Preserve meaningful independent edits, never blindly overwrite, and report unresolved authority or policy.

Illustrative example: a canonical feature record in a dedicated Git branch feeds a designated Notion replica and generated website catalog. Record source revisions, exclude restricted information, verify access and actual destination results. If an external update fails after a Git write, report partial completion and reconcile; do not claim a cross-system transaction or roll back unrelated work. No actual integration or service is required. See [canonical state](canonical-state.md), [concurrency](concurrency.md), [representations](representations.md).
