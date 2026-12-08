# Authority and bounded delegation

For operation-specific potential effects and required authorization, use [Capability Architecture](../capabilities/README.md).

Effective authority is the intersection of host policies, actual tool permissions, valid owner scope and applicable product/target constraints, including relevant gates. Instructions alone cannot grant access. An available write tool is not authorization. A denied operation must not be bypassed through a different tool.

| Category | Purpose | Example |
|---|---|---|
| A — Advisory | Inspect, analyze and recommend within authorized scope | Read repository |
| B — Delegated maintenance | Routine operations under standing bounded delegation | Maintain an approved catalog |
| C — Approved development | Execute a selected authorized assignment | Edit review branch and run applicable checks |
| D — Reserved decisions | Require specific owner approval | Production integration, changing laws, formal release |

These are independent categories, not cumulative autonomy levels. Distinguish standing, one-time and conditional permission, reserved decisions and prohibited actions. No self-grant or transitive delegation is implied; delegation to another actor requires explicit authority.

## Delegation record responsibilities

| Property | Meaning |
|---|---|
| Authorizing party | Trusted source with authority to grant permission |
| Authorized role | Actor/role allowed to use it |
| Installation | Bound instance and relevant target |
| Operations | Precisely permitted actions |
| Restrictions | Exclusions, constraints and reserved decisions |
| Preconditions | Required revisions, gates and prior evidence |
| Validity | Scope, time/task bounds and expiry |
| Revocation | How withdrawal is established and propagated |
| Evidence | Authorized source/record and provenance |

Represent through suitable existing mechanisms; no universal database or schema. A record is a reference to authority, not a credential. Verify authenticity, applicability, current validity and actual access before consequential operations. If revocation or validity cannot be established, block the affected action. Do not expose credentials in public records.

## Decision process

1. Identify operation, effects, target and exact relevant revisions.
2. Check host/tool constraints and actual authorization; no bypass.
3. Verify owner scope and delegation, including any reserved decision.
4. Resolve applicable contract/target rules and prerequisites.
5. If all applicable conditions hold, proceed within scope without redundant approval; otherwise stop affected action, resolve missing information or ask for the specific decision.
6. Verify effects and retain appropriate evidence. Recheck changed state before later mutations.

Routine authorized edits or tests inside an approved assignment do not require per-file approvals unless an applicable constraint requires them. The same valid assignment covers necessary reads, bug corrections, ordinary implementation choices, related documentation, authorized commits and progression across approved phases. Reuse the recorded approval while applicable; do not request it again unless authority expires, is revoked or materially changes. An already authorized reserved action may proceed when its exact conditions hold. Continue independent authorized work when an affected action is blocked; report the specific missing authority, access, prerequisite or material decision. A changed target, expanded scope or expired delegation may require a new decision. Engineering acceptance is not production approval. For BNAI maintenance, owner approval of exact integration remains reserved. See [workflows](workflows.md) and [continuity](continuity.md).

For cross-installation operations apply [independent operation authority](../multi-installation/authority.md). Requests and relationships do not confer permission; verify the applicable requester, provider and target constraints.
