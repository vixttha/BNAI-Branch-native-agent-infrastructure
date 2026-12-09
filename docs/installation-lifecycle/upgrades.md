# Ownership-aware upgrades

Bind exact current/incoming distribution, installation, target and state revisions; identify intended result, authority, compatibility, license/provenance, changed and retained paths/bindings, recovery and verification. A plan is not a receipt.

Apply [five ownership classes](../installation/ownership.md). Replace approved product-controlled material; preserve or explicitly migrate adopter-controlled identity, settings, records and historical evidence; reconcile joint material; regenerate appropriate derived views but retain historical receipts; revalidate external references. Where appropriate compare original distribution, current installation and incoming distribution. Distinguish local modifications, upstream changes and collisions; explicitly retain, merge, replace, migrate or separately authorize removal. Unknown baseline or ownership blocks destructive changes; no mandatory merge algorithm.

## Execution
1. Discover and pin exact revisions; assess [compatibility](compatibility.md).
2. Plan scope, preservation, recovery and checks; resolve conflicts.
3. Verify authority before any write including staging.
4. Stage when risk requires; simple authorized changes may use protected direct publication. Verify staged effects before promotion.
5. Recheck current pins and authority; use actual non-force revision guards, serialization or transactions as applicable. Check-then-write is not atomic; a Git guard does not cover external services. If protection is unavailable, restrict to inspection.
6. Read back actual source, installation, state and external effects; verify preservation and affected contracts.
7. Reconcile partial or uncertain effects before retry. Failed verification is not acceptance; restrict affected operations and assess recovery.

Reuse [concurrency](../persistent-state/concurrency.md), [operations](../persistent-state/operations.md) and [recovery](recovery.md). No mandatory separate gates or upgrade engine. [Illustrative plan](../examples/upgrade-plan.json) and [operation](../examples/lifecycle-operation.json) have not executed.

## Independent upstream comparison and evolution

For each installation compare its own verified installed source baseline, current pinned installation/state and verified proposed upstream revision (which need not be latest). Classify intentional adopter records/configuration, product-controlled drift or damage, available upstream changes, joint conflicts and unknown ownership. Verify distribution provenance and license before proposing a bounded repair or upgrade; report exact paths, preserved records, expected effects, compatibility, recovery and authority required. Missing baseline/provenance or unresolved ownership blocks destructive effects; never overwrite project records with upstream defaults, silently upgrade, or infer approval from another product's version.

Install, verify, repair, upgrade and remove each product independently. Within supported repository/resource conditions, installation order and sibling presence are not intrinsic prerequisites. Independent changes require no sibling patch or synchronized release merely to coexist. Reassess only affected agent-selected task contracts; report incompatibility without breaking unrelated standalone work. Retirement and removal retain existing preservation and deletion authority rules. No sibling-specific lifecycle adapter.

Use [product evolution and long-term maintenance](../methodology.md#product-evolution-and-long-term-maintenance) to distinguish a source-product correction, installation-specific repair, compatible upgrade or adequate unchanged pin. Source evolution and distribution preparation do not confer permission to alter an installation; an installation defect does not necessarily imply an upstream defect. Assess actual dependency and security exposure, supported consumers, state/configuration semantics, relevant rights and recovery limits. Reuse the existing comparison, ownership, compatibility, migration and recovery responsibilities; unknown or irreversible effects require the applicable disposition and authority. Verify actual scoped changes and preservation; no automatic adoption of latest, mandatory synchronized release, generic migration engine or intrinsic peer coupling.

## Decide whether change is needed

Start with the current installed pin and intended operation. Compare only relevant upstream changes, actual affected contracts, rights, safety, compatibility and existing evidence. A newer version or another project's upgrade is not itself a requirement. If the current pin satisfies the task, keep it; if installed material is damaged, propose bounded repair; if a needed compatible change or relevant defect requires an upgrade, propose exact scoped changes; if necessary information or safe authority is missing, block only the affected work. Explain the reason and preserved state using existing records, not a mandatory new assessment artifact. No automatic synchronization, global release coordination or unrelated pause. Revalidate affected claims; retain valid unaffected evidence.
