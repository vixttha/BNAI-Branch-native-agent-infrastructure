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

## Practical task readiness

Start with the actual authorized outcome, not an inventory of every advertised tool. Reuse [host description](boundaries.md), [revision binding](discovery-binding.md), [context](context.md) and [session authority](authority.md). Identify the relevant host/session, independent installation, target and execution environment separately. Verify access before reading, recover the applicable reference/contract, source, target and state pins and governing dependencies, and refresh affected observations when they change. Do not infer a local workspace, shell, credentials, native registration or remote compute merely from a host name or prior session.

Use the existing discovery levels and eight availability dimensions to find only the operations needed. The product may declare a capability while its installation or current session lacks a usable implementation, interface, dependency or permission. Treat unknown as unknown, not false or ready. Map the intended capability and actual interface to the required inputs, output/error meaning, effects, identity and revision, prerequisite facilities, restrictions, evidence and recovery. Compare a sufficient subset only against the actual required outcome; it is not proof of full interface equivalence. Select the smallest adequate combination without requiring optional skills, CLI or MCP, or awareness of sibling products.

| Task need (illustrative) | Sufficient mapping to assess |
|---|---|
| Explain a reference or inspect pinned source | Relevant authorized read access and sufficient governing context; no mechanical execution claim |
| Review or update a repository record | Actual read or write operation as needed, exact target, current authority, effect safeguards and actual readback for changes |
| Execute a mechanical check | Actual executable implementation, supported environment/dependencies, correct input revision, permitted compute and observable result |
| Use a specialist tool or external service | Actual capability contract and supported interface, required authentication without credential exposure, scoped effects and result verification |
| Combine independent product operations | Agent-selected neutral inputs/outputs and current compatible contracts; no built-in peer dependency or implicit permission |

Readiness is established per intended operation, revision, environment and current authority. It is not proof the operation ran. If a required mapping cannot be established, identify its affected scope and the missing evidence or prerequisite; continue only separately authorized sufficient work. Use [practical environment selection](execution.md#practical-environment-readiness) for execution and fallback. No mandatory inventory, scoring, tool installation, extra activation gate or new host record follows. These examples are explanatory VE-01/02 only.
