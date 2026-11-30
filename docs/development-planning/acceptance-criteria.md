# Acceptance Criterion Contract

| ID | Responsibility |
| --- | --- |
| ACC-01 | Stable identity and version |
| ACC-02 | Source requirement references |
| ACC-03 | Objective |
| ACC-04 | Applicable scope |
| ACC-05 | Significance and applicability |
| ACC-06 | Deliverable and work package references |
| ACC-07 | Prerequisites |
| ACC-08 | Independently assessable assertion |
| ACC-09 | Verification method |
| ACC-10 | Expected outcome |
| ACC-11 | Sufficient evidence requirements |
| ACC-12 | Responsible verification role |
| ACC-13 | Applicable completion gate |
| ACC-14 | Failure disposition |
| ACC-15 | Revision and freshness requirements |
| ACC-16 | Amendment and historical preservation |

Specialize, do not replace, [CCD-01–16](../adopter-conformance/check-contract.md). Inherit applicable input, fixture, positive/negative assertion, method/effects, authority and safeguard responsibilities. Record stable definition and expected outcome separately from observations, result and freshness. Resolve shared plan references without duplicating all fields; use explicit criterion version and scope. Mandatory requirements cannot be downgraded or waived without valid requirement-level authority.

Split objectives if their evidence, dependency, gate or remediation differs. Group coherent inventory or preservation assertions when the evidence and disposition are shared. No fixed criterion count and no mandatory test script. An atomic criterion need not be a microscopic assertion; a combined milestone may aggregate separately assessed requirements.

Example: replace a compound scope/internal/external review criterion with three separately measurable assertions: exact path envelope matches, assigned reviewer has reconciled scope and regression evidence, provider completed exact-head review and findings adjudicated. The first can pass while external review remains pending. Each records method, exact revision, sufficient evidence, role and gate, and its own failure response. No pass without evidence; preserve historical results when superseded. See [progress](progress.md), [evidence](evidence-review.md), [gates](gates.md).
