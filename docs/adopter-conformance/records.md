# Logical conformance records

Three logical responsibilities, flexible physical representations (existing reports, logs and durable references may satisfy them). No new mandatory schema, file count or canonical ledger.

| Record | Information responsibilities |
| --- | --- |
| Conformance specification | Specification identity/version; applicable product scope; BNAI requirement references; check definitions; classification/significance; applicability; expected assertions; sufficient evidence; evolution |
| Conformance assessment plan | Assessment identity; exact specification reference; product/distribution; installation/target; intended relevant revision bindings; selected, excluded and unresolved checks with rationale; fixtures; candidate evidence; execution profile; authority and safeguards; intended effects/outcomes; recovery boundaries |
| Conformance assessment record | Plan/specification references; actual relevant revisions; per-check applicability and result; expected vs observed outcomes; evidence; actual effects; environment; reviewer and independence; freshness; limitations; overall scoped conclusion |

A specification defines obligations; a plan binds intended work but grants no authority; a record represents actual established observations or explicitly records their absence. Do not embed an enclosing SHA as already observed. Reuse [installation identities](../installation/identity.md) and [evidence](evidence.md).

## Existing profiles

| Profile | Illustrative assessment |
| --- | --- |
| Profile A — Minimal | Foundational Layer 1 responsibilities; omitted optional layers are not defects |
| Profile B — Structured | Example Layers 1 + 2 with applicable contract responsibilities |
| Profile C — Extended | Only selected additional capabilities, interfaces, relationships and dependencies |

Reuse [existing profiles](../installation/profiles.md); complexity is not quality or certification.

## Example A — Minimal installation

Fictional Layer 1 product uses discoverable independent identity and canonical records. Plan foundational checks; Layer 2–5 checks are inapplicable where those layers are absent. Full conformance still requires complete applicable coverage. No execution.

## Example B — Structured installation

Fictional Layers 1 + 2 only; no native skills/plugins or Layer 3 capability. [Specification](../examples/conformance-specification.json), [plan](../examples/conformance-assessment-plan.json) and [assessment record](../examples/conformance-assessment-record.json) share fictional pins and check definitions. Deliberately narrow claim: identity, selected contract discovery and declared deterministic index output; not full installation coverage. Applicable checks remain not-run; omitted Layer 3 has rationale. Actual authorization not assessed, effects unobserved, no receipts. No actual conformance established.

## Example C — Populated adopter

Fictional product would compare canonical records and local modifications before/after a permitted fixture operation and compare generated index against declared deterministic inputs. An unexpected changed adopter record would fail preservation; matching output alone would not compensate. Hypothetical outcomes; no fixture run.

## Example D — Conflicting or incomplete evidence

Hypothetically, a current observed identity mismatch is fail; inaccessible required evidence is blocked; an unperformed applicable check is not-run; unknown applicability blocks a favorable coverage conclusion. Even with other hypothetical passing results, a mandatory current failure prevents conformance. No observed results asserted.

## Example E — Installation evolution

Hypothetically, an earlier passing output claim is bound to original input and implementation revisions. A relevant generator change makes evidence stale for current claims; retain historical pass, revalidate affected requirements, reuse unaffected evidence only with rationale. No actual historical pass or upgrade asserted.
