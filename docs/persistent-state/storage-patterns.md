# State storage patterns

Choose the smallest suitable model. Repository-native storage is preferred when it meets actual needs, not mandatory for every record. A durable installation must retain discoverable identity, state bindings and recovery information regardless of storage.

| ID | Pattern | Example | Benefits | Tradeoffs |
|---|---|---|---|---|
| A | Consolidated | state/current.json | Simple discovery/update | Contention, coarse history |
| B | Record-oriented | state/records/RECORD-001.json and index.json | Granular records and review | Navigation and index freshness |
| C | Ledger and projection | state/events/, checkpoints/, current/ | Semantic transitions/reconstruction | Replay consistency and complexity |
| D | Branch-backed external | state/bindings.json, recovery.md, external storage | Large or specialized existing state | Availability, access, synchronization and restoration |

For C, explicitly decide whether events or a current-state record are authoritative; if events are canonical, define ordering, interpretation, checkpoints and projection rebuild semantics. Do not maintain two competing authorities. Git history alone may suffice instead of event sourcing.

For D, identify external resource, adopter, authority, revision/digest where supported, permission boundary, data sensitivity, freshness and recovery path. Record limitations if immutable revisions cannot be established. A pointer alone is not proof of availability, recoverability or authorization. Never commit credentials. Public/private and cost boundaries remain separate; use [execution profiles](../execution.md).

Hybrid patterns may assign different storage to different responsibilities, e.g. independent feature JSON, Git revision history, external large artifacts. Declare canonical authority and avoid competing copies. A database, Notion, SQL or other service is optional and product-specific, not BNAI dependency. See [profiles](profiles.md), [canonical state](canonical-state.md) and [recovery](recovery.md).
