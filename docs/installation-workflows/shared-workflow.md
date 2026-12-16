# Common installation responsibilities

Apply the existing [adoption sequence](../installation/distribution.md), IR-01–08 and [initialization](../installation-lifecycle/initialization.md). Human and agent interfaces satisfy the same responsibilities; these are not mandatory software states or individual approvals.

1. Discover intended product, purpose and applicable responsibilities.
2. Select trusted distribution, version and exact source identity.
3. Bind adopter, dedicated branch, baseline and operation target.
4. Inspect existing installations, refs, files, identities and collisions.
5. Assess provenance, dependencies, ownership, license and compatibility.
6. Plan selected material, intended effects and preservation.
7. Preview exact changes, exclusions and limitations.
8. Authorize applicable operations and verify actual permissions and safeguards.
9. Apply only authorized, safely supported operations.
10. Read back actual resulting branch, files, identity and state.
11. Verify applicable postconditions and retain actual evidence.
12. Reconcile disposition, incomplete effects and limitations.

Read-only inspection itself must be authorized. Equivalent sequences may combine steps but never bypass prerequisites; refresh affected bindings on drift. Distinguish installation from activation and qualification. No copying BNAI itself or mandatory provider. See [human workflow](human-workflow.md), [agent workflow](agent-workflow.md) and [recovery](recovery-verification.md).

## Practical independent adoption

Use the twelve responsibilities above at the actual condition of the assignment; this route is an explanation, not additional steps, approvals, records or lifecycle states.

- **Discover and select:** recover the intended product, actual source pin and applicable rights. Inspect the authorized adopter and its existing instances, relevant refs and coverage using [discovery](../installation/discovery.md). Missing coverage is not proof of absence. Distinguish actual new installation from verified no-op, repair, upgrade or conflicting identity. Confirm applicable [compatibility](../installation-lifecycle/compatibility.md), required dependencies and conditions; do not assume latest is best.
- **Bind and preview:** establish the exact destination repository, dedicated canonical branch, expected absence and approved creation base or existing baseline. A branch from main inherits its tree; a genuinely empty baseline must be verified if required, not obtained by unauthorized deletion. Use [installation plan](installation-plan.md), [material selection](distribution-manifest.md#practical-material-and-record-selection), [file identity](file-identity.md) and [preservation](preservation.md) to map selected material, exclusions, paths, ownership, local modifications, expected effects and recovery. Preserve unrelated content, refs, prior evidence and local overrides; reconcile mixed ownership and block unresolved destructive changes.
- **Apply authorized effects:** choose [human](human-workflow.md) or [agent](agent-workflow.md) route by actual available facilities. Both retain the same twelve responsibilities, actual authority and [safe publication](publication.md) safeguards. Valid bounded delegation needs no redundant per-file approval. Inspect actual permissions, revision and concurrency protection; read-before-write is not atomic. Prefer safe guarded publication, or staged effects only when safe and recoverable; if no adequate mechanism, stop affected writes at preparation. Do not overwrite a conflicting instance, force-update, merge into main or modify another product.
- **Initialize independently:** satisfy all eight IR through product-specific entry, identity/source binding, capabilities, configuration, state, verification, evidence and maintenance responsibilities. Initialize only approved independent values and state; preserve existing adopter values and reconcile joint defaults. Keep a single canonical installation branch, distinct source/distribution/installation revisions and durable state references. No copied authorization, mandatory catalog, sibling product, common schema or extra installer.
- **Verify and reconcile:** use [readback and recovery](recovery-verification.md#practical-adoption-evidence) to establish actual effects, preserved paths and state, exact refs and identities, applicable checks, limitations and disposition. Recover actual effects before repeating; an unverified or partially initialized branch is not a completed installation. Discoverable entry points may support authorized project-level navigation, not a permission grant or registry. Activation and operation require their own actual prerequisites; qualification is separate.

## Practical existing-installation upgrade

Use this shared route for a previously initialized installation. It is the canonical application of the existing lifecycle responsibilities, not another gate, approval sequence or software component; human and agent interfaces use the same semantics.

- **Discover the existing installation.** Verify its stable identity, host binding, canonical branch, exact current head/tree and relevant state revision. Do not initialize a replacement or infer absence from incomplete discovery.
- **Pin the incoming material.** Resolve exact source/distribution/package identities and applicable rights. Compare the original installed baseline where available, actual installation and incoming material by path, content identity, type/mode and the five ownership classes. Preserve local deviations and block unknown or incomplete destructive changes.
- **Assess compatibility.** Evaluate each affected concern. Resolve required conditions and any explicitly authorized state migration before planning publication.
- **Preview exact effects.** List additions, updates, retained material, exclusions, conflicts, migrations, removals, expected effects, safeguards and recovery. The preview is not authority.
- **Recognize a true no-op.** If the verified installation already matches the requested result, make no commit, file rewrite, migration, state refresh or branch change.
- **Verify authority and protection.** Confirm operation-specific authority, actual permission, expected current head and relevant concurrency protection. If safe publication is unavailable, remain advisory.
- **Update in place.** Apply only the approved delta to the same canonical branch using non-force expected-head publication; preserve history, identity, adopter state and unrelated refs.
- **Read back actual results.** Inspect branch/head/tree, changed paths and identities, preserved state/history and external effects; compare against the preview.
- **Reconcile interruption.** For uncertainty, inspect actual effects before any retry. Never blindly replay, reset, force or rewind later work.

See [ownership-aware upgrades](../installation-lifecycle/upgrades.md), [migration](../installation-lifecycle/migrations.md), [publication](publication.md) and [recovery/readback](recovery-verification.md). No live adopter upgrade or universal updater is implied.

### Illustrative adoption cases

| Situation | Appropriate application |
|---|---|
| New dedicated installation on an approved empty baseline | Verify actual empty tree/expected absence and exact creation base, then selected material and independent initialization; read back identity, tree and scope |
| Approved populated baseline with unrelated content | Preserve unrelated paths/refs and adopter state; resolve collisions and preview exact effects before authorized changes |
| Matching existing installation | Inspect actual source/identity/state and intended effects; verify no-op or use authorized repair/upgrade, not blind recreation |
| Same name but conflicting identity or incomplete source/target coverage | Resolve actual identity and missing evidence; restrict affected mutation, do not infer absence or overwrite |
| Missing applicable file, rights, compatibility or safe write facility | Identify affected prerequisite, preserve independent work and stop affected transfer; use sufficient authorized alternatives only |
| Lost response or partial transfer | Inspect actual refs, bytes, state and effects, preserve verified progress and resume only remaining authorized safe work |

These are source-level cases, not executed installations, evidence of actual compatibility or new qualification journeys.
