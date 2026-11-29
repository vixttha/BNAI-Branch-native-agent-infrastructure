# Contract profiles and worked example

Profiles are recommendations, not maturity levels. Each addresses all eight AOC responsibilities through suitable artifacts or durable bindings; Layer 2 itself remains optional.

## Profile A — Compact

```text
Product-Branch/
  README.md
  AGENTS.md
  install-manifest.json
  records/
```

README and entry combine orientation, role, authority, procedures, gates and recovery. Manifest binds installation; records provide state and evidence. Easy to maintain, but split when entry becomes crowded. Existing Layer 1 capabilities remain necessary.

## Profile B — Modular

```text
Product-Branch/
  README.md
  AGENTS.md
  STANDARD.md
  WORKFLOW.md
  GATE.md
  LIFECYCLE.md
  install-manifest.json
  state/
  evidence/
```

Separate canonical responsibilities and link from entry; state/evidence remain data. Easier to navigate for recurring procedures, but coordinated updates are required.

## Profile C — Extended

```text
Product-Branch/
  README.md
  AGENTS.md
  STANDARD.md
  WORKFLOW.md
  GATE.md
  LIFECYCLE.md
  install-manifest.json
  contracts/
    authority.md
    roles.md
    interfaces.md
  procedures/
  capabilities/
  state/
  evidence/
```

Useful when multiple roles or complex interfaces justify separate documents. Higher navigation and maintenance burden; explicitly identify canonical rules and avoid duplicating laws. No CLI, skill, MCP or multi-agent framework required.

These are AOC artifact sketches, not complete installation trees. Use [installation profiles](../installation/profiles.md) for the complete substrate and ownership boundaries. No mandated filenames or universal schema.

## Worked example — Documentation Engineering Specialist

Fictional design, not an actual installation or executed trial. Mission: maintain accurate and navigable project documentation. Bind the specialist to a specific authorized adopter installation using Layer 1 metadata and exact contract/target revisions. Owner delegates internal link repairs on a designated review branch and applicable structural checks, but reserves main integration, licensing and policy changes. Procedures use W5 Inspect → Update → Verify → Reconcile.

| Responsibility | Example application |
|---|---|
| Discovery and orientation | README describes documentation maintenance and links to entry |
| Identity and entry | AGENTS identifies specialist and requires installation binding |
| Authority and laws | STANDARD records reserved actions and links to valid delegation |
| Operating procedure | WORKFLOW selects W5 and permits only bounded repairs |
| Lifecycle and recovery | LIFECYCLE requires readback of uncertain operations |
| Gates and acceptance | GATE requires exact revision, applicable link checks and review |
| Machine-readable binding | Manifest references product, installation and authorized target |
| Persistent working context | State and evidence retain assignment, decisions and results |

Load core, selected maintenance procedure/gates and relevant assignment. If a broken link is within valid standing authorization, repair and verify without redundant approval. If redesign is needed, report scope expansion; do not perform it. If the session ends after a write, recover actual branch revision and result before retry. Finish with exact changes, actual applicable check results, unresolved decisions and authorized handoff; owner approval remains necessary for main integration. This illustrates the methodology, not host compatibility or qualification.
