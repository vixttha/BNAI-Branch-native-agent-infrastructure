# Multi-Installation Architecture

Independent installations may coexist and cooperate without sharing canonical branches, identity, state or authority. This is a Layer 1 reference architecture with cross-cutting interfaces, not a sixth layer or an execution engine. Owner-approved [issue #20](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/20), cooperative lane, not a VIB assignment.

## Approved decisions
| ID | Statement |
|---|---|
| MI-D01 | Independent dedicated branches with explicit relationships |
| MI-D02 | Targeted discovery with optional indexes |
| MI-D03 | Namespaced identities with verified bindings |
| MI-D04 | Explicit typed relationships with flexible representations |
| MI-D05 | Scoped required and optional dependencies |
| MI-D06 | Explicit relationship and interface compatibility |
| MI-D07 | Independent operation-specific authority and bounded delegation |
| MI-D08 | Canonical responsibility ownership and explicit references |
| MI-D09 | Interface-neutral cooperation contracts |
| MI-D10 | Explicit coordination with optional coordinators |
| MI-D11 | Scoped ownership, actual concurrency safeguards and reconciliation |
| MI-D12 | Resolve applicable scope, authority and canonical constraints |
| MI-D13 | Track individual effects and reconcile incomplete operations |
| MI-D14 | Revalidate affected relationships and dependencies |
| MI-D15 | Three flexible profiles and scope-appropriate existing evidence |

## Fifteen invariants
| ID | Statement |
|---|---|
| MI-I01 | Independent installation identities and canonical branches remain recoverable. |
| MI-I02 | Cooperation does not require a centralized or umbrella runtime. |
| MI-I03 | Discovery verifies actual installation bindings and applicable revisions. |
| MI-I04 | Applicable relationships and dependencies are explicit. |
| MI-I05 | Required and optional dependencies remain distinguishable. |
| MI-I06 | Compatibility is evidence-based, not inferred solely from version numbers. |
| MI-I07 | Authority is never silently inherited, broadened or escalated. |
| MI-I08 | Canonical information authority is identifiable per responsibility. |
| MI-I09 | Privacy, provenance and ownership boundaries are preserved. |
| MI-I10 | Shared resources use actual applicable concurrency safeguards. |
| MI-I11 | Conflicting applicable instructions are resolved before affected operations. |
| MI-I12 | Partial and uncertain outcomes remain distinguishable from success. |
| MI-I13 | Recovery preserves independently completed valid work. |
| MI-I14 | Lifecycle changes trigger appropriate relationship revalidation. |
| MI-I15 | Evidence, authority and qualification do not transfer automatically between installations. |

## Reader routes
- [Topology](topology.md)
- [Discovery](discovery.md)
- [Relationships](relationships.md)
- [Dependencies](dependencies.md)
- [Compatibility](compatibility.md)
- [Authority](authority.md)
- [Information](information.md)
- [Contracts](contracts.md)
- [Coordination](coordination.md)
- [Concurrency](concurrency.md)
- [Conflicts](conflicts.md)
- [Recovery](recovery.md)
- [Lifecycle](lifecycle.md)
- [Verification](verification.md)
- [Profiles](profiles.md)

Reuse [installation](../installation/README.md), [authority](../agent-contract/README.md), [state](../persistent-state/README.md), [capabilities](../capabilities/README.md) and [lifecycle](../installation-lifecycle/README.md). Definition and structural verification only; no actual cross-product, adopter, interface or behavioral qualification. Issues #5, #10 and #11 remain separate.

## Independent Product Architecture

Owner-approved [IPA-PLAN-001 r1, issue #30](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/30#issuecomment-7532344181). Specialization of the existing architecture, not a new subsystem. Baseline `6a8be841910a2b957907dd969f6ff5c6420dafd1`. Existing MI-D01–15 and MI-I01–15 remain historically traceable; [dependency disposition](dependencies.md) explicitly narrows their application to BNAI-derived products. The general relationship model remains descriptive for external systems; it cannot override the stronger product invariant.

| Decision | Option | Approved refinement |
|---|---|---|
| IPA-D01 | C | No mandatory or optional intrinsic peer awareness |
| IPA-D02 | C | General relationships retained; distinguish intrinsic and task prerequisites |
| IPA-D03 | C | Generic repository-native discovery |
| IPA-D04 | C | Common discovery responsibilities, flexible representations |
| IPA-D05 | C | Task-directed agent-mediated composition |
| IPA-D06 | C | Agent-mediated information exchange |
| IPA-D07 | C | Relevant capabilities only |
| IPA-D08 | C | Durable identity independent of agent session or provider |
| IPA-D09 | C | Ownership-aware upstream comparison |
| IPA-D10 | C | Independent evolution and capability-level compatibility |
| IPA-D11 | C | Scoped failure and independent authority |
| IPA-D12 | C | Reference VE-01/02 distinct from practical qualification |

Product boundary: declared purpose, implementation, instructions, capabilities and lifecycle. Installation boundary: its own canonical branch, identity, source provenance, configuration, records, authority and recovery. Agent boundary: discover and interpret, select relevant capabilities, verify actual compatibility/authority, mediate inputs/outputs, reconcile effects. The role is the existing authorized operating agent, not a central service or another agent.

Every product must install, operate, verify, repair, upgrade and be removed in isolation without a sibling. Supported installation-order permutations and subsets must not require product changes merely to coexist. Adding an unfamiliar conforming installation must not require a peer-specific patch; removal leaves unrelated standalone work usable. Independent releases are not required to synchronize. Respect resource collisions, supported environments, actual permissions, and capability compatibility; no unlimited interoperability claim. No intrinsic peer-specific required or optional dependencies, including in operative instructions and lifecycle. Project-local agent plans may record dynamically resolved relationships without altering the intrinsic product contract.

Reuse [discovery](discovery.md), [capability composition](../capabilities/composition.md), [continuity](../cross-harness/continuity.md), [upgrades](../installation-lifecycle/upgrades.md) and [scenarios](../adopter-conformance/scenarios.md). All practical witnesses remain unexecuted; no adopter change or automatic migration is authorized.
