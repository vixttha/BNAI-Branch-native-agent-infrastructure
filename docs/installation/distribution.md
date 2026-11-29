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
