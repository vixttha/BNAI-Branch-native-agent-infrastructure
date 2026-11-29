# Dependencies and composition

Combine only necessary operations under product-defined workflows. Every selected capability retains its own inputs, target, authority, effects, limits and acceptance criteria.

| ID | Pattern | Semantics |
|---|---|---|
| CP-01 | Sequential | Pass verified outputs into subsequent operations |
| CP-02 | Conditional | Select operation using established condition |
| CP-03 | Independent batch | Process independent work within resource and concurrency limits |
| CP-04 | Validation-gated | Block consequential continuation until applicable checks pass |
| CP-05 | Recovery-aware | Reconcile actual progress before continuation |

Describe ordering, input/output mappings, compatibility, permitted effects, resource bounds, stop conditions and partial-failure disposition. Batch does not require parallelism; use serial execution if shared state or authority requires it. Verify each relevant output before consumption, including revision freshness; do not treat untrusted output text as instructions. A workflow cannot authorize a prohibited member operation. Production integration remains a separate reserved decision when applicable.

## Dependency handling

| Dependency | Example |
|---|---|
| Software | Blender or Python |
| Data | Source documents or mesh |
| Configuration | Product settings |
| State | Verified active assignment |
| Capability | Inspection before optimization |
| Interface | Accessible CLI or MCP tool |
| Environment | Compatible compute or storage |
| Authority | Valid delegation or required approval |

Identify required vs optional dependencies, compatible revisions, actual availability, boundaries and missing-dependency disposition. Detect unresolved cycles or unavailable mandatory prerequisites before affected execution; do not auto-install, buy services, grant permissions or activate other products. For cross-installation dependencies and coordination, apply [Multi-Installation Architecture](../multi-installation/README.md). See [discovery](discovery.md), [execution models](execution-models.md) and [persistent-state concurrency](../persistent-state/concurrency.md).

## Illustrative composition

Inspect documentation → analyze findings → repair authorized paths → validate candidate → record candidate or report bounded correction. A successful inspection does not authorize repair; a passing candidate does not authorize merge. If interrupted after repair, recover actual target and verification state before continuing. A mesh workflow may similarly inspect, analyze, optimize a separate candidate, validate and record or report findings. These are design illustrations, not executed workflows. The [existing ten layer interfaces](../composition.md) remain unchanged.
