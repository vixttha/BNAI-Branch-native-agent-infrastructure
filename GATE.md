# Review and acceptance gates

A report requires scope, exact reference/target revisions (or explicit blocker), evidence-linked findings, untested assumptions, optional-layer treatment, permissions and privacy review. Fix failed checks within scope or record limitations. Source inspection is not execution proof.

## Reference development

Apply [Engineering Value law](STANDARD.md); use [gates](docs/development-planning/gates.md) and current owner-approved plan. G1 establishes authority; G2 delivers scoped outputs; G3 requires applicable public GitHub-hosted structural CI at exact candidate and proposed integration; G4 reconciles semantic, scope, safety, regression and applicable external review evidence; G5 records Head engineering acceptance and verified progress. G6 requires separate exact-candidate/base owner approval. G7 verifies actual merge parents/tree/main and actual post-merge checks. G8 verifies snapshot, authorized issue closure and final projection readback. No release without separate approval. No assertion of mechanical merge enforcement or mandatory branch protection.

For work that creates, installs, discovers, classifies or coordinates agents or relevant branches, apply AIBCR-001 within the existing gates, not as a new gate. At G1 bind the applicable agent architecture type and persistent identity, canonical home or BNAI installation, relevant branch purposes, target/revision, state and authority. At G3 verify the exact candidate's identity/discovery and branch-purpose assertions through the existing checker and applicable evidence. At G4 adversarially review default-branch assumptions, branch-name inference, overlapping purposes, Repo Agent versus BNAI installation confusion, copied identities, session changes and authority inheritance. G5 accepts only the applicable evidence-backed requirements; missing or conflicting evidence blocks affected writes and cannot be marked passed. Apply this scope-specific requirement without adding a universal registry, schema, runtime or redundant gate.

Use smallest sufficient checks; retain required CI and gates. Pin scope, candidate/base/preview, actual checkout, commands, run/attempt/job/steps and results. Check authority and revisions before effects; stale/missing required evidence blocks affected acceptance. Optional review pending or absent need not block; disclose coverage and adjudicate actual findings. Required review remains required. Disclose same-agent review; reconcile uncertain effects before retry. Preserve history, licensing and obligations; unrun or discrepant is not pass. Use [qualification journeys](docs/qualification-journeys.md) when applicable. Structural CI is not behavioral, interface or adopter qualification. Advanced qualification needs separate owner authorization.

## Applicable verification routes

Select by approved scope; these links are not mandatory reads for unrelated tasks. Resolve applicable dependencies before acceptance.

| Scope | Guide |
|---|---|
| Capabilities | [Architecture](docs/capabilities/README.md) |
| Lifecycle | [Architecture](docs/installation-lifecycle/README.md) |
| Cooperation | [Architecture](docs/multi-installation/README.md) |
| Adoption | [Workflows](docs/installation-workflows/README.md) |
| Conformance | [Conformance](docs/adopter-conformance/README.md) |
| Portability | [Cross-harness](docs/cross-harness/README.md) |
| Implementation | [Patterns](docs/implementation-patterns/README.md) |

Standalone cooperative maintenance does not require VIB. For separately authorized VIB-managed maintenance require compatible installed-branch assignment and exact handoff evidence; [issue #5](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/5) blocks that adoption, not unrelated authorized work. Follow AGENTS for the applicable owner-approved lane. No false assignment, new runtime or service. [Maintainer history](MAINTAINER-HISTORY.md) retains past checkpoint plans and dispositions as non-operative evidence; active requirements and current owner-approved scope govern.
