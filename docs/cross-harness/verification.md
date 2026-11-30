# Evidence and affected-claim revalidation

CHP-D17. Reuse [VE-01–05](../capabilities/verification.md) and [conformance revalidation](../adopter-conformance/revalidation.md); no additional evidence hierarchy. Definition review (VE-01) and structural verification (VE-02) establish only their assertions. Actual mechanical execution (VE-03), interface behavior (VE-04) and behavioral qualification (VE-05) require applicable actual evidence and separate scope. No real host trial is authorized by this checkpoint.

For a compatibility or operation claim bind actual source, installation/target/state, applicable requirement/check, host/session/mode/configuration, interface/implementation, environment, actual permissions and applicable owner scope, observed result/effects, reviewer and independence, durable evidence and limitations. Include actual run/attempt/job/checkout for mechanical evidence where relevant. Never infer execution from provider metadata, an illustrative record or green structural status alone. Evidence from another host is insufficient for a host-dependent claim unless continuing applicability is established.

| Relevant change | Revalidate affected assertions |
| --- | --- |
| Host or mode/version | Host-dependent facilities and restrictions |
| Session/account/permissions | Actual access and applicable authority |
| Configuration/registration | Enabled facilities and mapping availability |
| Interface/implementation | Shared semantics, effects and verification |
| Execution environment | Prerequisites and environment-dependent results |
| Contract/source/target/state | Applicable requirements, revisions and recovery |
| Unrelated content | Reuse unaffected evidence only with justified applicability |

Retain original result and provenance; mark current freshness stale/unresolved if applicability cannot be established. Use existing pass/fail/blocked/not-run/not-applicable values, justify exclusions; no majority override, automatic full rerun or transitive qualification. No fictional evidence as actual. Same-agent review is not independent. See [development gates](../development-planning/gates.md).
