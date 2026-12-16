# Ownership and retained deviations

Reuse [five ownership classes](../installation/ownership.md).

| Class | Treatment |
|---|---|
| Product-controlled | Transfer only authorized reviewed reusable material |
| Adopter-controlled | Initialize independent values if absent and approved; preserve existing |
| Jointly managed | Reconcile defaults and local overrides; never silently replace |
| Generated | Generate through authorized reproducible procedures; preserve historical receipts |
| External references | Bind authorized resources without copying foreign state |

Licenses/notices are legal obligations, not a sixth ownership class. Record original distribution identity and actual retained local modification identity, path, responsibility and update policy. Missing required material blocks affected work; optional omission must preserve requirements. A populated target may contain unrelated content; preserve it. No foreign ledger, credentials, prior identity or private configuration transfer. Unknown/mixed ownership blocks destructive writes. Existing installation repairs, upgrades, migrations or retirement use [lifecycle](../installation-lifecycle/README.md) and applicable authority, not silent reinstallation.

## Three-way comparison for an existing upgrade

Where the original installed distribution/package baseline is available, compare it with both the actual current canonical installation and the exact incoming distribution/package. This separates upstream changes from adopter deviations and helps identify product-controlled damage without treating every difference as disposable.

Compare repository-relative path, exact content identity, file type and mode where relevant. For each affected path, record its five-class ownership, original installed identity, actual current identity, incoming identity, local deviation, intended disposition and preservation/recovery reference. Distinguish additions, updates, retained items, excluded material, conflicts, proposed removals and generated outputs.

If the original baseline is unavailable, do not invent a three-way diff. Affected writes may proceed only where product control, actual target identity and intended effect are independently established. Unknown ownership, incomplete inventory, unverified bytes or unresolved local modifications block destructive replacement of the affected paths. Preserve unaffected and unrelated work.
