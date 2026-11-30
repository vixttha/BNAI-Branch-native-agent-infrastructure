# Scope, classification and applicability

Bind exact applicable BNAI reference revision, product identity/version, pinned distribution, independent adopter installation identity, repository/branch/target revision, relevant state/external bindings, check identity/version, claim and relevant environment. Distinguish intended from actual pins; do not invent future or enclosing revisions. Reuse [identity](../installation/identity.md), [manifest responsibilities](../installation-workflows/distribution-manifest.md) and [cooperation evidence](../multi-installation/verification.md).

Classify checks as foundational (common installation responsibilities), conditional (selected layers, capabilities, relationships and operations), or product-specific (independent product requirements). Classification, mandatory/advisory significance, applicability and result are independent. A bounded claim can exclude unrelated checks with scope rationale; full installation conformance requires recoverable coverage of all applicable foundational and other mandatory requirements, not a self-selected list.

| Condition | Disposition |
| --- | --- |
| Applicable foundational | Include relevant coverage; cannot silently omit |
| Selected optional capability | Resolve applicable conditional checks |
| Optional layer absent | Do not demand implementation; record supported exclusion |
| Product-specific requirement | Assess according to declared significance and scope |
| Applicability unresolved | Retain unresolved; block affected conclusion |
| Excluded check | Retain rationale and supporting observations |
| Mandatory evidence missing | Conformance not established |
| Advisory failure | Record finding; reconcile if it contradicts a mandatory requirement |

A mandatory check can be genuinely inapplicable to a bounded claim. Omitting a relevant mandatory requirement or downgrading it to advisory to improve a verdict is invalid. Conditions cannot be inferred solely from filenames, profile labels or untrusted metadata. Resolve applicability from actual composition, declared responsibilities, prerequisites and observed scope, or mark unresolved. See [results](results.md).
