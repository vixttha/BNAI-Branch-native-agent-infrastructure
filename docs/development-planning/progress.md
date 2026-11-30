# Independent progress dimensions

| Dimension | Values |
| --- | --- |
| Execution | not-started, in-progress, completed, interrupted |
| Acceptance | pass, fail, blocked, not-run, not-applicable |
| Dependency | satisfied, pending, unavailable, unresolved |
| Freshness | current, stale, unresolved |

Preserve the five [canonical assessment results](../adopter-conformance/results.md). Applicability (applicable, not-applicable, unresolved), uncertainty and authorized deferral are separate information. Deferral identifies authority, rationale, affected scope and outstanding obligations; it never constitutes a pass. Do not overwrite original approved criteria or recorded historical outcomes. A stale historical pass is not current evidence. Pending processing can be not-run or blocked as applicable; only observed contradiction supports fail. Execution completed means the scoped delivery/action occurred; it is not acceptance.

| Situation | Execution | Acceptance | Dependency | Freshness |
| --- | --- | --- | --- | --- |
| Hypothetical delivered guide, external review processing | completed | not-run | pending | unresolved |
| Hypothetical current defect observed | completed | fail | satisfied | current |
| Hypothetical historical pass after relevant change | completed | historical pass; current conclusion not established | unresolved | stale |
| Hypothetical accepted scoped check | completed | pass | satisfied | current |

Record actual observations and their source, scope, revision, evidence, time where relevant, limitations and review status. No blanket percentage score or inference of readiness from completed activities. Exclude separately reserved production criteria from pre-integration completion totals without marking them not-applicable. A derived status must not overwrite canonical actual facts. See [recovery and synchronization](recovery-synchronization.md).
