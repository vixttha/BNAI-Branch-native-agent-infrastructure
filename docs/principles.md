# Principles and qualification

Proposed category principles, informed by the six existing ecosystem laws:
1. Independence: no required umbrella runtime.
2. Composability: authorized agents discover, select and combine independent products through product-neutral interfaces; no required or optional intrinsic peer-specific integration. See the [independent product invariant](../STANDARD.md#independent-products).
3. Portability: no mandatory model, harness, or paid infrastructure.
4. Persistence: recoverable adopter-specific state outlives sessions.
5. Verification: evidence is reproducible and tied to exact revisions.
6. Owner authority: explicit scope, permissions, integration and release decisions.
7. Isolation: no cross-project data leakage; separate source and adopter state.
8. Safety: least privilege, untrusted input handling, bounded execution, no silent escalation or stale writes.

## Owner-established law: Engineering value over version progression

**Law ID:** `BNAI-LAW-ENGINEERING-VALUE-001`

> Focus on making BNAI genuinely better, not making its version number look better.

This owner-established law governs BNAI reference design, development, maintenance, prioritization and roadmap decisions. It is additional to, and does not renumber or replace, the six existing ecosystem laws or the category principles above.

- **Evidence-supported need:** A proposed change must address at least one explicit owner requirement, reproducible defect, evidence-supported material risk, unmet human/agent/consumer need, or demonstrated reusable methodology gap. A desire to reach the next number or fill a roadmap slot is not a need.
- **Reconcile before adding:** Inspect applicable existing architecture, canonical contracts, implementation, issues, historical decisions, tests and evidence. Reuse an adequate responsibility; correct only a demonstrated gap. Do not duplicate a solution that is already sufficient.
- **Smallest adequate response:** No change, reuse, focused correction or bounded improvement are valid outcomes. Add no file, feature, layer, schema, dependency, process, issue, branch, milestone, test, service or infrastructure solely to display activity or sequence progression. Add artifacts only when needed to deliver or verify a real approved outcome.
- **Version neutrality:** Version identifiers describe reference content/checkpoints under the existing version convention. A version number is not a goal, quality measure, maturity signal, stability claim, qualification, publication or authority. Do not create, advance, skip, renumber or target a version solely to maintain sequence or create an appearance of progress. When a genuinely justified content change warrants a versioned checkpoint under the existing convention, assign it from actual content and preserved history, not appearance. No specific successor number is implied.
- **Evidence and stopping:** Assess work by the actual approved outcome, preserved requirements and claim-specific evidence, not the number of versions, commits, files, features, tests or process steps. If no evidence-supported gap or owner requirement remains, stop; no change is a valid engineering outcome.
- **Authority and independence:** This law does not expand owner/delegated authority, bypass existing gates, or authorize integration, release, qualification or changes to other repositories. Independent BNAI-derived products retain owner-controlled versioning and lifecycles; this law creates no synchronized versions or product dependencies.

## Qualification
Use explicit statuses: proposed, source-observed, installation-tested, execution-tested, cross-harness-tested. Each claim must name the target, source and state revision, operation, environment and evidence; a test does not qualify unrelated capabilities. A full installation must demonstrate discovery, identity/state recovery in a fresh session, bounded mechanical operation, authorization denial and verifiable receipt. Further profiles may test CLI, skills, plugins, MCP and private/local/cloud execution independently. No universal certification is offered. Qualify the branch substrate independently; qualify each selected optional layer and interface without treating absent optional layers as failures.

The example catalog distinguishes observed branch patterns, component examples and an ecosystem index. None are declared fully qualified by this documentation audit.

Governance: proposed changes are reviewed before integration; no implied authority to change other repositories, run privileged jobs, assign product checkpoints, or release. New category standards and license require owner review.
