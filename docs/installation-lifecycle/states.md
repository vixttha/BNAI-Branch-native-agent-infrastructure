# States and activities

| State | Meaning |
|---|---|
| Planned | Intended or approved but not established |
| Initialized | Identity and foundational responsibilities established; not qualified by default |
| Active | Ordinary operation permitted within established scope |
| Suspended | Applicable new operations temporarily restricted |
| Retired | Ordinary operation ended and historical disposition established |

```mermaid
flowchart TD
 P[Planned] --> I[Initialized]
 I --> A[Active]
 A --> S[Suspended]
 S --> A
 I --> R[Retired]
 A --> R
 S --> R
```
Illustrative, non-exhaustive transitions, not mechanically enforced. Cancel a plan without an installation claim. Reopening retired infrastructure requires explicit reviewed continuity, compatibility and authority, not automatic resumption. Unknown state is uncertainty, not a new state. Upgrading and recovery are activities; a suspended installation can undergo authorized recovery. Active does not prove [capability readiness](../capabilities/discovery.md).

## Fourteen activities
Every activity uses the [operation contract](verification.md) including preservation, applicable authority and verification. Intended effects are not actual receipts.

| ID | Activity and purpose | Preconditions | Intended effects, verification and failure handling | Guide |
|---|---|---|---|---|
| ILC-01 | Initialization | Approved target, source and collision review | Independent identity/state; verify bindings; reconcile existing instance | [Guide](initialization.md) |
| ILC-02 | Activation | Current authority and intended readiness | Permitted scope; verify prerequisites; restrict blocked operations | [Guide](initialization.md) |
| ILC-03 | Inspection | Authorized read scope and pinned identity | Observed condition; report ambiguity without mutation | [Guide](states.md) |
| ILC-04 | Maintenance | Valid bounded delegation and revisions | Scoped change/readback; halt conflicts or scope expansion | [Guide](maintenance.md) |
| ILC-05 | Upgrade discovery | Trusted origin and discovery scope | Pinned candidate and compatibility questions; no adoption | [Guide](compatibility.md) |
| ILC-06 | Upgrade | Resolved compatibility, authorized protected plan | New distribution and preserved state; verify effects, reconcile partial changes | [Guide](upgrades.md) |
| ILC-07 | Migration | Known schemas and approved transformation | Verify transformed records and relationships; reconcile partial effects | [Guide](migrations.md) |
| ILC-08 | Recovery | Observed failure, authority, recovery reference | Reconciled state; disclose irreversible or unresolved effects | [Guide](recovery.md) |
| ILC-09 | Downgrade | Older distribution compatible with current state | Verified older binding; block unsafe state rewind | [Guide](recovery.md) |
| ILC-10 | Suspension | Authority and identified affected writers | Durable restrictions, enforcement limits and outstanding work | [Guide](suspension.md) |
| ILC-11 | Resumption | Current authority, bindings, resolved prerequisites | Verified permitted scope; retain unresolved restrictions | [Guide](suspension.md) |
| ILC-12 | Relocation | Verified continuity, destination and collision assessment | Reconcile canonical binding and old location; halt ambiguity | [Guide](continuity.md) |
| ILC-13 | Replacement | Authorized successor, transfer scope and compatibility | Distinct successor and verified transfer; no authority inheritance | [Guide](continuity.md) |
| ILC-14 | Retirement | Authority, outstanding work and retention review | Historical disposition, successor/no-successor; no implicit deletion | [Guide](retirement.md) |

No mandatory module per activity; implement only relevant capabilities.
