# Human and LLM-readable capability navigation

Use one identifiable canonical behavioral definition per capability and generate or link views from it. Reuse [persistent-state representations](../persistent-state/representations.md) and [progressive context loading](../agent-contract/context-loading.md); do not treat a stale catalog as authoritative or grant permission through an index.

| View | Purpose |
|---|---|
| Human | Clickable catalog, descriptions, examples and diagrams |
| LLM | Stable IDs, purpose, category, effects, dependencies and links |
| Execution | Applicable invocation, input/output contracts and implementation bindings |

Each view identifies source, applicable revision or freshness limitation, scope and representation policy. Keep relationship targets resolvable and scoped. Show omissions/unsupported interfaces and distinguish declared from observed availability. No mandatory format, catalog generator or visualization engine.

| Discovery tier | Content |
|---|---|
| Initial | ID, purpose, category and potential effects |
| Selection | Availability, dependencies, authority and alternatives |
| Preparation | Detailed inputs, constraints, implementation and recovery |
| Verification | Actual output criteria and evidence |

This is task-specific progressive loading, not a substitute for mandatory core instructions. Load any necessary prerequisite earlier; do not skip applicable authority or safety constraints. Resolve current installation/target revisions before sensitive action. A compact installation may use one navigable document. Larger products may derive structured indexes and human catalogs from the same definitions without reading all implementations. See [discovery](discovery.md) and [illustrative catalog](../examples/capability-catalog.json).
