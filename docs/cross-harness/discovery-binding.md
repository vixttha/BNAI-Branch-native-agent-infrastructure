# Authorized discovery and revision binding

CHP-D04; CHP-C02 Host Binding Contract. Specialize [installation discovery](../installation/discovery.md) and [multi-installation discovery](../multi-installation/discovery.md). Discovery starts with authorized inspection scope, not an unrestricted scan. Accept a known target, direct ref or permitted targeted search. Optional native indexes are hints; report actual coverage and pagination limits. No central registry required.

1. Establish applicable read authority and intended target; choose an available authorized repository mechanism.
2. Resolve actual canonical branch and source, reference, target and state revisions independently. Inspect entry and metadata at the resolved pins, not a moving name.
3. Bind product and installation identity, adopter/target repository, canonical branch, applicable contract revision, assignment and session/activation context. Check actual target against authorized scope.
4. Compare identity, ownership, source provenance, state references and relevant dependencies. Detect duplicate identities or stale indexes; do not silently merge distinct instances.
5. Record coverage, limits and unresolved items, classify using the canonical definitions below, refresh affected findings when revisions change. Discovery alone grants no mutation or voluntary activation.

| Classification | Meaning |
| --- | --- |
| Discovered | Recoverable identity and target binding established; essential responsibilities identified |
| Partial | Accessible evidence incomplete or essential responsibilities unresolved |
| Conflicting | Positive evidence of inconsistent identity, provenance, canonical ref or target |
| Inaccessible | Required sources cannot be accessed sufficiently |
| Not an installation | For BNAI installation discovery, sufficient positive evidence that this candidate does not meet the BNAI Layer 1 installation definition; this does not establish that no Repo Agent or other agent architecture exists. |

Inaccessible is not absent. A familiar branch name, copied manifest or a repository connector's presence is insufficient binding evidence. If the target is unclear, do not select an unrelated project or guess a pin. Preserve the actual state, seek the specific missing information, and continue only safely separable authorized inspection. Never copy foreign adopter state. See [activation](activation.md), [authority](authority.md) and [continuity](continuity.md).
