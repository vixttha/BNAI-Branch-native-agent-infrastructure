# Portable manifest responsibilities

Three logical records: distribution (source-owned reusable material), [plan](installation-plan.md) (operation-specific intent), [installation](installation-manifest.md) (adopter-owned installed-instance binding). They may share a format/file or use references; no mandatory filename/schema. Actual evidence remains separate. A source distribution is not an adopter ledger.

| ID | Responsibility | Primary record |
|---|---|---|
| PM-01 | Manifest format and version | Applicable records |
| PM-02 | Product identity and version | Distribution |
| PM-03 | Distribution origin | Distribution |
| PM-04 | Exact source revision or artifact digest | Distribution |
| PM-05 | Source provenance | Distribution |
| PM-06 | Selected layers and profile | Distribution / Plan |
| PM-07 | Required material | Distribution |
| PM-08 | Conditional and optional material | Distribution / Plan |
| PM-09 | Source-to-destination mapping | Plan |
| PM-10 | File identity and integrity | Distribution / Installation |
| PM-11 | Ownership classification | Applicable records |
| PM-12 | Modification and preservation policy | Plan / Installation |
| PM-13 | Configuration initialization | Plan / Installation |
| PM-14 | Persistent-state initialization or binding | Plan / Installation |
| PM-15 | Dependencies and prerequisites | Distribution / Plan |
| PM-16 | Licensing and notices | Distribution / Installation |
| PM-17 | Operating and verification entry points | Distribution / Installation |
| PM-18 | Installation identity, local deviations and lifecycle references | Installation |

Record stable product ID and version, trusted branch/tag resolved to commit or package origin and artifact digest/algorithm, available provenance, profile/layers, required material and applicable conditions, optional material, file identities, ownership and license/notices, prerequisites, entry points and update policy. Distinguish source authenticity, permission and integrity; a hash alone proves neither authority nor authenticity. Do not embed an enclosing revision or unqualified self-digest; resolve externally. Preserve license and notice material as actually required, not as a new ownership class.

Required items must be included if applicable; conditional items require a resolved condition and become required when applicable; unresolved conditions block affected selection. Optional material may be omitted only without weakening requirements. Excluded material must not transfer (foreign adopter identities, ledgers, credentials, private config and unsafe generated artifacts). Enumerate actual selected files, not blind directory copies. Missing required material blocks adoption. See [illustrative distribution](../examples/portable-distribution-manifest.json) and [distribution architecture](../installation/distribution.md).
