# Initialization and activation

Establish the eight existing [installation responsibilities](../installation/README.md).

| Responsibility | Initialization consideration |
|---|---|
| IR-01 | Recoverable entry point |
| IR-02 | Independent installation identity, exact distribution and target |
| IR-03 | Discoverable applicable capabilities |
| IR-04 | Adopter configuration and overrides |
| IR-05 | Independent initial state or durable bindings, never foreign ledgers |
| IR-06 | Applicable verification path |
| IR-07 | Evidence location, no invented receipts |
| IR-08 | Maintenance, evolution and recovery guidance |

Inspect refs, collisions and ownership; verify scope, license, source and target pins before writing; preserve unrelated information. Follow the [adoption sequence](../installation/distribution.md) and [installation discovery](../installation/discovery.md).

| Observed discovery result | Initialization disposition |
|---|---|
| Matching canonical installation with verified identity and host binding | Do not initialize or recreate. Bind to the observed installation head and state; determine whether the requested operation is a no-op, inspection, repair, upgrade or separately authorized lifecycle activity. |
| Verified absence of the declared canonical installation and identity | A new installation may be initialized only when the exact canonical ref is absent, relevant ref-prefix collisions are cleared, and complete authorized inspection has ruled out an existing or alternate binding for that installation ID; then require explicit authority, approved ID/namespace, exact host/ref, approved baseline, exact source/distribution/package pins, applicable rights and compatibility. |
| Partial or inaccessible discovery | Do not initialize or create an alternate branch. Resolve missing coverage, inaccessible refs, pagination or provenance first; retain read-only/limited disposition as applicable. |
| Conflicting identity, duplicate installation ID, mismatched host binding or canonical-ref collision | Stop affected initialization and preserve existing refs/state. Reconcile the actual owner-approved canonical binding; do not overwrite, rename, replace or silently select a second active branch. |
| Branch exists but metadata or required bindings are incomplete/ambiguous | Treat as partial or conflicting, not absent. Inspect and reconcile the existing branch under its actual authority; never blind-recreate it. |
| Candidate branch is positively not a BNAI Layer 1 installation | This classification applies only to that candidate. It does not prove that no Repo Agent or other agent architecture exists, nor that a BNAI installation is absent from other relevant refs. Complete the declared discovery scope before creating anything. |

For an authorized new installation, use a non-force creation/publication mechanism with an expected-absence check, complete identity-discovery evidence and the exact approved baseline; branch-name collision, prefix collision or changed host revision invalidates the preview and requires rediscovery. Do not merge an installation branch wholesale into host main. After initialization, read back the actual host repository, canonical branch and commit, stable installation ID, source/distribution/package bindings, state reference and preserved unrelated refs. A created branch or matching metadata does not itself grant activation or future write authority.

Repeat initialization by discovering/reconciling the existing instance (no-op, repair, upgrade or separately authorized new instance), not blind recreation.

Activation requires current identity, source/state/target revisions, valid scope, actual permissions, configuration, dependencies and intended operation prerequisites. Use [authority](../agent-contract/authority.md) and [readiness](../capabilities/discovery.md). Restrict affected operations if blocked; ordinary activation does not authorize every capability or activate an agent session. Initialized does not imply qualification.

Apply [Installation Workflows & Portable Manifests](../installation-workflows/README.md) for interface-specific procedures; existing lifecycle semantics remain unchanged.
