# Diagnostic anti-patterns

These ten diagnostics apply existing principles, not new laws. A symptom is a review lead, not proof of a defect; inspect actual scope and evidence.

| ID | Anti-pattern | Recognizable symptom | Consequence | Safer alternative | Canonical reference |
| --- | --- | --- | --- | --- | --- |
| AP-01 | Layer inflation | Every optional layer selected by default | Unnecessary dependencies and maintenance | Choose smallest adequate composition | [Reference](../composition.md) |
| AP-02 | Template cloning | Foreign state and identity copied with package | Data leakage and wrong bindings | Selective material mapping and fresh adopter state | [Reference](../installation-workflows/preservation.md) |
| AP-03 | Agent identity duplication | Competing authoritative instructions | Conflicting scope and procedure | Resolve one applicable canonical contract | [Reference](../agent-contract/instructions.md) |
| AP-04 | Canonical state duplication | Two ledgers both claim actual status | Drift and contradictory decisions | Assign responsibility owner and derived projection | [Reference](../persistent-state/canonical-state.md) |
| AP-05 | Workflow inflation | Extra stages/approvals without requirements | Unnecessary delays | Select existing appropriate W1–W5 | [Reference](../agent-contract/workflows.md) |
| AP-06 | Interface coupling | MCP requires CLI even when independent | Unnecessary dependency | Shared semantics, independently optional interfaces | [Reference](../capabilities/interfaces.md) |
| AP-07 | Harness dependency | Chat or one host owns indispensable state | Loss of continuity | Durable canonical recovery and explicit host binding | [Reference](../cross-harness/continuity.md) |
| AP-08 | Evidence inflation | Green structural CI labeled runtime qualification | False confidence | Scoped VE evidence and actual observations | [Reference](../capabilities/verification.md) |
| AP-09 | Authority inheritance | Relationship or tool access treated as permission | Unauthorized effects | Verify independent operation-specific authority | [Reference](../multi-installation/authority.md) |
| AP-10 | Umbrella dependency | All products must install controlling runtime | Coupled lifecycle and failure | Independent operation and optional relationships | [Reference](../multi-installation/README.md) |

Do not require remediation for absent optional layers or unobserved hypothetical risks. Report actual findings and bounded recommendations.
