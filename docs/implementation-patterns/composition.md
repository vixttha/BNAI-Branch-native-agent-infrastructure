# Pattern composition

RIP-C03. Use [layer composition](../composition.md), [capability composition](../capabilities/composition.md) and [multi-installation](../multi-installation/README.md). Patterns combine responsibilities, not mandatory dependencies. RIP-02 is a minimal realization of RIP-01; do not create two canonical branches. RIP-03 optional. Resolve all IR-01–08 even when a pattern is omitted.

| Condition | Disposition |
| --- | --- |
| Compatible patterns | Map selected responsibilities and applicable layers |
| Overlap | One canonical owner per responsibility, reference rather than duplicate |
| Conflicting assumptions | Resolve before affected design |
| Missing mandatory dependency | Block affected scope |
| Unnecessary optional layer | Omit |
| Alternative representation | Preserve semantics and actual authority |
| Unknown compatibility | Record uncertainty; no equivalence claim |
| Relevant revision changes | Revalidate affected claims |

Required dependencies must identify purpose, source/target, condition, revision and evidence; optional dependency may be omitted only when requirements remain satisfied. Reject required cycles or unresolved references. Composition does not transfer authorization. Use CP-01 sequential, CP-02 conditional, CP-03 independent batch within actual safeguards, CP-04 validation-gated and CP-05 recovery-aware as appropriate; W1–W5 remain product-selected. RIP-04 + RIP-05 must not duplicate development status: catalog owns records, plan owns definitions, Git/provider own actual effects, progress derived. RIP-07 read-only cannot authorize RIP-08 mutation. RIP-09 interfaces independent. RIP-10 optional cooperation retains distinct owners. RIP-11 recovers actual effects before repeat. RIP-12 changes only authorized lifecycle scope. No automatic extra coordinator, runtime or migration.
