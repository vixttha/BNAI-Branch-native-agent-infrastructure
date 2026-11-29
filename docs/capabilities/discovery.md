# Discovery and availability

Discover operations without requiring the entire implementation or a centralized registry. Resolve trusted installation identity and exact applicable definition; load mandatory core instructions before applicable operations.

| ID | Level | Question |
|---|---|---|
| DL-01 | Product | What functions does the reusable product declare? |
| DL-02 | Installation | Which definitions, implementations and configuration are present or bound? |
| DL-03 | Session | Which requested operations are actually accessible and authorized in this environment? |

## Availability dimensions

| Condition | Meaning |
|---|---|
| Declared | Product defines capability |
| Present | Applicable definition is installed/bound |
| Enabled | Configuration permits potential use |
| Available | Required environment, dependencies and interface accessible |
| Authorized | Specific invocation within verified authority |
| Ready | Applicable execution prerequisites established |
| Deprecated | Replacement or removal intended |
| Retired | Ordinary support ended |

Conditions are not a single linear state machine. Readiness is scoped to request, revision, time and environment, requires all applicable prerequisites including authorization, and is not execution evidence. Unknown differs from false; report blocked condition and reason rather than invent availability. Deprecated may remain supported under documented restrictions; retired is not eligible for ordinary execution. Recheck stale observations before writes.

Illustration: mesh optimization can be declared, present and enabled but unavailable without compatible Blender compute. Repository inspection can be available but unauthorized for a private target. Production merge may be available mechanically but reserved pending specific approval. Do not substitute broader operations or install missing dependencies implicitly.

[Illustrative catalog](../examples/capability-catalog.json) shows product-level discovery only, not actual installation/session availability. Use [navigation](navigation.md), [effects](effects.md), [installation discovery](../installation/discovery.md) and [execution profiles](../execution.md).
