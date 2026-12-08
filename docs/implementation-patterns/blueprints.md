# Illustrative product blueprints

RIP-C05. All six are fictional, not executed, not qualified, not actual adopter inventories or authority grants. Layouts are suggestions, not mandatory files. Each represents one independent installation on a dedicated branch and maps all [IR responsibilities](../installation/README.md). Layer selections are possible compositions only. Any actual operation requires applicable identity, access, authority, dependencies and evidence. The categories are inspired by engineering product types, not claims about named products. For a separate compact Layer 1-only walkthrough, see [Repository Review Notebook](../minimal-product-walkthrough.md); the six BP identities below remain unchanged.

## BP-01 — Development governance product

Composition: 1 + 2 + 4

Patterns: RIP-01, RIP-03, RIP-05, RIP-06, RIP-10, RIP-11

Problem: Govern scoped development checkpoints; optional RIP-10 only if a separate catalog provides referenced requirements. Remains independently usable.

Illustrative layout: README, AGENTS, WORKFLOW, GATE, binding, plans/, progress/, cli/, evidence/.

| Responsibility | Design mapping |
| --- | --- |
| IR-01 | README directs to AGENTS and plan procedures |
| IR-02 | Binding records source, installation, adopter, target and revisions |
| IR-03 | Plan, candidate verification and reconciliation; CLI optionally validates plan inventory read-only |
| IR-04 | Owner-defined scopes, allowed branch and gate rules |
| IR-05 | Approved plan/decisions own definitions; actual Git and CI own outcomes; progress/ derived |
| IR-06 | Check exact candidate, integration evidence and authority before acceptance |
| IR-07 | Retain actual run and decision receipts, not duplicated provider ledger |
| IR-08 | Recover actual PR/main before repeating merge; preserve prior plans; independent upgrade |

Operation, authority, recovery and limits: CLI takes plan pin and returns validation findings, no merge effect; missing dependency blocks CLI, not an authority bypass. W3 same-agent reference lane; optional catalog request independently authorized. Verify scope and deny stale or unapproved integration.

Evidence status: illustrative; authorization not granted; execution not run; observed effects unknown; no actual qualification.

## BP-02 — Persistent knowledge catalog

Composition: 1 + 2 + 3

Patterns: RIP-01, RIP-03, RIP-04, RIP-08, RIP-11

Problem: Maintain durable ideas/features with explicit links and decision history.

Illustrative layout: README, AGENTS, binding, skills/catalog-review/SKILL.md, records/, views/, evidence/.

| Responsibility | Design mapping |
| --- | --- |
| IR-01 | README locates entry, records and optional skill |
| IR-02 | Binding identifies catalog installation and adopter |
| IR-03 | Create/revise approved records; search and derive views |
| IR-04 | Scope, record policy, allowed categories, authorization references |
| IR-05 | Record-oriented B; records canonical, views derived, source/history preserved |
| IR-06 | Validate IDs, relations, preservation, actual readback and derived view rules |
| IR-07 | Retain operation correlation and receipts |
| IR-08 | Recover uncertain creation before repeat; version record semantics separately |

Operation, authority, recovery and limits: Optional proposed host-native skill package with pinned instructions for review, host registration/discovery and actual availability separately assessed; ordinary reading not registration. No CLI/MCP required. Denied creation or duplicate ambiguity blocks.

Evidence status: illustrative; authorization not granted; execution not run; observed effects unknown; no actual qualification.

## BP-03 — Verification and evidence product

Composition: 1 + 4

Patterns: RIP-01, RIP-04, RIP-06, RIP-09, RIP-12

Problem: Preserve scoped verification outputs and discoverable receipts.

Illustrative layout: README, binding, capabilities/, cli/, records/, evidence/.

| Responsibility | Design mapping |
| --- | --- |
| IR-01 | README describes procedure and CLI inputs |
| IR-02 | Binding distinguishes source product, adopter and target |
| IR-03 | CLI inspects pinned artifact and generates scoped result; actual execution required |
| IR-04 | Approved target, output/resource scope and evidence retention |
| IR-05 | Record-oriented or consolidated evidence bindings; provider logs and source artifacts own facts |
| IR-06 | Check exact input, output identity, environment and scope |
| IR-07 | Retain actual run/artifact digest/limitations; no qualification inflation |
| IR-08 | Reconcile partial output; preserve historical evidence and affected revalidation |

Operation, authority, recovery and limits: CLI accepts explicit source pin and output destination; no implicit overwrite, spending or external access. Missing compute blocks execution. Layer 2 not required; core authority and recovery remain discoverable.

Evidence status: illustrative; authorization not granted; execution not run; observed effects unknown; no actual qualification.

## BP-04 — Documentation specialist

Composition: 1 + 2 + 3

Patterns: RIP-02, RIP-03, RIP-07, RIP-08, RIP-11

Problem: Inspect documentation and perform separately authorized repairs.

Illustrative layout: README, AGENTS, binding, skills/doc-review/SKILL.md, records/, evidence/.

| Responsibility | Design mapping |
| --- | --- |
| IR-01 | README points to role and selected procedures |
| IR-02 | Binding identifies installation, adopter and authorized documentation target |
| IR-03 | W1 inspect/report; W5 bounded repair only under valid scope |
| IR-04 | Path exclusions, link policy, maintenance delegation and gate |
| IR-05 | Target owns documents; records retain findings, assignment and decisions |
| IR-06 | Verify exact sources and lack of writes for W1; repair readback and link checks if authorized |
| IR-07 | Retain pins, findings and actual checks separately |
| IR-08 | Recover interrupted edit from actual target; no unapproved redesign |

Operation, authority, recovery and limits: Optional proposed native review skill package declares source pin, discovery and activation method, dependencies and host-format limits. Native registration not assumed. Read-only inspection does not authorize repair.

Evidence status: illustrative; authorization not granted; execution not run; observed effects unknown; no actual qualification.

## BP-05 — Mechanical engineering toolkit

Composition: 1 + 4 + 5

Patterns: RIP-01, RIP-06, RIP-09, RIP-11, RIP-12

Problem: Transform approved source assets under mechanical constraints.

Illustrative layout: README, binding, capabilities/, implementation/, cli/, mcp/, records/, evidence/.

| Responsibility | Design mapping |
| --- | --- |
| IR-01 | README locates operations and input/output contract |
| IR-02 | Binding separates installation and target artifact identities |
| IR-03 | Optimize bounded mesh or inspect geometry; preserve source |
| IR-04 | Compute/dependency version, constraints, resource and output scope |
| IR-05 | Original asset canonical; generated output distinct, receipts bind source/output |
| IR-06 | Actual geometry and constraints, exact environment and output identity |
| IR-07 | Store execution receipt and output digest, limitations |
| IR-08 | Recover partial output, revalidate interface/compute changes; independently upgrade |

Operation, authority, recovery and limits: CLI and MCP may independently expose same scoped capability; input pin, constraints, no-clobber output and errors shared. MCP not required to wrap CLI. Actual equivalence needs evidence; missing compatible compute blocks; no implicit paid compute.

Evidence status: illustrative; authorization not granted; execution not run; observed effects unknown; no actual qualification.

## BP-06 — Repository maintenance specialist

Composition: 1 + 2

Patterns: RIP-01, RIP-03, RIP-07, RIP-08, RIP-12

Problem: Inventory branches and propose/perform separately approved retirement without deleting history.

Illustrative layout: README, AGENTS, WORKFLOW, GATE, LIFECYCLE, binding, state/, evidence/.

| Responsibility | Design mapping |
| --- | --- |
| IR-01 | README routes to maintenance role and procedure |
| IR-02 | Binding identifies adopter repository and exact target refs |
| IR-03 | Inventory read-only, propose retirement, execute approved non-destructive change |
| IR-04 | Owner-approved exact ref mapping, protected refs, naming and exclusions |
| IR-05 | Actual refs canonical; inventory projection and retirement decisions distinct |
| IR-06 | Inspect dependencies and exact refs; verify preservation of main and history |
| IR-07 | Retain before/after refs, dispositions, uncertainty |
| IR-08 | Lost response read actual refs; retirement not deletion; no forced rename or unapproved destructive action |

Operation, authority, recovery and limits: Inspect → propose → authorize → execute → verify → reconcile. No default rename, deletion or main changes; actual provider safeguards and impact review required. Optional layers absent valid.

Evidence status: illustrative; authorization not granted; execution not run; observed effects unknown; no actual qualification.
