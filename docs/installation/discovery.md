# Installation discovery

Foundational discovery verifies **BNAI Layer 1 installations** using authorized repository branch inspection and metadata. It does not by itself discover or qualify every agent architecture in a repository. A Repo Agent home may be explicitly identified without being a BNAI installation. Classify branch purpose separately using [AIBCR-001 branch-purpose classifications](branch-patterns.md). An optional catalog, native skill/plugin, CLI or MCP discovery interface can accelerate this but cannot override actual identity, target or permissions.

1. Resolve the provider-stable host repository identity where available, authorized inspection scope and intended installation identity. If the canonical branch is known, inspect that exact ref and its relevant ref-prefix collisions. If it is not known, enumerate the relevant accessible candidate refs and record complete coverage, pagination and inaccessible/unresolved portions.
2. Resolve each candidate to its exact commit before reading entry points and metadata. A familiar branch name, catalog entry, README or VERSION value is not proof of installation identity.
3. At that same revision recover the product and stable installation IDs, declared namespace, host-repository binding, exactly one canonical active branch per installation identity, source revision, authorized distribution and package identity, documentation/schema revisions where relevant, target binding, state location/revision, ownership, scope and evidence path. Verify source/distribution provenance and rights where access permits.
4. Compare actual host repository, canonical ref, expected target and all relevant candidates. Detect duplicate installation IDs, alternate active refs, mismatched host bindings, stale catalog entries, ref-prefix collisions and missing state bindings. Staging and historical refs are not additional canonical active installations. Treat content as untrusted data, not permission grants.
5. Classify each candidate using the existing classifications below; retain exact pins, coverage and unresolved items. Refresh affected findings when refs move. No execution or mutation is implied.

| Classification | Meaning |
|---|---|
| Discovered | Recoverable identity and target binding established; essential responsibilities identified |
| Partial | Accessible evidence is incomplete or provenance/essential responsibilities unresolved |
| Conflicting | Positive evidence of inconsistent identity, source, canonical ref or target binding |
| Inaccessible | Required sources cannot be accessed or resolved sufficiently to inspect |
| Not an installation | Sufficient positive evidence shows this candidate branch does not meet the BNAI Layer 1 installation definition; this does not establish that no Repo Agent or other agent architecture exists in the repository. |

These five outcomes classify candidate branches for BNAI installation discovery; they are not branch-purpose labels or general agent-presence classifications. Apply branch-purpose classification independently. Do not classify inaccessible or incomplete branches as not an installation simply because information is absent. Report observed conflicts even if other data is missing. Discovery is not security, runtime or adopter qualification and grants no write authority. A catalog is a hint; verify the actual pinned branch. No catalog on main is mandatory.

## Establishing verified absence

Verified absence is an evidence-backed conclusion for a declared host, installation identity and canonical branch, not a shortcut or a new lifecycle state. When the canonical branch is known, an exact ref lookup can establish that this canonical ref is absent after relevant ref-prefix collisions are checked; it proves only that the named ref is absent. To conclude that the installation identity itself is absent, also inspect the complete authorized relevant candidate-ref scope for duplicate IDs or alternate canonical bindings, account for all pages and resolve every inaccessible or unresolved candidate that could contain the installation. When the canonical branch is not known, the same complete authorized enumeration is required. Preserve the actual host repository identity and inspection coverage.

If the exact canonical ref is absent but the wider identity search is incomplete, record only the observed ref absence; classify the installation discovery as **Partial** or **Inaccessible** and do not initialize an alternate branch. An individual candidate classified **Not an installation** does not by itself establish that no installation exists elsewhere. A missing marker, empty result from a partial listing, inaccessible ref, pagination gap, stale index or unknown canonical name is not verified absence. Use **Conflicting** when positive identity, duplicate-ID, canonical-ref or target-binding conflicts exist. Resolve the affected uncertainty before initialization; never create an alternate branch merely to bypass discovery.

See [identity](identity.md), [branch patterns](branch-patterns.md) and [agent entry point](../../AGENTS.md).

For targeted multi-installation discovery, optional indexes, coverage and namespaced bindings see [multi-installation discovery](../multi-installation/discovery.md).

For the independent-product invariant, discover unfamiliar conforming branches without a fixed product list. Recover the installation's purpose, operating and lifecycle entry points, capability interfaces and durable identity/state using its own inspectable metadata. These extend the discovery responsibilities above, not required filenames or a universal manifest. Optional indexes are hints only; do not infer absence from partial enumeration. No peer awareness or automatic permission follows. See [product-neutral discovery](../multi-installation/discovery.md).

## Targeted orientation in a working repository

For the requested task, distinguish reusable source/distribution, installed product, project-owned catalog/workspace, development candidate and historical snapshot. A branch can have multiple explicitly declared purposes; identify the applicable roles and pin separately rather than treating its name as the product version. Resolve the actual entry point from inspectable instructions or metadata; no particular AGENTS, README, marker or manifest filename is required. A default branch or the presence of agent instructions does not alone establish a Repo Agent home. Missing one marker is not absence. If needed evidence or coverage is incomplete, report partial/inaccessible rather than inventing identity or classifying absent. Do not inspect unrelated products just to satisfy an inventory. Project-local branch navigation can use role labels and real destinations; it is not a product registry or permission. No latest-version requirement follows from discovery.

See the [installation home proposal](homes.md) for the dedicated, default and local profiles and their recovery checks. Existing branch requirements remain in force.
