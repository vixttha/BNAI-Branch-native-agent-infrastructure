# Effects and authority

Declare potential effects before invocation; classifications overlap and do not constitute permission levels.

| ID | Effect | Meaning |
|---|---|---|
| CE-01 | Read | Retrieve or inspect existing information |
| CE-02 | Compute | Process or calculate |
| CE-03 | Generate | Produce new artifacts or records |
| CE-04 | Modify | Change existing state |
| CE-05 | Remove | Delete stored material or resources |
| CE-06 | External | Produce effects in another system |

Read operations can disclose sensitive data, make network requests, generate logs or incur costs. Compute can consume budget or alter temporary files. External effects may be read or mutation and require separate target binding. A preview or dry run is not inherently side-effect-free.

## Effect boundary descriptor

| Property | Purpose |
|---|---|
| Intended effect | Expected operation |
| Permitted target | Where effects may occur |
| Excluded effects | What must remain unchanged |
| Secondary effects | Logs, disclosures, network and costs |
| Persistence | Durable state changes |
| Reversibility | Recovery or compensation limitations |
| Authorization | Applicable permission/owner decision |

Reuse [AOC authority](../agent-contract/authority.md) or applicable minimal installation instructions: effective scope intersects actual host policies, tool permissions, valid owner authorization and product/target constraints. Availability or descriptor is not permission. Apply data access, execution, mutation, deletion/retention, external service and budget restrictions as applicable. Production merge, rule changes and release remain reserved when specified. Do not ask redundant approval for valid delegation or bypass denial via alternate interface. Check target/revisions and actual [concurrency protection](../persistent-state/concurrency.md) for sensitive writes. Never expose credentials or private inputs in public jobs or receipts. Verify observed effects and report unintended or uncertain effects; do not silently compensate without authority.
