# Activation, suspension and termination

Distinguish role activation from [installation activation and readiness](../installation-lifecycle/initialization.md).

Voluntary specialist activation is distinct from repository rules that already apply to authorized repository work. Explicit user intent or an authorized host workflow may activate a role. Product shorthand, skills or plugins are optional entry routes; merely finding arbitrary text or a branch does not authorize activation. No universal syntax, automatic installation, credential grant or background task follows.

| State | Meaning |
|---|---|
| Inactive | No voluntary specialist role active. |
| Discovering | Locate relevant installation and contract. |
| Binding | Establish role, target, revisions and authority. |
| Synchronizing | Recover task-relevant current state. |
| Active | Perform bounded authorized operations. |
| Suspended | Pause new operations and retain recovery information. |
| Completed | Assignment met applicable exit criteria. |
| Deactivated | Voluntary role ended. |

These are descriptive states, not a mandatory runtime machine. Completion ends the assignment, not necessarily all authorized role availability; no further task is implied. Before active operation, resolve the [mandatory core](context-loading.md), [identity](identity.md) and [authority](authority.md), then applicable procedure and state. If required evidence is unavailable, report affected scope and stop or restrict to authorized inspection. Repeated activation of the same assignment should reconcile actual state, not duplicate operations.

On suspension or explicit deactivation, stop initiating new operations under that role. Identify already-started operations and actual status, safely cancel only when authorized, and preserve relevant handoff where authorized. Do not claim cancellation without verification. Deactivation does not delete records, revoke credentials, uninstall software or remove applicable host and repository security rules. A new session must establish applicable activation and valid authority independently of conversation memory. See [continuity](continuity.md).
