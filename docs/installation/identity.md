# Installation identity

For continuity, relocation and replacement, see [Installation Lifecycle Architecture](../installation-lifecycle/continuity.md).

Identity answers what is installed, where it belongs and which exact state is being inspected. It does not grant authority. Human-readable records, JSON or existing product manifests may satisfy these responsibilities.

| Identity | Required information | Change boundary |
|---|---|---|
| Product | Stable product ID; installed version | Different product changes ID; upgrade changes version |
| Distribution | Source repository or package origin, selected ref/type, exact commit or artifact digest, available provenance | New distribution |
| Installation | Stable installation ID, adopter repository and canonical installation branch | New independent instance; approved rename need not change ID |
| Target | Authorized adopter repository and operation target/ref | Approved transfer or operation scope change |
| State | Canonical state location or durable reference and observed revision | Each state change |

Record metadata format/schema version where machine-readable. Repository names and branches are mutable locators; use provider-stable repository identifiers where available and reconcile renames/transfers with owner approval. Reject mismatched adopter binding or ambiguous duplicate installation IDs. Installation IDs must be unique in their declared namespace, not necessarily globally.

Resolve installation Git SHA externally and pin reads there. Do not embed a commit's own SHA in its content. Installed distribution revision, installation head and target operation revision are distinct. A branch or tag name alone is not a pin. External state needs its own revision/digest or explicit limitation.

The [illustrative manifest](../examples/installation-manifest.json) uses fictional repository names and a fictional full-length commit. It is not a universal schema, authority grant, tested installation or command. Layer choices are descriptive; schema version identifies the example format only.

For missing identity or provenance, use [discovery classifications](discovery.md), report missing information and block affected writes. Owner authorization and provider enforcement remain separate.

Resolve cross-installation references using [namespaced addressing](../multi-installation/discovery.md); a shared owner, repository or branch name does not establish identity or authority.
