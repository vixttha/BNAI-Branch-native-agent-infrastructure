# Human and LLM-readable state

Use shared canonical information with representations suited to humans and machine-assisted navigation. Do not create independently editable competing authorities by default.

| Representation | Purpose |
|---|---|
| Canonical records | Authoritative engineering information |
| Machine-readable navigation | Stable IDs, typed relationships, indexes, explicit state references |
| Human-readable navigation | Explanations, clickable catalogs, status and source links |
| Visual representation | Relationships, dependencies and workflow diagrams |

| Format | Illustrative use |
|---|---|
| Markdown | Decisions, rationale and human navigation |
| JSON | Structured records and deterministic processing |
| YAML | Configuration and declarations |
| CSV | Tabular exchange/export |
| SQLite or SQL-backed store | Relational queries and transactions if justified |
| Mermaid | Derived relationship diagrams |
| HTML | Generated catalogs and dashboards |

No mandatory format or visualization engine. Each derived view identifies canonical source, relevant revision or freshness limit, generation policy and intended scope; mark stale or incomplete views. Where deterministic generation is appropriate, use stable ordering and explicit mappings; do not claim reproducibility without verification. Rebuildable views need not be retained indefinitely. Apply access control and data minimization before projecting to public views.

| Relationship | Example |
|---|---|
| Implements | Issue implements feature |
| Depends on | Feature depends on feature |
| Verifies | Test verifies requirement |
| Supersedes | Decision supersedes earlier decision |
| Produces | Operation produces artifact |
| Blocks | Finding blocks assignment |
| Derived from | Catalog entry derived from canonical record |

Use stable identifiers, direction, intended target namespace and resolvable references; distinguish absent, inaccessible and dangling links. Relationship types are examples, not universal schema. Do not imply a relationship is verified merely because a diagram depicts it.

```mermaid
flowchart TD
  I[Idea] -->|refined into| F[Feature]
  T[Development issue] -->|implements| F
  D[Decision] -->|authorizes scoped work| T
  V[Verification] -->|verifies| T
  T -->|included in| C[Version checkpoint]
```

Illustrative navigation only; actual cross-installation coordination is deferred. Use [canonical state](canonical-state.md) and [synchronization](synchronization.md) to establish authority and freshness. Human and LLM views should link back to the same governing records rather than require repeated reading of complete history.
