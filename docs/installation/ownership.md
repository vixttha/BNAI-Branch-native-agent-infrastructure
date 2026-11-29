# Product and adopter ownership

For lifecycle change planning, use [ownership-aware upgrades](../installation-lifecycle/upgrades.md) and [migrations](../installation-lifecycle/migrations.md).

Ownership here means maintenance responsibility and update policy, not legal ownership or a new license grant. Consult actual product license and notices.

| Class | Initial installation | Upgrade |
|---|---|---|
| Product-controlled | Import reviewed capabilities, defaults, schemas, tests and migration procedures | Replace/update only approved product scope |
| Adopter-controlled | Initialize independent identity, settings, records, approvals and evidence | Preserve or explicitly migrate with compatibility and approval |
| Jointly managed | Establish defaults and adopter overrides | Reconcile conflicts; never silently overwrite |
| Generated | Produce derived material when applicable | Regenerate if reproducible; retain historical evidence when required |
| External references | Bind authorized resources without copying unrelated data | Revalidate identity, revision, access and retention |

Declare responsibility and update policy for each relevant path or binding in product-defined instructions, table or manifest. Generated receipts remain historical adopter evidence. Defaults are not adopter values. Unknown or mixed ownership blocks destructive updates until resolved.

Before import, inventory contents and exclude previous adopter ledgers, credentials, private information, unrelated records and unsafe generated artifacts. Initialize adopter state independently; never copy a product's development ledger into an unrelated project. Preserve license and provenance.

Before upgrade, pin current and incoming source, installation and external state; identify added/changed/removed paths by class, compatibility, conflict and recovery reference. Preserve state and history; require approval for migration or deletion. Prefer isolated staging and conditional/serialized writes where supported; read-then-write is not atomic. Read back uncertain outcomes. See [lifecycle](../lifecycle-guide.md) and [distribution](distribution.md).

For practical local modification preservation see [Ownership and retained deviations](../installation-workflows/preservation.md).
