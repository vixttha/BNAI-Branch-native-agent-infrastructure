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

Inspect refs, collisions and ownership; verify scope, license, source and target pins before writing; preserve unrelated information. Follow [adoption sequence](../installation/distribution.md). Read back actual branch, identity, state and source. Repeat initialization by discovering/reconciling existing instance (no-op, repair, upgrade or separately authorized new instance), not blind recreation.

Activation requires current identity, source/state/target revisions, valid scope, actual permissions, configuration, dependencies and intended operation prerequisites. Use [authority](../agent-contract/authority.md) and [readiness](../capabilities/discovery.md). Restrict affected operations if blocked; ordinary activation does not authorize every capability or activate an agent session. Initialized does not imply qualification.

Apply [Installation Workflows & Portable Manifests](../installation-workflows/README.md) for interface-specific procedures; existing lifecycle semantics remain unchanged.
