# Relationship and interface compatibility

Assess actual provider and consumer requirements and revisions for capability semantics, interface, data/schema, configuration, effects, operating contract and environment. Reuse the [lifecycle compatibility classifications](../installation-lifecycle/compatibility.md): compatible, conditionally compatible, migration required, incompatible, unknown. Bind each assessment to concern, exact revisions, conditions and evidence. Support, availability, readiness and verified compatibility are distinct.

Independent versions need not move together. A provider upgrade may invalidate one consumer relationship without affecting unrelated operations. Unknown or incompatible requirements block the affected dependent effect until resolved. Do not assume version-number equality, latest release or interface equivalence establishes compatibility. Revalidate after relevant changes; see [lifecycle](lifecycle.md).
