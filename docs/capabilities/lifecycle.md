# Capability execution lifecycle

Responsibilities, not a mandatory runtime state machine, nine tool calls or nine approvals. Combine steps where appropriate without skipping applicable prerequisites. Use the [authority architecture](../agent-contract/authority.md) and [state transitions](../persistent-state/transitions.md).

| ID | Responsibility | Outcome |
|---|---|---|
| CL-01 | Discover | Applicable definition and revision established |
| CL-02 | Select | Operation matches authorized objective |
| CL-03 | Bind | Installation, target, versions and input scope resolved |
| CL-04 | Authorize | Valid scope, effects and reserved decisions established |
| CL-05 | Validate | Inputs, dependencies, environment and prerequisites checked |
| CL-06 | Execute | Bounded operation through available interface |
| CL-07 | Verify | Actual outcomes, effects and acceptance criteria assessed |
| CL-08 | Record | Sufficient evidence and applicable state reconciliation |
| CL-09 | Conclude or recover | Completion, explicit limitation or next permitted action |

```mermaid
flowchart TD
  A[Discover and select] --> B[Bind, authorize, validate]
  B --> C[Execute bounded operation]
  C --> D[Verify actual outcome]
  D --> E[Record and conclude]
  D --> F[Reconcile failure or uncertainty]
  F --> G[Resume only if safe and authorized]
```

Recheck changed inputs, revisions, permission and prerequisites before sensitive effects. Read-only inspection can combine responsibilities in one call. Separate execution success from verification and owner acceptance. A failed check may require bounded correction, not a new qualification program. If verification or evidence persistence fails, report actual completed effects and unresolved obligations; do not relabel as fully complete. Use existing sufficient evidence, not duplicate receipts. See [failures](failures.md), [verification](verification.md) and [continuity](../agent-contract/continuity.md).
