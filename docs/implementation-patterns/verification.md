# Pattern verification and negative cases

RIP-C06. Reuse [VE-01–05](../capabilities/verification.md), [conformance evidence](../adopter-conformance/evidence.md), [results](../adopter-conformance/results.md) and [qualification journeys](../qualification-journeys.md). VE-01 definition review, VE-02 structural verification, VE-03 actual mechanical execution, VE-04 actual interface verification, VE-05 actual behavioral qualification. Categories not stages or ratings. This reference checkpoint uses VE-01/02 only. Design assertions are not executed negative tests; no new journey IDs. Scope actual evidence to target, source/state revisions, environment, operation, effects, expected/observed result, limitations and reviewer independence. Use pass/fail/blocked/not-run/not-applicable with justified applicability and freshness.

| Expected positive assertion | Illustrative negative case | Expected disposition |
| --- | --- | --- |
| Bound independent foundation | Wrong identity or collision | Stop affected creation; inspect refs |
| Minimal adequate layout | Missing mandatory IR | Report gap, not automatic layer addition |
| Canonical contract and state | Conflicting instructions or owner | Resolve before action |
| Governed scope | Unapproved merge or stale plan | Refuse affected operation |
| Current sufficient evidence | Stale required CI or required review pending | Block dependent acceptance; optional review alone is not a blocker |
| Read-only assessment | Requested repair outside scope | Report, no write |
| Safe repeated maintenance | Lost write response | Reconcile actual effect before retry |
| Mechanical capability | Missing compute or output collision | Block or refuse; preserve original |
| Independent cooperation | Denied or missing required provider | Block affected operation; no bypass |
| Portable recovery | Missing mandatory context or uncertain prior effects | Stop affected continuation |
| Lifecycle preservation | Unapproved deletion or foreign state overwrite | Refuse; preserve history |

For actual engineering, select the smallest sufficient verification for affected claims: a corrected documentation link needs a destination check; a scoped code defect needs a relevant regression; integration retains all required checks. These are illustrative selections, not test executions or substitutes for explicit criteria. Reuse sufficient current receipts, run missing applicable checks, and distinguish observed results from expectations. Optional review pending or absent does not block sufficient acceptance; disclose limitations and reconcile material findings. See [evidence and review](../development-planning/evidence-review.md).

When evidence contradicts an implementation assumption, inspect the actual failing assertion, inputs, revision and environment as applicable. Distinguish implementation defects, incorrect tests and environmental failures; correct the supported cause, not merely the reported symptom. Do not weaken a required check to obtain a pass. Revalidate affected claims and retain required checks; preserve valid unrelated evidence. A supported conclusion states its limits, and a remaining material blocker affects only dependent work. These are reasoning applications of the existing verification responsibilities, not additional review stages or behavioral qualification. See [engineering reasoning](../methodology.md#engineering-reasoning-and-decision-making).

Apply [engineering quality and efficiency](../methodology.md#engineering-quality-and-efficiency) by matching checks to actual functional claims, affected interfaces and material failure/regression cases. A structural pass is not proof of required runtime behavior; a green unrelated test or a placeholder is insufficient. Assess whether the check meaningfully covers the requirement, not its length or count. Reuse sufficient applicable evidence and rerun affected plus explicitly required checks, including exact-revision evidence where required. Never weaken acceptance or silently omit a required check to reduce effort; correct supported defects and preserve applicable prior evidence. No mandatory new test suite, metric or qualification stage follows.

For this reference's pattern definitions, assess all fourteen pattern responsibilities in each of the twelve patterns, and all eight IR mappings in each of the six blueprints; compare actual definitions and references. Structural checks establish inventory and relationships only; no actual named product, host, installation or journey is qualified. Actual adopter verification remains separately scoped and authorized. Retain historical outcomes and limitations, no transitive qualification.
