# Migration architecture

Product-specific migration changes state/configuration interpretation, not merely product files.

| Responsibility | Consideration |
|---|---|
| Source schema | Exact current semantics |
| Destination schema | Intended interpretation and consumers |
| Transformation | Explicit mapping, defaults, unknowns |
| Preservation | Stable IDs, relationships, history |
| Integrity | References, digests, counts and invariants as appropriate |
| Compatibility | Supported source/destination and product revisions |
| Recovery | Consistent references, retained inputs and limits |
| Reversibility | Reversible, partial, irreversible or not assessed |
| Authority | Authorized transformation and actual permission |
| Verification | Actual output, integrity and affected consumers |

Identify loss and ambiguous mappings before writing. Never silently drop unknown records or fields. Irreversible effects require applicable authorization and explicit awareness; unknown reversibility is not a rollback promise. Define real consistency boundaries and partial states for multiple resources. Stage when risk requires and authorized; apply [concurrency](../persistent-state/concurrency.md). Verify actual transformations, not merely schema labels. Read back interrupted effects and avoid applying a migration twice. [Illustrative migration plan](../examples/migration-plan.json) is fictional and unexecuted.

## Upgrade-bound migration

A product upgrade does not automatically authorize a state migration. A schema/version label change alone is not evidence that records must be transformed. When migration is required, bind the exact current state revision and source-schema semantics to the intended destination-schema revision and selected product/package revision before any write.

1. Inventory the actual records, fields, identifiers, relationships, consumers and unknown data in scope. Separate adopter-owned and jointly managed state from product-controlled defaults and generated views.
2. Define explicit source-to-destination mappings, defaults, conditional fields, unknown-field treatment, ordering and consistency boundaries. Preserve stable IDs, relationships, history and fields outside the approved transformation; unresolved or lossy mappings block affected writes.
3. Preview intended additions, changes, retained values, exclusions, losses, generated outputs and external effects. State what is reversible, partially reversible, irreversible or not assessed; never imply that a Git commit alone restores external state.
4. Confirm compatibility, applicable migration authority, actual permission, expected state revision and safe concurrency protection. Migration is a separate consequential effect, not implied by approval to replace product-controlled files.
5. Apply only the approved transformation and verify actual output, integrity, references, counts/invariants where appropriate and affected consumers. Record the actual resulting state revision and limitations through existing evidence responsibilities.
6. If the outcome is interrupted or uncertain, inspect the actual state and correlate completed effects before continuing. Do not repeat a transformation merely because its response was lost; no operation ID by itself guarantees idempotency.

If the product cannot establish a safe mapping, consistent snapshot, applicable authority or reliable readback, block the affected migration while preserving other independently safe upgrade work. This refines existing migration responsibilities; it creates no shared migration engine, universal schema, new record or mandatory gate.
