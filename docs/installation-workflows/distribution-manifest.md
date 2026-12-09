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

## Practical material and record selection

Use the existing PM-01–18 responsibilities to select the smallest complete reusable material set. The following examples illustrate how to apply them, not a mandatory directory structure or schema.

| Material (illustrative) | Practical disposition |
|---|---|
| Required procedure, implementation, license or notice | Include actual approved reusable bytes and relevant mode/identity; missing required material blocks affected adoption |
| Conditional specialist contract or interface | Resolve condition from selected layers and actual intended capability; include if applicable, otherwise record why not |
| Optional example or reference guide | Include only if useful and permitted; omission must not weaken any requirement |
| Reusable configuration defaults or empty state representation | Treat as source-owned defaults, initialize independent adopter values only within scope; do not replace actual settings or records |
| Existing adopter records, private configuration, credentials, prior receipts | Exclude foreign material; preserve authorized target-owned material and history |
| Generated output or external reference | Distinguish reproducible artifact from historical evidence; regenerate or bind only where authorized and supported, never copy foreign state |

Use the existing [illustrative distribution](../examples/portable-distribution-manifest.json), [installation plan](../examples/installation-plan.json) and [intended installation](../examples/portable-installation-manifest.json) together to understand the three logical records. The distribution identifies what can be selected; the plan binds selected items to authorized destinations and preservation intent; the installation records actual observed instance facts after readback. The sample installation is intended, not observed: actual revision/material and effects remain unknown, pins are fictional and checks not run. These samples neither grant permissions nor prescribe JSON or filenames. A manifest may use durable references to canonical information instead of duplicating records.

For each selected file, reconcile actual source identity, approved destination, relevant type/mode and ownership using [file identity](file-identity.md) and [preservation](preservation.md). Do not infer equivalence from a filename or hash alone; supported transformations require an explicit resulting identity and verified effect. Keep original distribution, target baseline, observed installation revision and state references distinct. Do not silently omit required material, copy an entire branch without selection, or import a provider's unrelated development ledger.
