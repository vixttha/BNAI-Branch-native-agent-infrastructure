# Permanent branch patterns

For a **BNAI installation**, the canonical installation is one independently maintained dedicated branch per product installation in the adopter repository. Long-lived by policy, not immutable, and not an ordinary feature branch. A branch is an organizational and revision boundary, not a security boundary: provider permissions, execution isolation and authorized tools enforce access. This BNAI installation pattern is distinct from the repository-level home of a Repo Agent; see [AIBCR-001 agent architecture identity](identity.md).

## Branch-purpose classification (AIBCR-001)

Classify the purpose of relevant branches independently from whether a branch is a verified BNAI installation. These are semantic purpose labels, not mandatory branch names, an exhaustive Git taxonomy, an installation-discovery status or a permission grant. Use flexible existing metadata or documentation; no registry or universal schema is required.

| Purpose classification | Meaning | Does not establish |
|---|---|---|
| `repo-agent-home` | Explicit canonical repository-level home of a Repo Agent. | A BNAI installation or authority over every repository branch. |
| `bnai-installation` | Dedicated canonical branch of a BNAI installation, after identity and installation discovery are verified. | Authority over the project target or other installations. |
| `project-workspace` | Project source, assets or work in progress. | An agent identity or BNAI installation. |
| `product-tool` | Independent product, reusable tool or adopted product copy. | An agent merely because it contains instructions or tools. |
| `data-memory` | Persistent application data, memory or records. | A BNAI installation or agent home. |
| `history-archive` | Historical records, retired material or checkpoints. | An active canonical installation. |
| `release-distribution` | Release, package or distributable artifacts. | An installed agent or adopter state. |
| `experimental` | Isolated exploration, prototypes, tests or qualification trials/fixtures. | Production authority, a canonical installation or qualification success. |
| `unclassified` | Purpose has not been established from sufficient evidence. | Any inferred identity, ownership or permission. |

A branch may have multiple purposes when each is explicitly declared and its ownership, canonical responsibilities and boundaries remain unambiguous. Record a primary purpose and any applicable secondary purposes where that distinction is useful. Purpose classification is not mutually exclusive, but BNAI installation identity still requires exactly one canonical active branch per installation. A Repo Agent may operate on separate project-workspace branches; those workspaces do not become agent installations. A default branch is a `repo-agent-home` only when the Repo Agent identity explicitly declares and verifies that binding. A branch name, `AGENTS.md`, README or manifest alone is not proof.

Branch purpose, BNAI installation-discovery status, capability readiness and authority are separate determinations. An unknown or conflicting purpose must not be guessed; block affected writes while independently authorized inspection may continue.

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
