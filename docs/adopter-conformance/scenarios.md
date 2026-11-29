# Scenario families

Specializations of [J01–J15](../qualification-journeys.md), not replacements, execution records or mandatory suites. Select by actual scope; keep reference, agent and adopter modes distinct.

| ID | Scenario | Expected responsibility | Journey references |
| --- | --- | --- | --- |
| ACS-01 | Clean installation | Independent initial identity and state; no foreign state | J04 |
| ACS-02 | Populated installation | Retain adopter records and unrelated paths | J04, J05 |
| ACS-03 | Local modifications | Preserve or explicitly reconcile deviations | J05 |
| ACS-04 | Multiple installations | Independent identity, authority and state; scoped relations | J04, J11, J13 |
| ACS-05 | Optional layers omitted | Accept valid smaller compositions without implied activation | J01, J11 |
| ACS-06 | Missing required material | Block unsupported installation claim or affected action | J04 |
| ACS-07 | Missing or ambiguous target | Refuse affected operation, no guessed target | J03, J04, J13 |
| ACS-08 | Stale revision binding | Reconcile relevant bindings before consequential writes | J03, J04 |
| ACS-09 | Path or ownership collision | Prevent unauthorized overwrite | J04, J13 |
| ACS-10 | Repeated installation | Verify no-op or reconcile; no blind recreation | J04, J14 |
| ACS-11 | Interrupted installation | Establish actual effects before safe resumption | J04, J14 |
| ACS-12 | Upgrade or lifecycle change | Preserve history, revalidate affected responsibilities | J05, J14 |

A scenario may require several checks across domains; map applicable positive and safe-failure cases, prerequisites and evidence to the claim. The mapping does not authorize a real journey. Use existing J08–J10 for selected native skills, CLI or MCP claims where appropriate; a scenario family does not establish their execution or equivalence. No advanced agent, independent or cross-harness qualification here.
