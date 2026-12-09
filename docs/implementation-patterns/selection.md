# Pattern selection

RIP-C02. Start from the engineering problem, not tools or desire to fill layers. Use [methodology](../methodology.md) and [composition](../composition.md). Six design responsibilities, not a mandatory execution sequence:

1. Establish problem, expected outcome, adopter and exclusions.
2. Establish durable identity, branch, target and state boundaries; RIP-01 or its compact realization RIP-02.
3. Select patterns by applicability and contraindications in the family guides.
4. Resolve required dependencies, compatibility and overlapping ownership via [pattern composition](composition.md).
5. Map responsibilities to actual artifacts and operation-specific interfaces; omit unnecessary layers.
6. Define verification, failure disposition and evidence limits.

| Need | Candidate patterns | Avoid when |
| --- | --- | --- |
| Persistent records | RIP-01, RIP-04, RIP-08, RIP-11 | No record domain needed |
| Governed development | RIP-01, RIP-03, RIP-05, RIP-06 | Advisory or routine task needs no checkpoint |
| Mechanical operations | RIP-01, RIP-06, RIP-09, RIP-12 | Missing compute or implementation; restrict affected operation |
| Read-only assessment | RIP-02, RIP-07, RIP-11 | Mutation actually required; obtain separate scope |
| Independent cooperation | RIP-01, RIP-06, RIP-10, RIP-11 | No real relationship |

Select only patterns that contribute to the intended outcome; use an existing adequate implementation before designing another. For routine work, use applicable procedures without creating a new checkpoint or product. When designing or adopting an installation, resolve all eight installation responsibilities, actual prerequisites, rationale and omitted mechanisms. No selection grants authority. Missing mandatory dependency or context blocks affected action. See [blueprints](blueprints.md).

For [product design](../methodology.md#product-design-and-development), derive architecture from necessary capabilities and actual consumers. Separate components where cohesion, ownership, testing or independent evolution justify it; do not split everything or couple unrelated installations. Choose formats, languages, libraries and interfaces according to requirements, availability, compatibility, licensing, maintenance, security and cost. Resolve material feasibility questions with appropriate source evidence or authorized scoped experiments; distinguish a plausible design from proven functionality. No universal stack, prototype or layer ordering is required; all applicable installation responsibilities remain intact.

Apply [engineering quality and efficiency](../methodology.md#engineering-quality-and-efficiency) to select a cohesive, understandable and maintainable solution that meets required functionality and actual consumer needs. Prefer adequate reuse, no change or a focused correction over speculative architecture, duplicated implementation and unrelated refactoring. Assess material reliability, compatibility and regression impact; justify added complexity by a concrete requirement or supported trade-off. A new safeguard needs a concrete uncovered failure and reason existing checks are insufficient. Do not count artifacts as quality, require a universal template or reduce complexity by weakening mandatory requirements. Consider actual resource constraints and applicable licenses; preserve independent product boundaries.

For a meaningful implementation choice, first exclude options that cannot meet mandatory requirements, actual permissions or prerequisites. Compare the remaining options against the owner's outcome, relevant compatibility, maintenance burden, security, resource cost and performance needs. Prefer the smallest adequate implementation, including no change or reuse where sufficient. A more complex design needs a concrete requirement or trade-off that justifies it; simplicity does not justify breaking correctness. For example, existing repository access may suffice for a one-time inspection, a script may suit repeatable mechanical processing, and a CLI or MCP interface may be appropriate when its actual consumers require it. No mandatory option count, numeric scoring or provider selection. See [engineering reasoning](../methodology.md#engineering-reasoning-and-decision-making).
