# Permanent branch patterns

The canonical installation is one independently maintained dedicated branch per product installation in the adopter repository. Long-lived by policy, not immutable, and not an ordinary feature branch. A branch is an organizational and revision boundary, not a security boundary: provider permissions, execution isolation and authorized tools enforce access.

| Pattern | Status | Benefit | Tradeoff |
|---|---|---|---|
| A — Dedicated independent branch | Canonical | Independent state, upgrades and discovery | More refs and coordination |
| B — Product-specific branch family | Supported | Isolated migration, staging or archive | Canonical state must remain unambiguous |
| C — Shared infrastructure branch | Extension under consideration, not canonical | Fewer refs | Coupled history and upgrades; independent installation boundary unresolved |

Example A: main, VIB and Provenistem are separate refs (illustrative only). Do not merge an installation branch wholesale into product main. An optional catalog on main requires owner authorization; no catalog is required.

Example B: use sibling refs such as `infra/tool/active`, `infra/tool/staging` and `infra/tool/archive` where the parent prefix is not itself a ref. Declare exactly one canonical active ref for that installation. Staging is not an alternative canonical writer; reconcile under approved scope before promotion. Git refs cannot collide as `product` and `product/staging`. Inspect actual refs including prefix collisions before creation. Do not infer a family from names alone.

Example C: several products in directories on a shared branch may be useful, but do not establish independent BNAI installations under the current definition. A future extension needs explicit identity, ownership and lifecycle rules.

An empty or existing baseline may be used when approved. A branch created from main inherits its files until intentionally removed or replaced; a blank branch must actually exclude unrelated data. Preserve unrelated refs and avoid force updates. Source and adopter histories need not be joined to transfer reviewed files.

Choose distinct installation identities and state bindings. A fork or clone containing copied metadata is not automatically a new authorized installation. See [identity](identity.md), [ownership](ownership.md) and [discovery](discovery.md).
