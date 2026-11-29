# Independent operation authority

Reuse [AOC authority](../agent-contract/authority.md): effective authority is the intersection of host policies, actual access, valid owner scope, applicable requester/provider/target constraints and gates. Categories A advisory, B delegated maintenance, C approved development and D reserved decisions remain distinct. No new permission system.

Verify delegation issuer and recipient, installation, allowed operations, targets, effects, limitations, prerequisites, time validity, revocation and provenance. A request, relationship or available capability does not grant the recipient authority. No transitive delegation without separately established applicable authority, self-grant or denial bypass. Use valid standing delegation without redundant per-operation approvals. Coordinator status grants no universal authority. Missing authority blocks the affected action; production integration remains separately reserved when applicable.
