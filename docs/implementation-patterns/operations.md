# Operations patterns

RIP-C04. Apply [pattern contract](pattern-contract.md) and [selection](selection.md). Illustrative design only, no executed operation, permission or actual qualification.

## RIP-07 — Read-only specialist assessment

| Responsibility | Design guidance |
| --- | --- |
| RIP-PC01 | RIP-07 at applicable pinned reference revision; Read-only specialist assessment. |
| RIP-PC02 | Owner needs grounded findings without mutation. |
| RIP-PC03 | Authorized advisory, inspection or source review. |
| RIP-PC04 | Mutation or execution outside read scope requires separate operation. |
| RIP-PC05 | [W1](../agent-contract/workflows.md), [effects](../capabilities/effects.md), [authority](../cross-harness/authority.md). |
| RIP-PC06 | Reference/target pins, scope, actual read access and mandatory context. |
| RIP-PC07 | Inspect → Analyze → Report; targeted discovery, separate facts, analysis, recommendations and limits. OP-01 with refreshed pins when needed. |
| RIP-PC08 | Target owns facts; report is analysis, not replacement state. |
| RIP-PC09 | No target write, activation or installation; report output only. |
| RIP-PC10 | RIP-01/02, optional RIP-03, RIP-06; no silent switch to RIP-08. |
| RIP-PC11 | Verify sources, scope and lack of mutation; actual review requires observed evidence. |
| RIP-PC12 | Denied/inaccessible source: restrict and report, no bypass or guessed facts. |
| RIP-PC13 | Use existing authorized reads; no CLI/MCP required. |
| RIP-PC14 | Refresh affected findings on relevant change, retain historical. |

## RIP-08 — Bounded maintenance operation

| Responsibility | Design guidance |
| --- | --- |
| RIP-PC01 | RIP-08 at applicable pinned reference revision; Bounded maintenance operation. |
| RIP-PC02 | Repeatable updates need safe execution and reconciliation. |
| RIP-PC03 | Valid standing or specific delegation for operation/target. |
| RIP-PC04 | Unknown scope, missing safeguard, material expansion or reserved decision. |
| RIP-PC05 | [W2/W5](../agent-contract/workflows.md), [OP-01–05](../persistent-state/operations.md), [concurrency](../persistent-state/concurrency.md). |
| RIP-PC06 | Actual permission, current authority, exact target, actual concurrency protection or verified safe scope. |
| RIP-PC07 | Inspect/resolve, execute bounded change, verify effects, reconcile. Select OP-02 convergent, OP-03 resumable, OP-04 creating, OP-05 non-repeatable; OP-01 reads. CP-02/04/05 as applicable. |
| RIP-PC08 | Target/source and adopter records own distinct facts; projection derived. |
| RIP-PC09 | No force, destructive cleanup, escalation or integration; permission not owner grant. |
| RIP-PC10 | RIP-04, RIP-06, optional RIP-03, RIP-12 where lifecycle involved. |
| RIP-PC11 | Compare before/after scope and readback; verify preservation and refusal conditions. |
| RIP-PC12 | Unknown outcome: reconcile effect before retry; no blind duplicate or rollback. |
| RIP-PC13 | Repository-native or optional interface preserving semantics. |
| RIP-PC14 | Refresh authority/affected checks and retain receipts. |

## RIP-09 — Mechanical capability with optional interfaces

| Responsibility | Design guidance |
| --- | --- |
| RIP-PC01 | RIP-09 at applicable pinned reference revision; Mechanical capability with optional interfaces. |
| RIP-PC02 | A repeatable transformation or check benefits from mechanical execution. |
| RIP-PC03 | Actual compatible implementation and authorized compute available. |
| RIP-PC04 | Reasoning/external operation may suffice; missing compute blocks affected execution. |
| RIP-PC05 | [Execution models](../capabilities/execution-models.md), [interfaces](../capabilities/interfaces.md), [execution](../execution.md), [packaging](../cross-harness/packaging.md). |
| RIP-PC06 | Input/output, actual environment/dependencies, target, effects, permissions and resource bounds. |
| RIP-PC07 | Select reasoning, mechanical, hybrid or external per capability. Define bounded inputs, errors, outputs, recovery and tests; shared core where practical. CLI/MCP independent; skills/plugins optional, ordinary docs not native registration. |
| RIP-PC08 | Original artifacts canonical; separate generated outputs and provenance, no-clobber where needed. |
| RIP-PC09 | Authorize compute and resource effects; no implicit install, spend or shell interpolation. |
| RIP-PC10 | RIP-06/08/12 as applicable; no mandatory CLI beneath MCP; safe authorized equivalent only. |
| RIP-PC11 | Actual VE-03/04 needs actual execution/interface evidence; design VE-01/02 only; subsets explicitly limited. |
| RIP-PC12 | Missing compute/invalid output: block/fail appropriately, preserve source, reconcile partial outputs. |
| RIP-PC13 | Product-specific language/compute, repository-native or external where sufficient. |
| RIP-PC14 | Version capability/interface independently; revalidate affected mappings. |
