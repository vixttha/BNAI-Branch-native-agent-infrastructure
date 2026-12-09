# Workflow design patterns

Select the smallest suitable product-specific procedure. These are recommended patterns, not mandatory stages or an orchestration engine.

| ID | Pattern | Sequence | Typical use |
|---|---|---|---|
| W1 | Advisory | Inspect → Analyze → Report | Read-only assessment |
| W2 | Operational | Resolve → Execute → Verify → Record | Bounded repeatable operation |
| W3 | Development | Head → Worker → Validate → Internal Auditor → Head | Controlled development checkpoint |
| W4 | Recovery | Discover → Reconcile → Restore → Verify | Interrupted or inconsistent work |
| W5 | Maintenance | Inspect → Update → Verify → Reconcile | Delegated maintenance |

Choose an existing pattern by the requested outcome, not the number of stages: explore an idea or explain findings using advisory reasoning (W1 where applicable); design a product using methodology and applicable W1/W3 responsibilities; implement or fix an approved checkpoint under W3; perform a bounded operation under W2; recover interrupted work under W4; maintain a product under W5. These are illustrative routes, not new modes or mandatory sequences. Resume the existing assignment rather than initiate a new design; follow the approved development lane when applicable. Authorized integration uses its existing gates and specific approval, not a new workflow.

Each procedure declares entry conditions, responsibility at each stage, permitted effects, required context, acceptance/exit criteria, evidence and failure disposition.

| Pattern | Entry and exit | Evidence and failure |
|---|---|---|
| W1 | Authorized inspection scope; finish with grounded report | Pins, observations and limitations; no execution claims |
| W2 | Bound operation, target and authority; finish with checked effect and record | Actual inputs, revision, outcome; read back uncertain writes before retry |
| W3 | Approved scope and criteria; finish with Head disposition | Exact candidate, checks, review and unresolved decisions; return only failed scope to Worker |
| W4 | Established interruption and recovery scope; finish with reconciled actual state | Last verified state, outstanding operations, verified restore or explicit blocker; restore only if authorized and needed |
| W5 | Valid maintenance delegation; finish with verified changes and synchronized records | Before/after revisions, results and remaining issues; stop on scope expansion or conflict |

W3 describes the existing [BNAI review workflow](../../WORKFLOW.md), not a required workflow for every product. Stages do not imply separate agents; identify actual independent review only when a distinct reviewer participated. Engineering acceptance does not itself authorize integration. A failed check returns to the appropriate bounded stage: diagnose, correct within scope and rerun affected checks, or report a real blocker. Continue authorized phases and independent work without repeat approvals. Do not invent a larger qualification program or duplicate review; new safeguards need a concrete uncovered failure and rationale for why existing checks are insufficient. Record actual evidence, and use mechanical checks only where applicable and authorized. See [authority](authority.md) and [continuity](continuity.md).

Apply [engineering reasoning](../methodology.md#engineering-reasoning-and-decision-making) inside the selected workflow: Head understands the outcome and selects an approach; Worker resolves ordinary implementation choices and investigates material problems; Validate checks actual claims; Internal Auditor challenges material assumptions and evidence; Head reconciles results and reports remaining decisions. This illustrates W3 responsibilities, not additional stages or obligations for other patterns. Use the existing authority boundary; do not stop for routine delegated choices, and do not treat engineering judgment as reserved-action approval. Adapt the affected implementation within scope and continue.

Apply [adaptive execution and problem resolution](../methodology.md#adaptive-execution-and-problem-resolution) inside the selected pattern. In W3, return only affected failed scope to the appropriate existing responsibility; Worker diagnoses and corrects within authority, Validate reruns affected and required checks, Internal Auditor assesses actual resolution evidence and Head reconciles the disposition. Preserve verified independent progress; continue approved phases without redundant approvals. Pending providers or optional tools alone do not justify restarting or stopping unrelated work. Use existing W2/W4/W5 recovery responsibilities when applicable; no additional phase, agent, incident record or acceptance gate. Escalate only an unresolved material decision, authority, access or prerequisite and its dependent impact.

Illustrative design mappings, not observed implementations: VIB W3/W4/W5; Provenistem W1/W2/W5; Veraphify W1/W2; README HQ W1/W2/W3; Brand Identity W1/W2; Lydite W2/W3; BART W2/W3/W4. Actual products define their own procedures.

For development-specific work packages and acceptance responsibilities use [planning contracts](../development-planning/work-packages.md); delivery and acceptance are separate, and the existing workflow roles remain sequential and authority-bound.
