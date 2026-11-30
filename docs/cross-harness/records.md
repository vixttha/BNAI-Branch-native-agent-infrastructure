# Flexible logical records

CHP-D18. Existing product records may satisfy these responsibilities, referencing canonical owners without duplication. No mandatory schema, host manifest, database or adapter. Select proportionate representations and distinguish definition, observed state, authority and evidence.

| Record | Responsibility | Example |
| --- | --- | --- |
| Host capability description | Identity, mechanisms, dependencies, restrictions, provenance, limitations | [host description](../examples/host-capability-description.json) |
| Harness session binding | Intended host/session, installation, target/revision, mapping and authority references | [session binding](../examples/harness-session-binding.json) |
| Cross-harness handoff | Continuity, outstanding effects, required recovery, next permitted action | [handoff](../examples/cross-harness-handoff.json) |

Examples share fictional product/installation/target/reference pins, linked host descriptions and session identifiers. They are unexecuted design examples: authorization not granted, execution not_run, observed effects null, actual evidence empty; hypothetical prior effects are not observations. Proposed host facilities and mappings are not actual availability. Actual session identity, permissions, environment and readiness remain unassessed. Never store credentials, private conversation contents, actual adopter records or personal identity in public examples.

A real record must identify responsible canonical sources, exact applicable revisions, scope, actual observations and limitations. Distinguish source from target and state pins; retain historical observations and reconcile current state. A handoff references owner authority, not authentication material or a grant. No automatic transfer or retry; see [continuity](continuity.md), [authority](authority.md) and [verification](verification.md).

The three records illustrate CHP-S05 with a possible receiving host, not actual host support or a completed handoff. If a previous write might have occurred, required readback is a proposed step, not an observed result.
