# Cross-Harness Portability Architecture

The durable installation is independent of the temporary agent harness operating it. This cross-cutting specialization applies the existing [five layers](../architecture.md), [Agent Operating Contract](../agent-contract/README.md), [Capability Architecture](../capabilities/README.md), [Persistent State Architecture](../persistent-state/README.md) and [Reusable Adopter Conformance](../adopter-conformance/README.md) at the host boundary. It is not a sixth layer, middleware, universal adapter, host registry, runtime, certification or mandatory format.

Checkpoint v0.0.0.3.12 implements the eighteen owner-selected Option C decisions under [CHP-PLAN-001 r1, issue #26](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/26), baseline `69ecacad966342ca219d8f5cc98838ec132db23e`. The cooperative lane is not a VIB assignment; preserve separate issue #5. Owner integration authorization is separate. Reference VE-01/02 only: examples describe fictional cases, not executed host compatibility, adopter or behavioral qualification.

## Approved decisions

| ID | Option | Decision |
| --- | --- | --- |
| CHP-D01 | C | Shared semantics, independent host integrations |
| CHP-D02 | C | Explicit identity, mechanisms and revisions |
| CHP-D03 | C | Common responsibilities, host-native entry |
| CHP-D04 | C | Targeted authorized discovery |
| CHP-D05 | C | Canonical instructions, host-specific bindings |
| CHP-D06 | C | Progressive canonical context recovery |
| CHP-D07 | C | Actual session capability discovery |
| CHP-D08 | C | Shared semantics and explicit mappings |
| CHP-D09 | C | Shared responsibilities, optional native packaging |
| CHP-D10 | C | Recover valid authority, verify actual permissions |
| CHP-D11 | C | Applicable authority and provenance |
| CHP-D12 | C | Independent environment assessment |
| CHP-D13 | C | Scoped safe fallback |
| CHP-D14 | C | Durable canonical recovery |
| CHP-D15 | C | Reconcile actual effects before continuing |
| CHP-D16 | C | Scoped compatibility claims |
| CHP-D17 | C | Revalidate affected claims |
| CHP-D18 | C | Flexible records and reusable profiles |

## Twelve logical components

| ID | Component | Responsibility |
| --- | --- | --- |
| CHP-01 | Host identification | Identify applicable facilities and limitations |
| CHP-02 | Entry | Establish authorized activation |
| CHP-03 | Discovery | Locate relevant installations |
| CHP-04 | Binding | Resolve identities, targets and revisions |
| CHP-05 | Instructions | Preserve canonical semantics |
| CHP-06 | Context | Recover sufficient applicable context |
| CHP-07 | Capability mapping | Resolve actual supported operations and interfaces |
| CHP-08 | Authority | Establish current permissions and restrictions |
| CHP-09 | Execution | Assess authorized execution environments |
| CHP-10 | Fallback | Handle unavailable or incompatible mechanisms |
| CHP-11 | Continuity | Recover and reconcile outstanding work |
| CHP-12 | Verification | Establish scoped compatibility and sufficient evidence |

## Seven technical contracts

| ID | Contract | Guide |
| --- | --- | --- |
| CHP-C01 | Host Description Contract | [boundaries](boundaries.md) |
| CHP-C02 | Host Binding Contract | [discovery-binding](discovery-binding.md) |
| CHP-C03 | Instruction Binding Contract | [instructions](instructions.md) |
| CHP-C04 | Capability Mapping Contract | [capability-mapping](capability-mapping.md) |
| CHP-C05 | Session Authority Contract | [authority](authority.md) |
| CHP-C06 | Portability Continuity Contract | [continuity](continuity.md) |
| CHP-C07 | Compatibility Claim Contract | [compatibility](compatibility.md) |

Responsibilities may be satisfied by existing product records or independent host integrations; no mandatory new files, schema, service or selected optional interface.

## Sixteen invariants

| ID | Invariant |
| --- | --- |
| CHP-I01 | Engineering infrastructure remains independent of the harness. |
| CHP-I02 | Host, persistent agent, installation, functional role, session and execution identities remain distinguishable. |
| CHP-I03 | Discovery does not automatically grant activation or authority. |
| CHP-I04 | Applicable canonical operating semantics remain preserved. |
| CHP-I05 | Mandatory context cannot be silently omitted. |
| CHP-I06 | Optional architectural layers remain independently optional. |
| CHP-I07 | Available tools do not establish capability readiness by themselves. |
| CHP-I08 | Alternative interfaces preserve applicable capability semantics. |
| CHP-I09 | Credentials and permissions are not implicitly transferred. |
| CHP-I10 | Host restrictions cannot be bypassed through another interface. |
| CHP-I11 | Execution environments satisfy actual operation requirements. |
| CHP-I12 | Fallback does not expand authority or weaken verification. |
| CHP-I13 | Continuity uses recoverable authoritative information. |
| CHP-I14 | Uncertain effects are reconciled before consequential repetition. |
| CHP-I15 | Compatibility and qualification claims remain evidence-bound. |
| CHP-I16 | Relevant host changes trigger affected-claim revalidation. |

These specialize the existing [laws and principles](../principles.md), without replacing them.

## Operation responsibilities

| Responsibility | Outcome |
| --- | --- |
| Discover | Establish authorized host context and locate the intended installation |
| Bind | Resolve installation, target and applicable revisions |
| Synchronize | Recover trusted instructions, authority references and operational state |
| Assess | Identify actual capabilities, interfaces and environmental prerequisites |
| Authorize | Verify permission and readiness for the specific intended operation |
| Operate | Perform only the permitted capability and effects |
| Verify | Inspect actual results, side effects and applicable evidence |
| Reconcile | Preserve verified state and determine the next permitted action |

Verify applicable authority before each access or effect, including discovery and context loading. The later operation authorization is not retroactive authority. Revisit responsibilities as facts change; no new rigid state machine, approval loop or replacement of the existing eight development gates.

## Reader routes

For an actual assignment, use [practical task readiness](capability-mapping.md#practical-task-readiness), [environment selection and fallback](execution.md#practical-environment-readiness) and [continuation after environment change](continuity.md#practical-continuation-after-environment-change). These are practical applications of the existing responsibilities, not extra gates, mandatory inventories or new compatibility claims.

| Guide | Purpose |
| --- | --- |
| [boundaries](boundaries.md) | Identity and host description |
| [discovery-binding](discovery-binding.md) | Targeted discovery and binding |
| [activation](activation.md) | Host-native entry |
| [instructions](instructions.md) | Canonical instruction binding |
| [context](context.md) | Context sufficiency |
| [capability-mapping](capability-mapping.md) | Facilities, availability and mapping |
| [packaging](packaging.md) | Optional native packaging |
| [authority](authority.md) | Current permissions and conflicts |
| [execution](execution.md) | Environment and fallback |
| [continuity](continuity.md) | Recovery and uncertain effects |
| [compatibility](compatibility.md) | Scoped compatibility |
| [verification](verification.md) | Evidence and revalidation |
| [profiles](profiles.md) | Profiles and fictional scenarios |
| [records](records.md) | Flexible logical records |

Use the smallest applicable composition. No real named harness is qualified by this specification. See [development planning](../development-planning/README.md) for actual reference maintenance and [qualification journeys](../qualification-journeys.md) for separately authorized evidence modes.
