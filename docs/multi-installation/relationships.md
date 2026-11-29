# Typed relationships

Eight logical types, not required software modules:

| ID | Type | Semantics |
|---|---|---|
| REL-01 | Reference | Refer to independently governed information |
| REL-02 | Dependency | Prerequisite for a selected operation |
| REL-03 | Provider | Offer defined capability or information contract |
| REL-04 | Consumer | Request or consume defined contract |
| REL-05 | Synchronization | Reconcile information under explicit policy |
| REL-06 | Coordination | Participate in a defined workflow |
| REL-07 | Shared resource | Operate against common resource or consistency boundary |
| REL-08 | Succession | Authorized predecessor-successor continuity |

Identify endpoints, purpose, scope, prerequisites, compatibility, authority and failure disposition. Relationships may overlap, be directional or reciprocal as appropriate. Provider and consumer are complementary perspectives, not competing canonical authorities. A declaration is not a credential, authorization, execution or availability proof. Represent with references, records or graphs as useful; no required graph store. See [dependencies](dependencies.md) and [illustrative relationships](../examples/installation-relationships.json).
