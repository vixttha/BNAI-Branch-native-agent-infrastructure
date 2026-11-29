# Shared resource contention

Independent branches can target the same README, artifact, issue, external service or shared invariant. Identify actual writers, resource, ownership, expected revision and consistency boundary. Reuse [persistent-state concurrency](../persistent-state/concurrency.md):

| Pattern | Application |
|---|---|
| CC-01 | Actual single writer across all relevant writers |
| CC-02 | Mechanically enforced expected revision |
| CC-03 | Scoped ownership plus shared-invariant safeguards |
| CC-04 | Actual transaction boundary |
| CC-05 | Manual reconciliation plus safe publication or verified exclusive scope |

Check-then-write is not atomic. Declaring a single lane does not constrain external writers; a file guard may not protect a multi-file invariant. A Git ref guard is not a cross-service transaction. Re-pin and reconcile stale or conflicting changes before safe publication. Without actual applicable protection, stop unsafe writes and provide advisory work only. No global lock service or distributed transaction engine.
