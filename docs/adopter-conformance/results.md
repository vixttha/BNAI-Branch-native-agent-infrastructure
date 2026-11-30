# Compatible results and aggregation

Retain the five canonical [journey results](../qualification-journeys.md).

| Result | Meaning |
| --- | --- |
| pass | Applicable assertion established by sufficient evidence |
| fail | Observed evidence contradicts the applicable assertion |
| blocked | Required prerequisite or sufficient evidence unavailable |
| not-run | Applicable assessment has not been performed |
| not-applicable | Requirement does not apply, with documented rationale |

Separate applicability (applicable, not-applicable, unresolved), freshness (current, stale, unresolved), and uncertainty explanation from recorded result. Inconclusive evidence that prevents establishing the assertion is blocked with explanation. Unresolved applicability cannot be passed or excluded as not-applicable. Unrun checks have no current proof. Historical pass/fail remains recorded at its original revision even if stale; current conclusion is separate. Results are not lifecycle states or operation dispositions.

| Mandatory condition within claim scope | Overall scoped conclusion |
| --- | --- |
| All applicable mandatory requirements established by sufficient current evidence, complete coverage, at least one applicable mandatory claim | Conformance established |
| Current evidence demonstrates any mandatory failure | Conformance not satisfied |
| Mandatory applicability or coverage unresolved | Coverage incomplete |
| Mandatory evidence blocked, stale or freshness unresolved | Current conformance not established |
| Applicable mandatory assessment unperformed | Assessment incomplete |
| No applicable mandatory claim | No mandatory conformance claim established |

Retain all outstanding reasons if conditions coexist. A current mandatory failure takes precedence over incomplete assessment without hiding other reasons. A stale historical failure is not automatically current. Favorable conclusions require complete relevant coverage, actual applicability and sufficient current evidence for each applicable mandatory requirement; no vacuous pass. Advisory findings remain visible; reconcile contradictions of mandatory requirements. No percentage, majority vote, certification levels, automatic activation or transitive qualification. A narrow claim does not imply full installation conformance. See [applicability](applicability.md).
