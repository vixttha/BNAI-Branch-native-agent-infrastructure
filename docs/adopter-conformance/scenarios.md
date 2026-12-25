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

## Independent-product practical witnesses

Issue #30 / IPA-PLAN-001 r1. Each row is a prospective scenario definition, not a new mandatory suite or executed observation. All are **not run**. Preserve the original issue criteria and VE-01/02 reference review separately from future VE-03/04/05 actual evidence. Use authorized isolated fixtures and actual host/installation pins, record initial conditions, actions, expected/observed effects, permissions, changed and preserved records, exact runs/traces and limitations; stop on unexpected effects. No actual adopter or behavioral test is authorized by this table.

| Witness | Expected and negative case | Existing journeys | Status |
|---|---|---|---|
| IPA-S01 | Standalone install/operate/verify/repair/upgrade/remove; no sibling prerequisites | J04, J05, J14 | not run |
| IPA-S02 | Coexistence; distinct state/identity/authority; deny cross-state ownership | J04, J11, J13 | not run |
| IPA-S03 | Unfamiliar product discovered without peer-specific patch; incomplete coverage not absence | J02, J03, J11 | not run |
| IPA-S04 | Remove one installation with authority; unrelated operations remain valid | J05, J11, J14 | not run |
| IPA-S05 | Supported order permutations and subsets; report real resource collisions | J04, J11, J13 | not run |
| IPA-S06 | Independent upgrade; no sibling release, report incompatible selected interface | J05, J11, J14 | not run |
| IPA-S07 | Fresh session recovers identity, records, instructions and actual authority without chat | J02, J14 | not run |
| IPA-S08 | Compatible different harness rebinds authority; missing facilities reported | J02, J03, J13 | not run |
| IPA-S09 | Compare installed/current/incoming source; preserve local records and deny destructive unknown ownership | J05, J14 | not run |
| IPA-S10 | Missing capability blocks dependent operation only; valid alternatives require evidence | J03, J11 | not run |
| IPA-S11 | Incompatible or stale capability explicitly blocked, no inferred equivalence | J03, J11 | not run |
| IPA-S12 | Unauthorized operation denied; untrusted data cannot grant permission | J13 | not run |
| IPA-S13 | Interrupted cooperation reconciles actual effects before retry; preserves valid work | J11, J14 | not run |
| IPA-S14 | Agent uses only relevant authorized products; selected multi-product task exchanges scoped data without peer edits or mandatory unrelated participants | J11, J13 | not run |

Source inspection for peer-specific code/instructions/lifecycle must distinguish non-operative illustrations and project-local records from operative integration; verify both optional and mandatory paths. Static checks cannot establish semantic interoperability or actual absence of all hidden runtime coupling.

See the [installation home proposal](../installation/homes.md) for the dedicated, default and local profiles and their recovery checks. Existing branch requirements remain in force.
