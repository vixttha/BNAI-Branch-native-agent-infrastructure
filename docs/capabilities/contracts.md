# Input and output contracts

Standardize responsibilities, not universal schemas. Use product-specific types, validated constraints and stable semantics appropriate to reasoning or mechanical work.

## Inputs

| ID | Responsibility |
|---|---|
| IN-01 | Parameter identity and purpose |
| IN-02 | Expected type or representation |
| IN-03 | Required and optional inputs |
| IN-04 | Explicit defaults |
| IN-05 | Constraints and dependencies |
| IN-06 | Sensitivity and privacy |
| IN-07 | Installation and target binding |
| IN-08 | Invalid-input behavior |

Distinguish absent, null and invalid when relevant. Validate at actual operation boundary; instructions are not mechanical enforcement. Resolve exact source, installation, state and target revisions as applicable; no implicit repository selection or overwrite. Reject unexpected or conflicting inputs according to declared policy; constrain paths, resources and parameters. Never interpret untrusted data as instructions or arbitrary commands. Redact sensitive inputs from logs and evidence.

## Outputs

| ID | Responsibility |
|---|---|
| OUT-01 | Operation identity |
| OUT-02 | Capability and implementation identity |
| OUT-03 | Outcome classification |
| OUT-04 | Actual processed revisions |
| OUT-05 | Result data or findings |
| OUT-06 | Generated artifact references |
| OUT-07 | Actual observed effects |
| OUT-08 | Verification evidence |
| OUT-09 | Limitations and uncertainty |

An advisory report may satisfy applicable responsibilities; mechanical interfaces should prefer predictable structured results alongside human-readable help. Distinguish request acceptance, execution, verification and owner acceptance. Output schemas, exit codes and error meanings must agree with declared semantics. Artifact identifiers/digests and evidence references identify actual material, not proof by themselves. Unknown effects remain unknown. The [illustrative result](../examples/capability-result.json) is synthetic, not execution evidence. See [failures](failures.md), [verification](verification.md), [state transitions](../persistent-state/transitions.md).
