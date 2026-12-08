# Scoped dependencies

Resolve provider identity, selected capability/interface, required or optional status for the particular operation, actual compatible revisions and semantics, availability, authority, freshness and failure policy.

| Condition | Disposition |
|---|---|
| Required satisfied | Proceed only if all other preconditions hold |
| Required unsatisfied | Block affected work |
| Optional unavailable | Omit or use an authorized equivalent preserving the original requirements |
| Unknown or conflicting | Resolve before dependent consequential effects |

Fallback never bypasses a verification gate or expands authority; do not auto-install, purchase, activate another product or grant permissions. Harmless reference cycles and reciprocal relationships are allowed. Bounded iterative workflows require termination and recovery conditions. Block unresolved mandatory prerequisite cycles and unbounded recursive requests. Do not reject every graph cycle or mandate a resolver runtime. See [capability composition](../capabilities/composition.md) and [compatibility](compatibility.md).

## MI-D05 / MI-I05 disposition — IPA-D01/D02

Preserve MI-D05 (scoped required and optional dependencies) and MI-I05 (required and optional dependencies remain distinguishable) as general relationship and operation semantics. In BNAI-derived products, they apply to ordinary external technology dependencies and agent-selected task prerequisites, not intrinsic peer-specific integrations. This is an explicit owner-approved narrowing, not deletion of historical decisions. MI-D01–D04, D06–D15 and MI-I01–I04, I06–I15 continue to govern their existing responsibilities. Relationships and requests in project-local agent workflow records are not intrinsic product contracts.

| Classification | Allowed? | Example |
|---|---|---|
| Ordinary external technology | Yes | Python or Git prerequisite for a mechanical operation |
| Product-neutral input contract | Yes | An approved feature definition supplied as a document |
| Dynamically selected task prerequisite | Yes | Agent obtains an approved record from an authorized compatible capability or another valid source |
| Required intrinsic peer awareness | No | Import a sibling's implementation or require its branch |
| Optional intrinsic peer awareness | No | Detect a named sibling, call its command, or use its product-specific schema/adapter if present |
| Non-operative illustration or genuine project-local user record | Yes | A documented example or historical source citation; does not control behavior |

Peer-specific names, branches, URLs, identities, schemas, versions, commands, presence checks, special cases, imports and adapters must not be built into operative product code, instructions, installation or lifecycle procedures, even as optional fallbacks. A generic capability interface is permitted only if it does not encode a sibling requirement in disguise. No common implementation package, mandatory runtime, database, fixed product list or coordinated release merely for composition. Non-operative examples and genuine project-local records may identify products without coupling.

A selected task can require information or an operation; bind the actual provider in the agent's scoped plan, not a product's intrinsic contract. If a required input cannot be obtained from an authorized compatible source, block only that task's dependent operation. Optional context can be omitted only if requirements remain satisfied. Missing siblings never defeat a product's independently declared standalone responsibilities. Do not silently weaken scope or fabricate compatibility. The [illustrative agent-local relationships](../examples/installation-relationships.json) are not product dependencies.
