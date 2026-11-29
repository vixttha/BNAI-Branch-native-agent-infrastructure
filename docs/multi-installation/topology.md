# Independent installation topology

Retain IA-D01: each canonical installation has its own dedicated persistent branch. Product, distribution, adopter project, installation, canonical branch, execution environment and shared operation target are distinct. Independent branches are organizational and revision boundaries, not security boundaries.

Multiple instances of one product require separately authorized identities and unambiguous state bindings. An umbrella branch containing product directories is not the canonical topology; any such extension needs separate assessment. Cooperation is optional. Cross-repository work requires separate identity, target, permission, scope and disclosure checks; common ownership alone grants nothing.

```mermaid
flowchart LR
  A[Installation A: own branch] <-->|Explicit relationship| B[Installation B: own branch]
  A --> T[Shared target, if authorized]
  B --> T
```

A relationship is not a common state store or permission grant. Apply [shared-resource safeguards](concurrency.md) to the actual target. See [installation branch patterns](../installation/branch-patterns.md).
