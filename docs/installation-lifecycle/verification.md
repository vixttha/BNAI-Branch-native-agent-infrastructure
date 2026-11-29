# Lifecycle operation contract and verification

Reuse [authority](../agent-contract/authority.md), [state operations](../persistent-state/operations.md) and [capability evidence](../capabilities/verification.md).

| ID | Responsibility |
|---|---|
| ILC-R01 | Installation identity |
| ILC-R02 | Operation intent |
| ILC-R03 | Applicable authority |
| ILC-R04 | Current revision bindings |
| ILC-R05 | Intended revision bindings |
| ILC-R06 | Compatibility |
| ILC-R07 | Change scope |
| ILC-R08 | Preservation requirements |
| ILC-R09 | Recovery and limitations |
| ILC-R10 | Execution safeguards |
| ILC-R11 | Verification |
| ILC-R12 | Actual outcome and disposition |

Use existing records or durable references, not twelve mandatory files. Distinguish source, installation, operation target and external state revisions; intended bindings describe desired results, not invented future SHAs. Verify actual prerequisites, changed and preserved information, compatibility, identity and postconditions. Record completed, failed, partial or unknown effects and restrictions; reconcile before unsafe repetition. Reuse existing ten [failure classifications](../capabilities/failures.md) and five [evidence categories](../capabilities/verification.md). No new universal ledger.

Definition and structural verification for this reference do not establish actual installation execution. Actual operation verification needs scoped observations and applicable run/attempt/job or readback evidence. Distinguish same-agent and independent review. [Illustrative operation](../examples/lifecycle-operation.json) is planned, not authorized or executed, with no actual effects or receipts.

Use [conformance revalidation](../adopter-conformance/revalidation.md) to identify affected assessment claims and preserve original historical results.
