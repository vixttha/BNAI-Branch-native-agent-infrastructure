# Capability versioning and compatibility

For installation-level compatibility and evolution, see [Installation Lifecycle Architecture](../installation-lifecycle/compatibility.md).

Identify applicable product version, capability version, interface version, implementation revision and input/output schema version. These are distinct responsibilities, not necessarily distinct version numbers. Product-bound versioning suits capabilities evolving together; independent versions suit operations evolving at different rates. No required SemVer or separate release for every capability. Preserve stable logical identity across compatible changes and identify replacements.

| Change | Compatibility consideration |
|---|---|
| Documentation clarification | Confirm behavior unchanged |
| Optional input addition | Check older consumer assumptions and default behavior |
| New output field | Check consumer parsing rules |
| Required input change | Potentially breaking |
| Output meaning change | Reassess dependent operations |
| Expanded effects | Reassess authority and compatibility |
| Dependency change | Reassess environment availability |
| Replacement | Identify successor and migration direction |
| Retirement | Identify unsupported consumers and recovery implications |

Compatibility is a scoped claim, not inferred from numbering. Document changed behavior, affected interfaces/consumers, actual supported revisions, fallback limitations and applicable evidence. Never silently broaden effect scope on upgrade. Preserve adopter-owned records under [installation ownership](../installation/ownership.md).

| Condition | Meaning |
|---|---|
| Proposed | Architectural idea |
| Implemented | Applicable implementation exists |
| Supported | Ordinary use declared within defined boundaries |
| Deprecated | Planned replacement or removal |
| Retired | Ordinary support ended |

Support, implementation and verification are independent facts. A retired capability may remain discoverable for history and authorized recovery; not ordinary execution. Retain relevant definitions, evidence, replacement or no-successor notice; no implicit deletion, migration or access grant. Automated upgrades remain future scope. See [discovery](discovery.md) and [verification](verification.md).
