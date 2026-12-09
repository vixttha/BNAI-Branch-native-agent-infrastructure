# Execution selection and scoped fallback

CHP-D12, D13. Reuse [execution profiles](../execution.md), [execution models](../capabilities/execution-models.md) and [capability mappings](capability-mapping.md). A host can reason without performing mechanical work; a repository connector is not a local shell, and a remote service does not imply local compute. Identify actual environment, operation requirements, compatible tools and versions, target/workspace, resource limits, privacy, cost, permissions, timeout/cancellation and evidence before execution.

| Condition | Disposition |
| --- | --- |
| Connector available, CLI unavailable | Use sufficient authorized repository operations only |
| Required mechanical environment unavailable | Block affected mechanical operation |
| Native registration unsupported | Use permitted manual guidance if sufficient; disclose difference |
| MCP unavailable | Use another authorized semantically sufficient interface if safeguards hold |
| Required evidence inaccessible | Hold affected acceptance conclusion |
| Operation denied | Stop affected operation; never route around denial |
| Prior effect uncertain | Reconcile actual state before repetition |
| Required context unavailable or conflict unresolved | Restrict to safely separable authorized work |

For an unavailable mechanism, identify whether the problem is availability, denial, unknown readiness or incompatibility. A denial or unresolved authority cannot be treated as ordinary fallback. For an otherwise permissible alternative, verify equivalent applicable semantics or an explicitly scoped subset sufficient for the objective, permissions, prerequisites, actual environment, revision safeguards, privacy/cost and evidence requirements; rebind and assess readiness before operation. If insufficient, block and report. Do not install missing dependencies, acquire credentials, broaden effects or spend implicitly.

Apply [adaptive execution](../methodology.md#adaptive-execution-and-problem-resolution) when the initial mechanism cannot achieve the authorized outcome. Distinguish missing optional tools, unavailable required facilities, incompatible environments, pending operations and explicit denial. A compatible authorized public runner may supply required mechanical evidence; source inspection or a connector metadata read cannot replace required actual execution. Use an alternative only when its applicable semantics, authority, revision safeguards, resources and evidence are sufficient; reassess actual effects before repeating mutations. Continue independent authorized work if an essential facility remains unavailable and identify the precise limitation. No mandatory fallback chain or new execution engine; no implicit cost or scope expansion.

Public reference checks use standard free GitHub-hosted runners; no runner needed for advisory inspection. Other products may select appropriate independently authorized profiles under existing principles. No claim that an actual harness or compute environment was exercised here.

## Practical environment readiness

Select the actual execution profile by the required operation, not the agent's brand or apparent tool count. The [existing execution profiles](../execution.md) remain authoritative. Resolve operation requirements and current bindings with [practical task readiness](capability-mapping.md#practical-task-readiness), then assess compatible implementation/version, dependency and input availability, workspace or remote target, expected effects, actual access and safeguards, privacy, resource limits, cost, timeout/cancellation and evidence. Use only authorized and sufficient facilities. Public reference CI uses free standard GitHub-hosted runners; do not add compute, install software, dispatch private inputs publicly or incur costs implicitly.

| Actual situation (illustrative) | Appropriate scoped disposition |
|---|---|
| Authorized connector can inspect pinned repository; no shell available | Complete supported source inspection; do not claim arbitrary commands or mechanical tests |
| Authorized compatible public runner can run the required reference check | Use the existing permitted workflow, verify actual checkout/run/job/environment/results; metadata alone is not execution proof |
| Optional native package or interface unavailable | Continue with sufficient authorized manual guidance or an equivalent applicable mapping; distinguish subset and native registration |
| Required runtime, dependency, access or evidence unavailable | Identify precise affected requirement and blocker; use a sufficient permitted alternative if established, otherwise hold affected work or acceptance |
| Operation explicitly denied or authority unresolved | Stop affected operation; no alternate account, interface or environment as denial bypass |
| Operation pending, failed or response uncertain | Check actual status and effects; pending is not failure, failure does not prove no effect, unknown is not safe to retry |

A host may support some required work and not other work. Separate optional limitations from material blockers, pending work, observed failure and unknown effects. Apply [adaptive execution](../methodology.md#adaptive-execution-and-problem-resolution) to diagnose the smallest relevant cause and select a bounded correction or semantically sufficient permitted alternative. Rebind target, implementation, environment, authority and applicable safeguards before a changed mechanism is used; preserve required verification and privacy/cost restrictions. Reconcile actual effects first using [continuity](continuity.md#practical-continuation-after-environment-change). Do not treat structural review as a substitute for required mechanical or interface evidence, and do not restart unrelated work.

For a useful result, report actual completed scope and supporting source or execution evidence, any observed side effects, unverified claims and the precise remaining prerequisite or reserved decision when applicable. Reuse existing evidence records and required gates. [Compatibility](compatibility.md) remains claim-specific; revalidate affected claims on changes and preserve sufficient unaffected evidence. No mandatory diagnostic suite, environment certification, fallback chain, new runner or host integration follows. These situations are illustrative; this reference checkpoint does not exercise a live adopter capability or qualify a named host.
