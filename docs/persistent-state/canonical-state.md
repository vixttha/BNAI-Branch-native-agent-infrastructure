# Canonical state and ownership

One identifiable canonical authority per responsibility does not imply a single file or database. Different responsibilities or fields may have distinct authoritative sources with explicit boundaries. A shared record may have several views but no ambiguous competing authority.

| Classification | Meaning |
|---|---|
| Canonical | Authoritative information for a defined responsibility |
| Derived | Generated representation of canonical information |
| Replica | Synchronized copy, with explicit source and freshness |
| Historical | Retained previous state or observation |

Information authority determines what is recorded; modification authority determines who may change it; decision authority determines who may approve the underlying action. A canonical record is not necessarily current, correct, or proof of authorization: verify provenance, revisions, actual external facts and [delegation](../agent-contract/authority.md).

## Authority descriptor

| Property | Purpose |
|---|---|
| Responsibility | Record/field governed |
| Canonical location | Authoritative source or durable binding |
| Owner | Maintenance responsibility |
| Revision mechanism | Establish actual version |
| Mutation policy | Authorized change conditions |
| Derived representations | Dependent copies/views |
| Reconciliation policy | Conflict handling |
| Recovery path | Unavailable/corrupt state recovery |

Use existing metadata or documentation; no mandatory descriptor format. Apply [installation ownership](../installation/ownership.md): product-controlled defaults and schemas differ from adopter-owned records. Unknown or mixed ownership blocks destructive updates. No unrelated adopter state imported.

Illustrative development-governance mapping, not an audit of VIB: version-to-issue association may be canonical in a product record, actual issue status in GitHub, repository revision in Git, executed result in CI evidence, and merge approval in a verifiable owner decision. Dashboard is derived. A local ledger cannot override the actual external issue status; an external issue need not determine the product's version association. When they disagree, reconcile according to defined authority and actual observed facts; never choose by latest timestamp alone.

For a feature catalog, the individual feature record may be canonical, generated catalog derived, designated Notion copy replica, and prior pinned revision historical. Fix an incorrect generated catalog from the canonical source rather than rewriting the feature to match. See [synchronization](synchronization.md) and [representations](representations.md).

For shared information across installations use [canonical responsibility and disclosure](../multi-installation/information.md); references and replicas do not transfer authority.
