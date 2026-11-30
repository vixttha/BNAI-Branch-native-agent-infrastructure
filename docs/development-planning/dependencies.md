# Scoped prerequisites

Define dependency identity, source and dependent responsibility, required condition, significance, applicable scope/revision, sufficient supporting evidence, disposition and failure handling. Reference explicit versions, not assumed progress. Conditions may be:

| Kind | Condition |
| --- | --- |
| output-ready | Required artifact actually delivered and accessible |
| verified-evidence | Required observation established at relevant revision |
| accepted | Applicable acceptance decision established |
| owner-authorized | Specific authority established and still applicable |

Model required dependencies as acyclic within the execution plan; reject self-dependency, unresolved mandatory references and required cycles before affected work. An optional or advisory edge cannot hide a mandatory obligation. Independent unaffected work can proceed only in the authorized single lane. External availability and cross-installation relationships do not grant authority. Pending processing is not evidence of failure; unavailable required evidence blocks the relevant gate. Freshness is distinct from availability.

Example: guide B consumes delivered guide A, not final review of A; both are assessed later. Verification of exact candidate and proposed integration precedes semantic review. External review requires completed exact-head provider evidence and adjudication; processing may overlap externally but not create a parallel Worker. Head acceptance depends on all applicable pre-integration criteria excluding the verdict recording itself. Production requires separate owner authorization. Read [gates](gates.md) and [cooperation](../multi-installation/README.md).
