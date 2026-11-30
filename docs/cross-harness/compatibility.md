# Scoped compatibility claims

CHP-D16, D17, D18; CHP-C07 Compatibility Claim Contract. Reuse [compatibility classifications](../installation-lifecycle/compatibility.md) and [evidence sufficiency](../adopter-conformance/evidence.md) per concern, not as a blanket host rating.

| Classification | Meaning |
| --- | --- |
| Compatible | Evidence supports applicable scoped requirements |
| Conditionally compatible | Explicit conditions must be satisfied |
| Migration required | Approved transformation and verification needed |
| Incompatible | Applicable requirement cannot be satisfied |
| Unknown | Insufficient evidence; block affected consequential action |

Bind each claim to actual host identity/mode/version when observable, relevant session, installation, product/source, capability and interface/implementation revisions, target/state, actual environment, applicable requirement/check version, scope, conditions, evidence, limitations, and freshness. Unknown identity or inaccessible evidence is not compatibility. Multiple classifications may coexist for different capabilities. Keep authorization, provenance, licensing and readiness separate; migration classification is not authority to migrate.

A read-only mapping may be compatible while merge or mechanical execution is unknown, incompatible or unauthorized. An unavailable interface is not proof the entire installation is unusable. Conditional claims identify unresolved conditions and cannot justify execution until required prerequisites hold. A host feature list or fictional profile cannot establish real compatibility. See [verification](verification.md) and [profiles](profiles.md).
