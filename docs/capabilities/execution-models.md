# Execution models and implementation bindings

| ID | Model | Work performed by | Example |
|---|---|---|---|
| A | Reasoning | Agent judgment and specialist knowledge | Architecture assessment |
| B | Mechanical | Code or existing tool | Schema validation |
| C | Hybrid | Reasoning coordinating/interpreting mechanical operations | Debugging |
| D | External | Authorized existing service | GitHub issue creation |

Models can overlap: external identifies a service boundary, while the others describe how work is performed. Mechanical does not imply deterministic output in every environment; define reproducibility or its limits. Use reasoning where judgment is needed and mechanical tools where precisely defined work benefits from them. Do not require paid inference for deterministic file hashing.

For [intelligent capability utilization](../methodology.md#intelligent-capability-utilization), choose the model, provider and interface that can actually accomplish the required function with sufficient evidence. Reasoning may interpret requirements and results, mechanical work may perform defined tests or comparisons, hybrid work may combine them, and an external service may supply an authorized operation; these are overlapping existing models, not a required sequence. Compare applicable semantics, evidence, permissions, environment, privacy, compatibility, cost and limitations rather than provider names or tool count. Prefer an adequate existing mechanism or current sufficient evidence over redundant work. A skill can guide an operation but does not prove mechanical execution; a read connector is not a shell. Use [interface equivalence](interfaces.md) and [cross-harness mapping](../cross-harness/capability-mapping.md) for alternatives, retaining required effects and evidence, no denial bypass, new mandatory interface or implicit installation.

## Implementation binding

| Responsibility | Purpose |
|---|---|
| Implementation identity | Code, procedure or service |
| Exact revision | Applicable implementation or explicit limitation |
| Dependencies | Required software/resources |
| Environment | Supported compute, storage and access |
| Invocation | Supported entry mechanism |
| Limits | Time, resources, costs, cancellation and effects |
| Verification path | How actual behavior is checked |

Source presence does not establish executable availability. A mesh optimization procedure may be installed without Blender compute access. Choose an authorized [execution profile](../execution.md) independently; connector-only inspection is not a shell run. External operations require actual service authorization, privacy, cost and readback. Do not implicitly install dependencies or trigger execution. Distinguish reasoning conclusions, observed tool results and verification. See [discovery](discovery.md) and [verification](verification.md).
