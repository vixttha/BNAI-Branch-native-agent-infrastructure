# Reusable Implementation Patterns

Apply the [existing architecture](../architecture.md) to actual engineering problems. This specialization is not a new layer, runtime, framework, mandatory template or registry. Owner-approved [RIP-PLAN-001 r1, issue #28](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/28), baseline `4ac2f3112ab7af8b43184c1d03cfcfdf0bafa538`; cooperative lane, not a VIB assignment. VE-01/02 reference only; fictional designs are not executed or qualified. Separate issue #5 remains independent.

## Approved decisions

| ID | Option | Decision |
| --- | --- | --- |
| RIP-D01 | C | Shared patterns, independent implementations |
| RIP-D02 | C | Problem-oriented classification |
| RIP-D03 | C | Standard responsibilities, flexible formats |
| RIP-D04 | C | Explicit applicability guidance |
| RIP-D05 | C | Compatible composable patterns |
| RIP-D06 | C | Responsibility-based layouts |
| RIP-D07 | C | Product-specific role patterns |
| RIP-D08 | C | Existing storage patterns |
| RIP-D09 | C | Reuse W1–W5 and CP-01–05 |
| RIP-D10 | C | Operation-specific execution |
| RIP-D11 | C | Independent optional interfaces |
| RIP-D12 | C | Bounded illustrative blueprints |
| RIP-D13 | C | Selective provenance-aware reuse |
| RIP-D14 | C | Scoped checks and negative cases |
| RIP-D15 | C | Traceable independent evolution |
| RIP-D16 | C | Human-readable, optional structured records |

## Seven logical contracts

| ID | Responsibility |
| --- | --- |
| RIP-C01 | Pattern Definition — [contract](pattern-contract.md) |
| RIP-C02 | Pattern Selection — [selection](selection.md) |
| RIP-C03 | Pattern Composition — [composition](composition.md) |
| RIP-C04 | Implementation Binding — [foundation](foundation.md), [persistence](persistent-engineering.md), [operations](operations.md), [integration](integration-evolution.md) |
| RIP-C05 | Product Blueprint — [blueprints](blueprints.md) |
| RIP-C06 | Reuse and Verification — [adaptation](adaptation.md), [verification](verification.md) |
| RIP-C07 | Pattern Evolution and Catalog — [lifecycle](lifecycle.md), this catalog |

## Pattern catalog

| ID | Problem-oriented family | Pattern | Guide |
| --- | --- | --- | --- |
| RIP-01 | Foundation | Dedicated product foundation | [Guide](foundation.md#rip-01--dedicated-product-foundation) |
| RIP-02 | Foundation | Minimal independent installation | [Guide](foundation.md#rip-02--minimal-independent-installation) |
| RIP-03 | Foundation | Modular specialist operating contract | [Guide](foundation.md#rip-03--modular-specialist-operating-contract) |
| RIP-04 | Persistent engineering | Persistent record and catalog | [Guide](persistent-engineering.md#rip-04--persistent-record-and-catalog) |
| RIP-05 | Persistent engineering | Governed development checkpoint | [Guide](persistent-engineering.md#rip-05--governed-development-checkpoint) |
| RIP-06 | Persistent engineering | Evidence and recoverable progress | [Guide](persistent-engineering.md#rip-06--evidence-and-recoverable-progress) |
| RIP-07 | Operations | Read-only specialist assessment | [Guide](operations.md#rip-07--read-only-specialist-assessment) |
| RIP-08 | Operations | Bounded maintenance operation | [Guide](operations.md#rip-08--bounded-maintenance-operation) |
| RIP-09 | Operations | Mechanical capability with optional interfaces | [Guide](operations.md#rip-09--mechanical-capability-with-optional-interfaces) |
| RIP-10 | Integration and evolution | Independent product cooperation | [Guide](integration-evolution.md#rip-10--independent-product-cooperation) |
| RIP-11 | Integration and evolution | Portable agent continuity | [Guide](integration-evolution.md#rip-11--portable-agent-continuity) |
| RIP-12 | Integration and evolution | Safe maintenance and lifecycle evolution | [Guide](integration-evolution.md#rip-12--safe-maintenance-and-lifecycle-evolution) |

## Preservation invariants

| ID | Invariant |
| --- | --- |
| RIP-I01 | Architecture remains authoritative |
| RIP-I02 | Independent implementations |
| RIP-I03 | Layer 1 required, Layers 2–5 independently optional |
| RIP-I04 | Flexible responsibility-based layouts |
| RIP-I05 | Distinct product and adopter identities |
| RIP-I06 | Unambiguous canonical state ownership |
| RIP-I07 | Composition never expands authority |
| RIP-I08 | Interfaces preserve applicable semantics |
| RIP-I09 | Provenance, licensing and historical evidence preserved |
| RIP-I10 | Illustrations do not constitute qualification |
| RIP-I11 | No automatic adopter migration |
| RIP-I12 | Simpler equivalent implementations valid |

These specialize [existing principles](../principles.md), not new laws. Human-readable catalog is sufficient; optional structured representations reference stable IDs and exact source revisions, not a competing authority or required registry.

## Reader routes

To construct a product, begin with [practical product construction](selection.md#practical-product-construction), then use the applicable blueprint annotations, [functional verification](verification.md#functional-construction-evidence) and selective adaptation. Enter at the actual product condition; no required blueprint, generated package or new procedure follows.

For a new reusable product, start with the engineering problem and the [practical adoption foundation](../methodology.md#practical-adoption-foundation). Choose [selection](selection.md) and the applicable existing patterns: a small standalone product may start with the [minimal walkthrough](../minimal-product-walkthrough.md); a recurring governance, knowledge, verification or other specialist need may benefit from the six [blueprints](blueprints.md). Choose Layer 1 with only justified optional layers; map all applicable responsibilities, actual requirements, authority, ownership and evidence to the product-specific implementation. Adapt rather than copy blindly; no blueprint is an operational distribution, tested implementation or permission grant. For adopting an existing product, use its trusted distribution and [installation workflows](../installation-workflows/README.md), not a rebuild.

- [pattern-contract](pattern-contract.md)
- [selection](selection.md)
- [foundation](foundation.md)
- [persistent-engineering](persistent-engineering.md)
- [operations](operations.md)
- [integration-evolution](integration-evolution.md)
- [composition](composition.md)
- [blueprints](blueprints.md)
- [adaptation](adaptation.md)
- [anti-patterns](anti-patterns.md)
- [verification](verification.md)
- [lifecycle](lifecycle.md)

Begin with selection, combine only applicable patterns, and consult canonical specifications. No additional obligation arises merely from selecting a pattern. Actual assessment uses [adopter conformance](../adopter-conformance/README.md).
