# Check definition

| ID | Responsibility |
| --- | --- |
| CCD-01 | Stable check identity and version |
| CCD-02 | Requirement references |
| CCD-03 | Conformance domain |
| CCD-04 | Check classification |
| CCD-05 | Mandatory or advisory significance |
| CCD-06 | Applicability conditions |
| CCD-07 | Assessment scope |
| CCD-08 | Prerequisites and dependencies |
| CCD-09 | Fixture and input responsibilities |
| CCD-10 | Expected outcome |
| CCD-11 | Positive and negative assertions |
| CCD-12 | Execution method and intended effects |
| CCD-13 | Required authority and safeguards |
| CCD-14 | Sufficient evidence requirements |
| CCD-15 | Result interpretation and limitations |
| CCD-16 | Revalidation triggers |

Recover these responsibilities in a document, existing product contract, structured record or test definition. Reuse authoritative references instead of duplication; an inapplicable mechanical fixture, effect or negative operation needs explanation, not invention. A domain ID is not a check ID or executable assertion. Bind check version to requirements; define expected behavior, evidence sufficiency, dependencies and permitted safe-failure cases before assessment. Distinguish cases and evidence modes.

Example: a read-only identity check compares observed independent installation and target binding with the declaration; missing identity blocks a trusted conclusion. An authorized isolated preservation check compares canonical records before and after the intended operation and checks forbidden effects. A safe refusal case expects no unauthorized change. These require different evidence. See [applicability](applicability.md), [fixtures](fixtures.md) and [evidence](evidence.md).

For development-specific acceptance criteria, [ACC-01–16](../development-planning/acceptance-criteria.md) specialize these unchanged CCD responsibilities. Apply existing check, applicability and evidence semantics without requiring a new schema.
