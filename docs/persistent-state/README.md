# Persistent State Architecture

Persistent state is durable, adopter-bound engineering information recoverable across sessions through Layer 1. This architecture expands the substrate; it is not a sixth layer, storage engine, mandatory database or universal ledger. The optional [Agent Operating Contract](../agent-contract/README.md) explains how agents interpret and operate state. Use the [installation architecture](../installation/README.md), [methodology](../methodology.md) and [principles](../principles.md). Owner-approved [issue #14](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/14).

## Approved decisions

| ID | Decision |
|---|---|
| PS-D01 | One identifiable canonical authority per responsibility. |
| PS-D02 | Flexible storage; repository-native preferred. |
| PS-D03 | Standard logical categories, product-specific records. |
| PS-D04 | Git history plus semantic records when needed. |
| PS-D05 | Smallest suitable concurrency model. |
| PS-D06 | Explicit canonical authority and synchronization policies. |
| PS-D07 | Operation-specific repetition and recovery semantics. |
| PS-D08 | Revision-bound snapshots and authorized recovery. |
| PS-D09 | Shared canonical information with appropriate derived views. |
| PS-D10 | Compact, structured and extended recommended profiles. |

```mermaid
flowchart TD
  A[Authorized agent or human] --> I[Applicable operating instructions]
  I --> B[Permanent installation and durable bindings]
  B --> C[Canonical state per responsibility]
  C --> V[Human and machine-readable views]
  C --> H[History and recovery references]
  C -. authorized synchronization .-> E[Optional external state]
```

The branch anchors identity, discovery and recovery; durable external bindings are allowed. No agent memory, instruction or derived view independently grants authority.

## Nine logical state categories

| ID | Category | Content | Update pattern |
|---|---|---|---|
| PS-01 | Identity and binding | Installation, provenance, target | Infrequent |
| PS-02 | Configuration | Adopter settings and preferences | Controlled |
| PS-03 | Operational | Assignments, progress, pending work | Frequent |
| PS-04 | Domain | Product-specific engineering records | Product-dependent |
| PS-05 | Decision | Requirements, decisions and approval references | Controlled |
| PS-06 | Historical | Prior states and meaningful transitions | Retained/reconciled |
| PS-07 | Evidence | Actual verification and receipts | After observation |
| PS-08 | Continuity | Handoffs, recovery and outstanding operations | As needed |
| PS-09 | Derived | Catalogs, indexes, dashboards | Regenerate/synchronize |

Categories are responsibilities, not required separate files. A record can serve multiple categories; avoid duplicate authoritative information. Maintain applicable state and essential recoverable identity, instructions, state and evidence paths. Empty initial state is valid when appropriate. Domain examples: VIB versions/issues; Provenistem features; Veraphify verification; README HQ documentation plans; Brand Identity design decisions; Lydite test records; BART asset records. These are illustrations, not new audits.

## Fifteen invariants

Refine the six existing laws, isolation/safety, installation and AOC invariants without replacing them.

| ID | Invariant |
|---|---|
| PS-I01 | State is recoverable independently of chat memory. |
| PS-I02 | State is bound to the correct installation and adopter. |
| PS-I03 | Canonical authority is identifiable per responsibility. |
| PS-I04 | Derived and replicated state is distinguishable from canonical state. |
| PS-I05 | Record identity and applicable schema are recoverable. |
| PS-I06 | State changes remain within authorized scope. |
| PS-I07 | Relevant revisions are established before sensitive operations. |
| PS-I08 | Stale or conflicting writes cannot silently overwrite newer state. |
| PS-I09 | Repeated and interrupted operations have defined recovery behavior. |
| PS-I10 | Attempted operations are distinguished from verified outcomes. |
| PS-I11 | Historical evidence remains appropriately recoverable. |
| PS-I12 | Upgrades preserve or explicitly migrate adopter state. |
| PS-I13 | External state has identifiable bindings and synchronization policies. |
| PS-I14 | Retention respects privacy, security and recovery requirements. |
| PS-I15 | No mandatory storage engine, database, ledger or external service. |

## Reader routes

| Need | Guide |
|---|---|
| Identify authoritative information | [Canonical state](canonical-state.md) |
| Select storage | [Storage patterns](storage-patterns.md) |
| Identify records/revisions | [Identity](identity.md) |
| Change state | [Transitions](transitions.md) |
| Reconcile discrepancies | [Synchronization](synchronization.md) |
| Avoid stale writes | [Concurrency](concurrency.md) |
| Recover uncertain effects | [Operations](operations.md) |
| Retain history | [History](history.md) |
| Restore state | [Recovery](recovery.md) |
| Navigate information | [Representations](representations.md) |
| Choose complexity and examples | [Profiles](profiles.md) |

Layer 1 holds or binds state; Layer 2 may describe operating procedures; optional Layer 3 guidance, Layer 4 CLI and Layer 5 MCP may access authorized state through existing [interfaces](../composition.md). No optional layer becomes mandatory. Actual storage enforcement, migration tooling, cross-installation transactions, visualization engines and formal qualification are outside this development checkpoint.

See the [installation home proposal](../installation/homes.md) for the dedicated, default and local profiles and their recovery checks. Existing branch requirements remain in force.
