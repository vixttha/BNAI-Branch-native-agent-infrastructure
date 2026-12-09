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
