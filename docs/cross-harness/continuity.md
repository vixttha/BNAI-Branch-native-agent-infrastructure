# Cross-harness continuity and interrupted operations

CHP-D14, D15; CHP-C06 Portability Continuity Contract. Specialize [repository-backed continuity](../agent-contract/continuity.md) and [state recovery](../persistent-state/recovery.md). The handoff references canonical responsibilities, not a competing ledger; conversation history is optional supporting context.

| Information | Responsibility |
| --- | --- |
| Installation identity | Correct infrastructure and adopter binding |
| Contract revision | Applicable trusted instructions |
| Target and state revisions | Current canonical facts and source pins |
| Assignment | Authorized objective, scope and exclusions |
| Owner decisions | Applicable authority references and restrictions |
| Workflow position | Last verified stage and outstanding obligations |
| Outstanding operations | Pending, failed, interrupted or uncertain effects |
| Evidence | Last verified results and actual observations |
| Dependencies | Pending, unavailable or unresolved conditions |
| Next permitted action | Bounded continuation or explicit stop |

Receiving session: establish authorized discovery/activation; rebind exact identities, reference/contract, target/state pins; recover mandatory context, assignment and verified authority independently; inspect actual prior effects, dependency status and evidence; refresh stale observations; determine next permitted action; reconcile and retain authorized handoff/evidence. No reliance on chat memory, implied approval or a prior assertion of success.

A host switch does not cancel an outstanding operation or create a second active Worker. Verify actual single-writer conditions, supported revision guards or serialization, shared resource contention and external side effects; check-then-write is not atomic. If a previous write response was lost, read actual ref/issue/operation state before retry. If already completed, verify and reconcile rather than repeat. If still uncertain, block affected repetition. Do not resurrect finished tasks, reverse a completed integration or restore revoked authority. Preserve historical evidence, distinguish current facts from historical observations and proposed next action from authorized action. See [operations](../persistent-state/operations.md), [concurrency](../persistent-state/concurrency.md), [development recovery](../development-planning/recovery-synchronization.md).

For independent products, a fresh compatible authorized agent recovers each selected installation's functional role separately through generic discovery, its pinned own instructions, state, source, current work and authority. It does not become the prior agent, inherit credentials, or need private conversation memory or provider identity. Dynamically recovered task relationships do not become intrinsic product dependencies. If host facilities cannot recover mandatory records or verify authority, report the exact limitation and block affected actions; unrelated authorized work can continue. See [independent product architecture](../multi-installation/README.md#independent-product-architecture).

## Practical continuation after environment change

When a facility disappears, an operation is interrupted or a session changes, recover actual assignment and durable evidence before selecting the next action. Independently re-establish applicable activation, identity, exact revisions, governing context, valid scope, permissions and environment requirements. A previously supported capability may be unavailable, denied or unknown in the current session; refresh affected mappings and compatibility claims without repeating sufficient unaffected observations. A new host does not acquire the prior session's credentials, broader permissions or an additional Worker role.

Distinguish verified absence of prior effect, verified completed effect, observed partial effect, pending operation and uncertain response using existing [operation semantics](../persistent-state/operations.md). Inspect actual refs, state and relevant external effects before consequential repetition, respecting actual writer guards or serialization. If complete, verify and reconcile progress instead of rerunning the mutation. If partial, preserve verified work and resume only remaining authorized safely supported effects. If pending, inspect actual status before deciding whether cancellation is appropriate and authorized. If unknown (including no prior effect established), do not infer verified absence; block affected repetition until safe reconciliation. Even verified absence does not itself authorize repetition. A failed result may still have changed state. A fallback must satisfy the same applicable authority, effect, recovery and evidence requirements.

Return the useful verified outcome or precise missing prerequisite, affected work and next permitted action; continue safely separable authorized work. Reuse canonical progress and applicable acceptance records, not a new mandatory handoff, host ledger or approval. No automatic migration, installation change, rollback or credential transfer. The explanation does not establish observed cross-harness continuity or behavioral qualification.
