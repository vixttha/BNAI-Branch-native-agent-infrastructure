# Installation identity

For continuity, relocation and replacement, see [Installation Lifecycle Architecture](../installation-lifecycle/continuity.md).

Identity answers what is installed, where it belongs and which exact state is being inspected. It does not grant authority. Human-readable records, JSON or existing product manifests may satisfy these responsibilities.

| Identity | Required information | Change boundary |
|---|---|---|
| Product | Stable product ID and declared product version | Product identity changes only for a distinct product; version changes on product evolution |
| Agent | Where a persistent agent exists: stable agent ID, declared architecture type and namespace, and canonical home/installation binding | New independent agent identity; approved relocation preserves identity only after verified continuity |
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


## AIBCR-001 — Agent architecture identity

This cross-cutting identity contract distinguishes persistent agent architecture from product, installation and temporary execution. It does not make every product or installation an agent, and it does not grant authority. Flexible existing records may satisfy the responsibilities; no universal schema or mandatory filename is introduced.

Where a persistent agent exists, establish its stable agent identity and declared architecture type separately from:

- **Product identity:** the reusable product or system that supplies capabilities.
- **Installation identity:** the specific adopter-bound instance and its canonical installation branch, where applicable.
- **Functional role:** the engineering responsibility being performed; a role label does not prove a distinct persistent agent.
- **Model:** the intelligence performing work; model identity is not agent identity.
- **Host and session:** the harness/environment and temporary execution context; neither is the persistent agent.
- **Operation target:** the repository, ref and exact baseline the agent is authorized to operate on.

| Agent architecture / execution classification | Required interpretation | Boundary |
|---|---|---|
| Repo Agent | Persistent repository-native agent with a stable identity and explicitly declared repository-level canonical home. | A default branch is its home only when explicitly declared and verified. This is not a BNAI Layer 1 installation merely because the agent lives in a repository. |
| BNAI Branch Agent | Agent backed by a verified BNAI Layer 1 installation with its own dedicated canonical installation branch. | Exactly one canonical active branch per BNAI installation identity; its project target is a separate binding. |
| External/session agent | Existing agent operating through a host/session without a verified persistent Repo Agent or BNAI Branch Agent identity in the target environment. | A session may execute on behalf of a separately verified persistent agent; the session itself is not that identity. |
| Non-agent automation | Script, workflow, bot or other mechanical automation. | Tool availability, a bot account or workflow file does not establish a persistent agent identity. |
| Unknown/unverified | Evidence is missing, inaccessible, stale or conflicting. | Do not infer a more specific architecture or installation identity. |

BNAI remains Branch-Native Agent Infrastructure and a reference architecture, not a Repo Agent or an adopter package. Recognizing Repo Agents as a separate architecture does not redefine BNAI, qualify a Repo Agent under BNAI, or create a BNAI Repo Agent product. A combined environment may contain a Repo Agent and independently installed BNAI Branch Agents, but their identities, canonical state, ownership and authority remain separate and their relationships must be explicit.

A repository's default-branch setting, name, branch name, README, agent instructions, manifest or available tools alone proves neither a Repo Agent identity nor a BNAI installation. Resolve the declared identity and exact revision at its canonical location. Identity and discovery do not establish capability readiness, permission, activation or qualification.

For branch-purpose labels, which are separate from BNAI installation-discovery outcomes, see [permanent branch patterns](branch-patterns.md). For the meaning of the BNAI discovery classifications, see [installation discovery](discovery.md).

See the [installation home proposal](homes.md) for the dedicated, default and local profiles and their recovery checks. Existing branch requirements remain in force.
