# Capability Architecture

A capability is an identifiable engineering function with a declared behavioral contract. It is part of the capabilities responsibility (IR-03) of [Layer 1](../installation/README.md), not another layer, runtime or registry. The product supplies capabilities; an implementation performs one; an interface provides access; a workflow selects and combines operations; an execution environment provides resources. An agent identity defines responsibilities, not available tools. One capability can have several implementations or interfaces only within declared and verified semantic boundaries. See [methodology](../methodology.md), [composition](../composition.md) and [issue #16](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/16).

## Approved decisions

| ID | Decision |
|---|---|
| CAP-D01 | Standard definition responsibilities, flexible formats. |
| CAP-D02 | Ten reusable logical categories. |
| CAP-D03 | Reasoning, mechanical, hybrid and external execution. |
| CAP-D04 | Shared semantics, independently optional interfaces. |
| CAP-D05 | Product, installation and session discovery. |
| CAP-D06 | Explicit effects and existing authority architecture. |
| CAP-D07 | Standard input/output responsibilities, product-specific contracts. |
| CAP-D08 | Reusable composition patterns, product-defined workflows. |
| CAP-D09 | Existing persistent-state operation and recovery semantics. |
| CAP-D10 | Product-bound or independent capability versioning. |
| CAP-D11 | Evidence categories and scope-appropriate checks. |
| CAP-D12 | Three profiles and shared human/LLM representations. |

```mermaid
flowchart TD
  A[Owner intent and agent reasoning] --> B[Applicable operating instructions]
  B --> C[Capability definition]
  C --> D[Selected authorized interface and implementation]
  D --> E[Suitable execution environment]
  E --> F[Actual effects, verification, state and evidence]
```

## Ten logical categories

| ID | Category | Engineering purpose |
|---|---|---|
| CAP-01 | Discovery | Locate installations, operations and resources |
| CAP-02 | Inspection | Examine records, artifacts and structures |
| CAP-03 | Analysis | Interpret information and findings |
| CAP-04 | Planning | Prepare proposals and decisions |
| CAP-05 | Generation | Create artifacts and records |
| CAP-06 | Transformation | Convert, modify or optimize information |
| CAP-07 | Validation | Check correctness, compatibility and requirements |
| CAP-08 | Management | Maintain domain and operational records |
| CAP-09 | Synchronization | Reconcile state and representations |
| CAP-10 | Recovery | Recover interrupted operations and state |

Logical classifications can overlap; no mandatory module for each. A product selects only useful capabilities. Mesh inspection may be inspection and validation; feature creation may be generation and management. These are illustrative examples, not an inventory of actual implementations.

## Fifteen invariants

These refine existing laws, isolation/safety, installation, AOC and persistent-state invariants without replacing them.

| ID | Invariant |
|---|---|
| CAP-I01 | Every capability has an identifiable purpose and identity. |
| CAP-I02 | Applicable definitions and versions are discoverable. |
| CAP-I03 | Inputs and preconditions are explicit. |
| CAP-I04 | Potential effects are identifiable before execution. |
| CAP-I05 | Discovery does not grant authority. |
| CAP-I06 | Actual dependencies and environments determine availability. |
| CAP-I07 | Operations remain bound to the authorized installation and target. |
| CAP-I08 | Results distinguish intended effects from actual effects. |
| CAP-I09 | Completion claims require applicable evidence. |
| CAP-I10 | Failure and repetition semantics are defined. |
| CAP-I11 | Equivalent interfaces preserve declared behavioral semantics. |
| CAP-I12 | Composition does not bypass individual restrictions. |
| CAP-I13 | Compatibility changes and retirement are identifiable. |
| CAP-I14 | Human and machine-readable representations preserve canonical information. |
| CAP-I15 | No mandatory model, interface, runtime or external service. |

## Reader routes

| Need | Guide |
|---|---|
| Define and identify capabilities | [Definition](definition.md) |
| Select implementation and environment | [Execution models](execution-models.md) |
| Expose operations | [Interfaces](interfaces.md) |
| Discover available operations | [Discovery](discovery.md) |
| Bind effects and authority | [Effects](effects.md) |
| Define inputs and outputs | [Contracts](contracts.md) |
| Execute and conclude | [Lifecycle](lifecycle.md) |
| Combine operations and dependencies | [Composition](composition.md) |
| Handle failures and recovery | [Failures](failures.md) |
| Evolve compatible behavior | [Versioning](versioning.md) |
| Establish claims | [Verification](verification.md) |
| Navigate capabilities | [Navigation](navigation.md) |
| Choose complexity and examples | [Profiles](profiles.md) |

Use only selected layers and actual authorized tools. This is architectural development, not actual adopter execution, host qualification, central registration, automatic migration or cross-installation dependency resolution.
