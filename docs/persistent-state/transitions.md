# State transitions and completion

Standardize transition responsibilities, not universal status names or a mandatory state machine. Products define their meaningful transitions, applicable authority and evidence. A simple design may use draft, approved and archived; development may need distinct engineering, integration and closure milestones.

| ID | Responsibility |
|---|---|
| ST-01 | Identify affected record and installation. |
| ST-02 | Establish previous and intended state. |
| ST-03 | Verify authority and prerequisites. |
| ST-04 | Establish expected revisions. |
| ST-05 | Perform the authorized operation. |
| ST-06 | Observe actual effects. |
| ST-07 | Record verified outcome or explicit uncertainty. |
| ST-08 | Reconcile dependent representations where applicable. |

```mermaid
flowchart TD
  A[Current canonical state] --> B[Authorized intended transition]
  B --> C[Attempt operation]
  C --> D[Inspect actual result]
  D --> E[Verified outcome and record]
  D --> F[Failure or uncertainty]
  F --> G[Reconcile before retry]
```

An attempt, tool acceptance and verified resulting state are distinct. If verification is unavailable, report that limitation rather than claim completion. Existing mechanical records can supply adequate evidence; no extra receipt is required when they already establish the necessary facts. Dependent updates can fail separately; record partial outcomes without claiming atomicity.

| Development milestone | Meaning |
|---|---|
| Engineering complete | Implementation satisfies engineering criteria |
| Verified | Applicable checks passed at identified revisions |
| Integration approved | Valid owner decision authorizes the specific integration |
| Integrated | Actual production state contains intended change |
| Closed | Applicable closure requirements satisfied |

Products may combine milestones where appropriate but cannot infer a later milestone solely from an earlier one. Read back actual integration and closure effects. Do not retroactively infer approval. See [authority](../agent-contract/authority.md), [operations](operations.md), [synchronization](synchronization.md).

[Development planning gates](../development-planning/gates.md) specialize these unchanged transition responsibilities. Delivery is not engineering acceptance; actual issue closure and final derived reconciliation are separate observations.
