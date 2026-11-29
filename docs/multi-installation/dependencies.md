# Scoped dependencies

Resolve provider identity, selected capability/interface, required or optional status for the particular operation, actual compatible revisions and semantics, availability, authority, freshness and failure policy.

| Condition | Disposition |
|---|---|
| Required satisfied | Proceed only if all other preconditions hold |
| Required unsatisfied | Block affected work |
| Optional unavailable | Omit or use an authorized equivalent preserving the original requirements |
| Unknown or conflicting | Resolve before dependent consequential effects |

Fallback never bypasses a verification gate or expands authority; do not auto-install, purchase, activate another product or grant permissions. Harmless reference cycles and reciprocal relationships are allowed. Bounded iterative workflows require termination and recovery conditions. Block unresolved mandatory prerequisite cycles and unbounded recursive requests. Do not reject every graph cycle or mandate a resolver runtime. See [capability composition](../capabilities/composition.md) and [compatibility](compatibility.md).
