# Integration and evolution patterns

RIP-C04. Apply [pattern contract](pattern-contract.md) and [selection](selection.md). Illustrative design only, no executed operation, permission or actual qualification.

## RIP-10 — Independent product cooperation

| Responsibility | Design guidance |
| --- | --- |
| RIP-PC01 | RIP-10 at applicable pinned reference revision; Independent product cooperation. |
| RIP-PC02 | Separate products need limited exchange. |
| RIP-PC03 | Agent-selected task relationship and explicit scoped prerequisites; no intrinsic peer-specific awareness. |
| RIP-PC04 | Unrelated products need no relation/coordinator. |
| RIP-PC05 | [Multi-installation](../multi-installation/README.md), [relationships](../multi-installation/relationships.md), [authority](../multi-installation/authority.md). |
| RIP-PC06 | Agent-local bound identities, required/optional task relation, compatibility, actual permissions/authority. |
| RIP-PC07 | Reference canonical information by owner; typed request and inputs/outputs, failure boundaries, coordinate only as needed; shared targets need actual safeguards. |
| RIP-PC08 | Each installation owns its records; provider facts remain external. |
| RIP-PC09 | Request/relationship grants nothing; requester, provider and target authority independently checked. |
| RIP-PC10 | Optional extension to RIP-05/06/09, RIP-11 recovery; no umbrella runtime. |
| RIP-PC11 | Check identity, compatibility, ownership, refusal/contention; actual cooperation needs actual evidence. |
| RIP-PC12 | Optional unavailable may omit if requirements hold; mandatory blocks; reconcile effects. |
| RIP-PC13 | Agent-mediated product-neutral interfaces or references; no built-in peer adapter or mandatory coordinator. |
| RIP-PC14 | Independent evolution, affected relationship revalidation, no transitive qualification. |

RIP-10 follows the [independent-product dependency disposition](../multi-installation/dependencies.md). The existing agent selects only relevant capabilities, transfers approved inputs via their declared interfaces, and preserves separate state. A product remains independently usable when any sibling is absent; an agent-local relationship is not a product integration. Optional coordination describes a task responsibility, not a required service.

## RIP-11 — Portable agent continuity

| Responsibility | Design guidance |
| --- | --- |
| RIP-PC01 | RIP-11 at applicable pinned reference revision; Portable agent continuity. |
| RIP-PC02 | Session/harness change must not lose authoritative engineering context. |
| RIP-PC03 | Fresh session or interruption needs recovery. |
| RIP-PC04 | Missing continuation authority or mandatory context; chat summary insufficient. |
| RIP-PC05 | [AOC continuity](../agent-contract/continuity.md), [state recovery](../persistent-state/recovery.md), [cross-harness](../cross-harness/continuity.md). |
| RIP-PC06 | Trusted entry, installation/target/contract/state pins, access, current authority and outstanding operations. |
| RIP-PC07 | Recover assignment, decisions, workflow position, dependencies and evidence. Reconcile actual effects, verify receiving host facilities and permissions before permitted continuation. |
| RIP-PC08 | Canonical installation and provider records, not competing chat/handoff authority. |
| RIP-PC09 | No credential transfer, scope expansion or concurrent Worker; actual single-writer safeguards. |
| RIP-PC10 | RIP-06 and applicable operation; optional layers and native packaging independent. |
| RIP-PC11 | Check context sufficiency, pins, authority, uncertainty refusal and affected revalidation. |
| RIP-PC12 | Missing state/unknown effects blocks affected action; inspect before retry. |
| RIP-PC13 | Durable references or existing records; no mandatory format/host. |
| RIP-PC14 | Retain historical receipts and refresh affected claims. |

## RIP-12 — Safe maintenance and lifecycle evolution

| Responsibility | Design guidance |
| --- | --- |
| RIP-PC01 | RIP-12 at applicable pinned reference revision; Safe maintenance and lifecycle evolution. |
| RIP-PC02 | Installed product changes/retires while retaining records. |
| RIP-PC03 | Actual lifecycle operation distinct from domain maintenance. |
| RIP-PC04 | No approval or new reference version alone does not authorize migration. |
| RIP-PC05 | [Lifecycle](../installation-lifecycle/README.md), [upgrades](../installation-lifecycle/upgrades.md), [retirement](../installation-lifecycle/retirement.md). |
| RIP-PC06 | Current identity, source/target/state pins, applicable authority, compatibility and recovery safeguards. |
| RIP-PC07 | Select initialization, maintenance, upgrade, migration, suspension, recovery or retirement as applicable. Preview, preserve adopter/joint data, verify effects and affected compatibility. Retirement freezes operations and retains history; deletion separate. |
| RIP-PC08 | Installation identity/history retained, source/adopter ownership distinct. |
| RIP-PC09 | No automatic activation, migration, destructive cleanup or deletion. |
| RIP-PC10 | RIP-01/06/08/11; RIP-10 if relationships affected. |
| RIP-PC11 | Check mapping, preservation, actual revision and affected revalidation; distinguish retirement/deletion. |
| RIP-PC12 | Conflict/uncertainty: stop and reconcile; restore only authorized and safe. |
| RIP-PC13 | Existing lifecycle profiles, product-specific names/provider mechanisms. |
| RIP-PC14 | Record exact prior/current pins; no automatic migration from pattern changes. |
