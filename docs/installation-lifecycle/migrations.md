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
