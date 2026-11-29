# Six lifecycle boundaries

| Lifecycle | Responsibility | Boundary |
|---|---|---|
| Product development | Design, develop, verify, release product | No automatic adopter changes |
| Distribution | Publish and discover pinned material | Publication is not permission |
| Adopter installation | Initialize, maintain, evolve, recover, retire | Primary IR-08 scope |
| Agent activation | Bind, synchronize, operate, deactivate role | Ending a session does not retire installation |
| Capability execution | Select, authorize, execute, verify operation | Invocation failure need not suspend installation |
| Persistent state | Create, change, retain and recover records | State revision independent of product version |

```mermaid
flowchart TD
 P[Product development] --> D[Distribution]
 D --> I[Adopter installation]
 A[Agent activation] -. scoped .-> I
 C[Capability execution] -. scoped .-> I
 I --> S[Persistent state]
```
Relationships, not six layers or mandatory state machines. Reuse [distribution](../installation/distribution.md), [activation](../agent-contract/activation.md), [capability lifecycle](../capabilities/lifecycle.md) and [state transitions](../persistent-state/transitions.md). Product development and distribution details outside installation interaction remain separate.
