# Source distribution and adoption

For lifecycle upgrade discovery and adoption, see [compatibility](../installation-lifecycle/compatibility.md) and [upgrades](../installation-lifecycle/upgrades.md).

A distribution supplies reusable product material, not adopter identity or authority. Select a trusted origin and preserve license and notices.

| Distribution type | Record |
|---|---|
| Source branch | Repository, branch name and exact resolved commit |
| Version tag | Repository, tag name and exact resolved commit (peel annotated tag when applicable) |
| Package | Package name/version, origin, exact artifact digest with algorithm, available source provenance |

Branches and tags can move. A package digest identifies bytes, not publisher authenticity or source correspondence; verify trusted origin and available provenance separately. Do not invent source SHAs. Record missing provenance and block affected adoption until resolved or explicitly accepted within applicable policy.

## Adoption sequence

1. Discover trusted product and intended capability; establish owner scope.
2. Resolve exact distribution; review provenance, license, compatibility and contents.
3. Inspect adopter repository, existing installations and refs including prefix collisions.
4. Establish an authorized dedicated branch from a reviewed baseline; do not overwrite an existing installation.
5. Transfer only approved reusable material, excluding unrelated adopter records and secrets.
6. Initialize independent identity, configuration and state or durable references; record source and target binding.
7. Inspect actual resulting structure, ownership, paths, permissions and evidence route. Execute only authorized applicable checks; structural review does not establish behavioral qualification.
8. Establish discoverable metadata and initial record. Resolve actual installation revision externally. Optional catalog updates require separate approval.

If repeated, discover the existing instance and decide whether this is a no-op, upgrade, repair or separately authorized new installation. Do not duplicate state or identities. Read back uncertain outcomes before retrying. Adoption/activation requires owner review and verification suitable for intended use. Formal qualification of mature capabilities is separate from reference development. See [branch patterns](branch-patterns.md), [ownership](ownership.md) and [lifecycle](../lifecycle-guide.md).

For reusable material selection and exact file identity see [Portable manifest responsibilities](../installation-workflows/distribution-manifest.md).

## Practical distribution preparation and adoption

Start from an actual completed or adequately scoped reusable product, not its development ledger or a description of unimplemented functionality. Reuse [functional construction evidence](../implementation-patterns/verification.md#functional-construction-evidence), existing source distribution responsibilities and [portable manifest responsibilities](../installation-workflows/distribution-manifest.md). The following are practical applications, not a new publication process or installer.

**Source preparation.** The product maintainer identifies the intended reusable version, operating and verification entry points, selected architecture, dependencies, configuration defaults, state initialization and lifecycle behavior. Resolve the exact source revision; inventory actual reusable material and applicable rights, notices, provenance and supported environments. Where the product promises mechanical behavior, include the actual implementation and applicable evidence, not only an instruction describing it. Keep adopter identities, credentials, private data, approval records, unrelated adopter/project history and prior adopter receipts out of reusable material; preserve required reusable-source history, provenance and notices under applicable rights. Reusable empty defaults or schemas are not actual adopter state. Retain required attribution and distribution provenance; no broader rights follow from source availability. The BNAI reference has its own limited [reuse terms](../../NOTICE.md), not a grant for independently authored products or third-party materials.

**Distribution selection.** A source branch or tag must resolve to the selected exact commit; a package must have an exact artifact identity and trusted origin, with available source provenance. Neither a version label, matching branch name nor digest proves publisher authenticity, compatibility, license or authority. Do not substitute a newer distribution because a mutable ref moved. Assess actual applicable dependencies, compatibility, permissions and intended consumers before proposing transfer. Unknown prerequisites block affected adoption, not unrelated authorized work. Preparation is distinct from public release, and source completion does not itself verify a distribution.

**Independent adoption.** Use the [practical adoption route](../installation-workflows/shared-workflow.md#practical-independent-adoption) to establish actual target, selected material, ownership, preview, authority, safe effects, initialization and readback. A new installation may be on a reviewed genuinely empty baseline or a suitable approved populated baseline; never empty main or delete inherited files merely to satisfy a branch name. Discover existing instances before selecting no change, repair, upgrade or new installation. Establish one canonical dedicated branch and independent identity, configuration and state per installation. No sibling product, installation order, shared registry or synchronized version is inherently required. Adopter discovery, activation and operation use their own verified prerequisites and authority.

Source preparation, authorized transfer and verified installed-instance effects are distinct claims. An intended manifest or successful source CI cannot establish adoption. No actual distribution publication, installation or interoperability result is asserted here.
