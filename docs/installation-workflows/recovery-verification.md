# Readback, verification and recovery

Reuse [OP-01–05](../persistent-state/operations.md), [lifecycle verification](../installation-lifecycle/verification.md) and [VE-01–05](../capabilities/verification.md). An operation ID correlates intent/effects, not idempotency. Read actual ref, tree, file identities/modes, identity, ownership and preserved paths/state; compare with preview, verify postconditions and actual permissions/limitations. Retain actual source/target/result pins, scope, run/attempt/job or readback evidence, intended and actual effects; do not invent receipts. Distinguish planned, blocked, no-op (verified matching intent), completed (verified authorized effects), partial, failed (observed failure) and unknown. These are operation dispositions, not lifecycle states.

Repeated request: discover existing instance; verified no-op, authorized repair, existing upgrade procedure or separately authorized new identity; conflict blocks affected operation. Unknown response: inspect actual effects and correlate identity; preserve verified independent work, recheck authorization, compatibility, revisions and safeguards, resume only remaining safe work. Retry only when absence or safe repetition established. No automatic deletion, migration, compensation or recreation. Compensation separately authorized/verified. Initialization is not activation, readiness or qualification.

Reference checkpoint VE-01/02 only. Actual installation verification belongs to authorized operations; no VE-03 installer execution, VE-04 live interface or VE-05 behavioral claim. Issue #11 reusable adopter conformance separate.

For reusable assessment of recovery and other applicable responsibilities see [conformance evidence](../adopter-conformance/evidence.md) and [scenario families](../adopter-conformance/scenarios.md).

## Practical adoption evidence

Use the applicable existing operation dispositions, not new success categories. Compare actual resulting ref/tree, selected content identities and relevant modes, independent installation identity, source binding, configuration and state, preserved paths/records, entry points and required checks against the approved preview. Confirm applicable actual permissions and external state or effects when relevant. A successful transfer response alone is insufficient; source CI cannot substitute for destination readback. Record actual revisions in the applicable authorized canonical evidence or durable references, retaining ownership and privacy boundaries; no mandatory external ledger; never manufacture a resulting commit, receipt, installation or compatibility claim.

| Observed condition (illustrative) | Evidence-based treatment |
|---|---|
| Exact intended authorized effects and required verification supported | Completed for scoped installation only; activation, operation and qualification remain separate |
| Existing actual instance matches approved intent without changes | Verified no-op, not a new installation |
| Some intended changes observed, other required effects absent | Partial; retain observed progress and restrict dependent operation pending reconciliation |
| Missing response or insufficient readback | Unknown; inspect actual effects and authorization before any retry |
| Required prerequisite unavailable before mutation | Blocked affected scope, not an observed execution failure |
| Actual check or operation fails | Failed affected scope; diagnose and reconcile observed effects, do not assume no mutation |

Do not declare a successful independent installation merely because the expected branch exists or the intended manifest is present. Preserve existing installation and lifecycle responsibilities, including independent maintenance and recovery; no automatic activation or sibling change. Verify any optional project listing against actual pinned instances; stale metadata does not override canonical identity. Use [conformance evidence](../adopter-conformance/evidence.md) when applicable. This reference guidance and the illustrative cases are VE-01/02 only; no actual product distribution, installation, execution, interface or behavioral qualification is claimed.
