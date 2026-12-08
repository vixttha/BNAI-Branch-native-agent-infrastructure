# Evidence sufficiency and reuse

Reuse [VE-01–05](../capabilities/verification.md) without a new hierarchy: VE-01 definition review, VE-02 structural verification, VE-03 mechanical execution, VE-04 interface verification, VE-05 behavioral qualification. These are categories, not maturity stages. Reference structural CI establishes reference checks, not actual adopter VE-03/04/05.

Bind evidence to exact applicable reference/check versions, installation, relevant source/target/state revisions, case, scope, actual environment, actual actions and expected/observed outcome. Record actual effects, changed and preserved information, run/attempt/job/checkout or equivalent, reviewer identity and independence, privacy-preserving durable artifacts and limitations where relevant. Reuse sufficient source observations, logs and receipts; avoid duplicate ledgers. No guessed SHA, invented receipt or unverified observed effect.

| Condition | Interpretation |
| --- | --- |
| Current sufficient scoped evidence | May establish pass |
| Current observed contradiction | Fail |
| Missing prerequisite or evidence | Blocked |
| Other installation or interface | Insufficient without justified applicable binding; no transitive qualification |
| Changed relevant dependencies | Revalidate affected claims |
| Illustrative or expected outcome | Not actual execution evidence |
| Structural CI | Structural conclusions only |
| Same-agent assessment | Disclose; not independent review |

Inconclusive evidence that prevents a reliable assertion is blocked with reasons. Reuse historical evidence only with justified current applicability and traceable original revision; retain original outcomes. A source or evidence pin cannot grant authority or establish authenticity by itself. See [results](results.md), [revalidation](revalidation.md) and [journey evidence](../qualification-journeys.md).

## Reuse evidence from ordinary development

Prefer existing sufficient receipts and actual logs over creating a separate qualification project. Inspect the recorded claim, exact revisions, job/step and observed actions/effects; a successful workflow status alone does not establish every declared capability, skipped job or actor behavior. A source description, PR status, issue request, or mechanical test cannot establish fresh-session agent behavior; use actual authorized trace when that claim is needed. Retain narrower supported conclusions and unknowns. Do not replay already sufficient evidence merely to fill a suite. Select additional checks only for an identified material gap in the intended claim, using separately authorized isolation/effects as needed; disposable runner fixtures are an option, not a product prerequisite. No new qualification requirement or certification claim.
