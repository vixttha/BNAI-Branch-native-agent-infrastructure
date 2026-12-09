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
