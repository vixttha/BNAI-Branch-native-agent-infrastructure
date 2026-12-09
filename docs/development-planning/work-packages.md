# Work Package Contract

| ID | Responsibility |
| --- | --- |
| WPC-01 | Stable package identity |
| WPC-02 | Objective |
| WPC-03 | Requirement references |
| WPC-04 | Authorized scope |
| WPC-05 | Explicit exclusions |
| WPC-06 | Required inputs |
| WPC-07 | Dependencies |
| WPC-08 | Responsible role |
| WPC-09 | Intended operations and effects |
| WPC-10 | Expected deliverables |
| WPC-11 | Permitted resource boundaries |
| WPC-12 | Linked acceptance criteria |
| WPC-13 | Verification responsibilities |
| WPC-14 | Completion conditions |
| WPC-15 | Failure and recovery disposition |
| WPC-16 | Revision and authority binding |

Use bounded deliverable-oriented packages, not a compulsory task per assertion or agent per package. Shared requirements, inputs, exclusions and authority can reference the approved plan. Bind actual candidate after creation; the definition is not proof of its completion. A package's delivery execution is distinct from acceptance of linked criteria. A dependent package may consume a delivered artifact without assuming its final acceptance if the required edge is output-ready and authority permits.

For [product development](../methodology.md#product-design-and-development), sequence useful deliverables by actual dependencies and intended use: establish necessary foundations, implement required capabilities, connect necessary interactions and verify the resulting functionality. Use proportionate package boundaries; combine closely related work when authorized and avoid arbitrary version counts, mandatory new phases or a package per file. Existing product work starts from the verified checkpoint, not the initial idea. A documentation-only delivery does not satisfy a requirement for working mechanical functionality. Preserve required verification and separate engineering acceptance from integration, stable designation, publication and qualification; optional improvements need not delay scope completion.

Example: a Worker delivers an acceptance-contract guide within its allowed path. Its input is the versioned approved scope and requirements, dependency is delivered requirements, effect is the new guide only, completion is actual guide readback. Linked criteria assess the contract and proportionate granularity in the later Internal Auditor review. On interruption inspect actual scoped file state before resuming; on defect correct only affected authority. Do not perform additional qualifications or imply acceptance from a delivered file.

The existing [workflow](../../WORKFLOW.md) and [role architecture](../agent-contract/workflows.md) remain intact: Head → Worker → Validate → Internal Auditor → Head, one lane; roles are not distinct agents. A review provider may process externally while the same lane remains bounded. See [dependencies](dependencies.md), [criteria](acceptance-criteria.md) and [recovery](recovery-synchronization.md).
