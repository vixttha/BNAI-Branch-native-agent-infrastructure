# Workflow coordination

Eight logical coordination responsibilities (not eight mandatory gates):

1. Discover relevant installations.
2. Bind exact revisions and targets.
3. Assess dependencies, compatibility and availability.
4. Authorize each operation.
5. Coordinate ordering, shared resources and recovery.
6. Execute only permitted work.
7. Verify actual effects and downstream prerequisites.
8. Reconcile verified progress and outstanding work.

A coordinator is optional; one agent, a human or an existing authorized product can coordinate. Reuse five [capability composition patterns](../capabilities/composition.md): sequential, conditional, independent batch, validation-gated and recovery-aware. Record recoverable workflow identity, operation IDs, participants, intended/actual/verified effects, ordering, handoffs and outstanding prerequisites. Correlation IDs are not idempotency guarantees. No mandatory global ledger or orchestrator. VIB may coordinate authorized development where compatible; no installation requires VIB. See [illustrative workflow](../examples/coordinated-workflow.json).
