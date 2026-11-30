# Traceability and coverage

Use explicit typed many-to-many relationships: requirement originates from decision/owner source; decision addresses requirements; package delivers outcomes within scope; deliverable supports criteria; criterion assesses requirements; verification plan identifies sufficient evidence; actual evidence supports a particular assertion/revision; gate aggregates applicable criteria. Every reference resolves within its namespace/version or an explicitly pinned external contract. A link does not transfer authority, evidence sufficiency or qualification.

Before execution inventory applicable mandatory requirements and map them to verifiable criteria and responsible packages. Identify missing coverage, orphan work, duplicate/ambiguous identities, unresolved references and conflicting scope. Return affected definitions to Head; do not invent a passing check or silently omit a requirement. An excluded optional requirement needs rationale; advisory findings cannot hide a mandatory failure. Coverage need not be one-to-one.

## Checkpoint decision trace

Suffixes refer to the [actual approved planning record](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/24#issuecomment-7267443049), not universal criterion IDs. The exact plan's criterion-to-package table controls delivery ownership; semantic review is separate.

| Decision suffix | Requirement | Acceptance suffixes | Delivery WP suffixes |
| --- | --- | --- | --- |
| 01 | R01,R08 | 02,03,27 | 02,12,15 |
| 02 | R02 | 05,22 | 02,09 |
| 03 | R02 | 08 | 03 |
| 04 | R02 | 06,03 | 02,12 |
| 05 | R02 | 07 | 02 |
| 06 | R03 | 09 | 04 |
| 07 | R03 | 10 | 04 |
| 08 | R03 | 11,12 | 05 |
| 09 | R03 | 13 | 03 |
| 10 | R01,R08 | 14,21 | 05,08 |
| 11 | R04 | 15,16 | 06 |
| 12 | R04,R08 | 17,32,33 | 07,13,14 |
| 13 | R04 | 18,35 | 07,16 |
| 14 | R04 | 19,37 | 07,17 |
| 15 | R05 | 20,21,37,38,39,40,41,42,43 | 08,17,18,19,20 |
| 16 | R06 | 22 | 09 |
| 17 | R06 | 23,26 | 10 |
| 18 | R06 | 24,30,32,33,35 | 09,12,13,14,16 |
| 19 | R07 | 25,36,43 | 10,17,20 |
| 20 | R01,R08 | 27,28 | 11 |

Illustration: a requirement to preserve records can link to a preservation package, its output and both a positive preservation assertion and safe refusal assertion. A single actual before/after observation may support several assertions only if sufficient for each. If the package is delivered but evidence missing, delivery is completed and acceptance is not-run or blocked, not pass. No universal graph database or coverage engine is required. See [requirements](requirements-scope.md), [criteria](acceptance-criteria.md) and [evidence](evidence-review.md).
