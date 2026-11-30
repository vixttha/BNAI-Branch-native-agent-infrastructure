# Actual facilities and capability mapping

CHP-D07, D08, D09, D12, D13; CHP-C04 Capability Mapping Contract. Reuse [three discovery levels](../capabilities/discovery.md): product, installation and session. A host's documented tool is not proof that it is exposed or authorized in a session. Inspect actual supported interfaces, relevant version/configuration and restrictions, without invoking unapproved operations just to discover access.

| Dimension | Meaning |
| --- | --- |
| Declared | Defined by the product |
| Present | Installed or bound |
| Enabled | Configuration permits potential use |
| Available | Required facilities and dependencies accessible |
| Authorized | Specific invocation within verified authority |
| Ready | All applicable prerequisites established |
| Deprecated | Replacement or removal intended |
| Retired | Ordinary support ended |

These independent dimensions retain the canonical meanings; unknown differs from false. Readiness is scoped and current, not execution evidence. Deprecated may be supported under documented restrictions; retired not ordinarily eligible.

## Mapping responsibilities

| Concern | Required binding |
| --- | --- |
| Operation | Capability identity/version, host mechanism/interface and implementation revision |
| Inputs | Shared meaning, validation, target, workspace and relevant pins |
| Dependencies | Actual environment, supported facilities, prerequisites and limits |
| Authority and effects | Current access, owner scope, permitted effects, revision guards |
| Outputs | Shared meaning, actual result, errors and side effects |
| Recovery | Timeout/cancellation, uncertainty, readback and safe repetition |
| Verification | Applicable assertions, evidence and known subset/limitations |

A connector, CLI, MCP tool or authorized API may map to the same operation only when applicable [interface equivalence](../capabilities/interfaces.md) is established; syntax may differ. Distinguish partial/subset mappings and unverified alternatives. A read resource is not a write tool. No mandatory CLI behind MCP or skill; choose smallest composition. A denial is not a missing feature to route around. See [execution](execution.md) and [authority](authority.md).
