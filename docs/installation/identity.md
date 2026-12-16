# Installation identity

For continuity, relocation and replacement, see [Installation Lifecycle Architecture](../installation-lifecycle/continuity.md).

Identity answers what is installed, where it belongs and which exact state is being inspected. It does not grant authority. Human-readable records, JSON or existing product manifests may satisfy these responsibilities.

| Identity | Required information | Change boundary |
|---|---|---|
| Product | Stable product ID and declared product version | Product identity changes only for a distinct product; version changes on product evolution |
| Source | Where source is available: source repository identity and exact immutable source commit | Source revision changes independently of a release or installation |
| Distribution | If a supported distribution exists: authorized origin/release, exact source or artifact identity, digest, provenance and applicable rights; otherwise record that it is unavailable | New authorized distribution selection |
| Package | If the product defines a package: package ID/version, exact manifest or content digest and selected profile/material set | Package contents, profile or package version changes |
| Documentation | If separately versioned: documentation source and exact revision or documentation version | Documentation can change independently of package and product versions |
| Installation | Stable installation ID, namespace, adopter host repository identity, canonical installation branch locator and observed installation head | New independent instance; approved rename preserves ID only after verified continuity |
| Host repository | Provider-stable adopter repository ID where available, plus observed host branch/revision | Host product revision changes independently of installation head |
| Target | Authorized operation repository/ref and exact observed baseline revision | Approved operation-scope or target change |
| Schema | If machine-readable metadata/records are used: format identity and schema version | Format evolves independently of product, package and documentation versions |
| State | If persistent adopter state exists: canonical location or durable reference and observed revision/digest | Each state change |

Record metadata format/schema version where machine-readable. Repository names and branches are mutable locators; use provider-stable repository identifiers where available and reconcile renames/transfers with owner approval. Reject mismatched adopter binding or ambiguous duplicate installation IDs. Installation IDs must be unique in their declared namespace, not necessarily globally.

These roles may point to the same immutable object only when evidence establishes that equivalence. An inapplicable package, documentation version, schema or external-state binding is not a missing requirement; record it as not applicable only when the selected product and operation do not depend on it. A required but unavailable distribution or binding remains an explicit blocker. Do not collapse source, authorized distribution, package contents, documentation, installation head, host repository revision, operation target or adopter-state revision into one "version." A documentation update does not prove a package update; a host main commit does not prove the installation branch changed; and an installation branch commit does not prove its external state changed.

Resolve installation Git SHA externally and pin reads there. Do not embed a commit's own SHA in its content. A branch or tag name alone is not a pin. External state needs its own revision/digest or explicit limitation.

The [illustrative manifest](../examples/installation-manifest.json) uses fictional repository names and a fictional full-length commit. It is not a universal schema, authority grant, tested installation or command. Layer choices are descriptive; schema version identifies the example format only.

For missing identity or provenance, use [discovery classifications](discovery.md), report missing information and block affected writes. Owner authorization and provider enforcement remain separate.

Resolve cross-installation references using [namespaced addressing](../multi-installation/discovery.md); a shared owner, repository or branch name does not establish identity or authority.
