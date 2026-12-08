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

## Qualification
Use explicit statuses: proposed, source-observed, installation-tested, execution-tested, cross-harness-tested. Each claim must name the target, source and state revision, operation, environment and evidence; a test does not qualify unrelated capabilities. A full installation must demonstrate discovery, identity/state recovery in a fresh session, bounded mechanical operation, authorization denial and verifiable receipt. Further profiles may test CLI, skills, plugins, MCP and private/local/cloud execution independently. No universal certification is offered. Qualify the branch substrate independently; qualify each selected optional layer and interface without treating absent optional layers as failures.

The example catalog distinguishes observed branch patterns, component examples and an ecosystem index. None are declared fully qualified by this documentation audit.

Governance: proposed changes are reviewed before integration; no implied authority to change other repositories, run privileged jobs, assign product checkpoints, or release. New category standards and license require owner review.
