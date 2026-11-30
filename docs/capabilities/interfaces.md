# Independent interfaces and shared semantics

A capability is independent of the tool exposing it. Select the smallest suitable [layer composition](../composition.md). No requirement for CLI beneath MCP, a plugin, separate AOC or all five layers.

| Layer/interface | Responsibility |
|---|---|
| Layer 1 / repository-native | Durable definitions, procedures, implementation or bindings; authorized repository operations |
| Layer 2 / Agent Operating Contract | Selection, authority, procedures and gates |
| Layer 3 / skill | Specialist knowledge and selection guidance |
| Layer 3 / plugin | Host-specific packaging of supported components |
| Layer 4 / CLI | Mechanical command invocation |
| Layer 5 / MCP | Scoped tools and contextual resources |

Skills can guide selection without executing an implementation; resources are not mutation tools. A connector that reads files cannot necessarily execute Blender. A plugin's presence does not establish invocation support or permissions. Check actual interface availability and revision.

## Equivalence

Interfaces claiming the same capability preserve input meaning, target binding, authorization, permitted effects, output semantics, failure handling and verification criteria. Syntax and presentation may differ. Prefer a shared validated mechanical core where practical; independently implemented equivalents require applicable evidence. Explicitly label subsets and limitations; do not claim equivalence for unverified adapters. A repository procedure can expose a reasoning or mechanical operation only when actual prerequisites are available.

Use the [CLI guide](../layers/04-cli.md), [MCP guide](../layers/05-mcp.md) and [skills guide](../layers/03-skills-plugins.md). If wrapping commands, use fixed validated arguments and bounded execution, not shell interpolation. Denial on one interface must not be bypassed through another. Do not broaden effects when selecting an alternative. Verify actual effects and revisions using [contracts](contracts.md) and [verification](verification.md).

Apply [cross-harness capability mapping](../cross-harness/capability-mapping.md) to select actual host mechanisms, preserving shared semantics, current authority and explicit limitations. A host name or advertised feature does not establish an equivalent available interface.
