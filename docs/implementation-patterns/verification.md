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

## Functional construction evidence

Apply the existing verification and acceptance responsibilities to the actual product being constructed. For each required outcome, recover its approved significance, intended operation and observable success; identify the actual artifact or interface that realizes it, applicable inputs and effects, expected positive behavior, material negative case and regression assertions. Use existing plan, tests and evidence records as appropriate, not a new required traceability schema.

| Required outcome (illustrative) | Implementation to inspect or exercise | Relevant evidence |
| --- | --- | --- |
| Reasoning-based specialist review | Applicable instructions, source inspection and report procedure | Pinned actual sources and grounded findings when a review is performed; structural guidance alone is not observed agent behavior |
| Persistent record management | Canonical record semantics and the actual supported create/revise/retrieve operations | Relevant valid and conflicting input behavior, ownership, actual readback and history preservation |
| Mechanical check or transformation | Actual executable implementation, required interface and dependency/environment binding | Actual execution against appropriate inputs, expected outputs, failures, effects and preservation; source-only inspection cannot prove mechanical functionality |
| Independent optional interfaces | Actual interfaces exposing the selected capability | Applicable invocation and result behavior, actual compatibility when claimed, no implicit authority transfer or required sibling product |
| Completed reusable source | Required functionality, entry, contracts and applicable lifecycle responsibilities | Current accepted evidence for required outcomes and affected regressions; distribution identity, rights and adopter state remain separate |

Match VE categories to the actual claim and scope. Check applicable success, material failure and regression cases, actual integrated behavior when required, and retained unaffected contracts. Record the exact input/output revisions, environment, actual results and limitations as applicable. Reconcile unavailable, failing or uncertain evidence; do not mark a required unexecuted operation complete. A justified non-applicable check is not a pass. Use the existing gates for engineering acceptance, integration and publication separately. Stop unnecessary expansion once the required outcome is sufficiently supported; preserve required missing work as a blocker, not optional debt.

The six blueprint construction annotations are source-level examples; no mechanical product, adopter installation, fresh-agent trial or additional qualification was executed by this reference checkpoint. See [adopter conformance](../adopter-conformance/README.md).
