# Capability identity and definition

A capability describes a reusable engineering function, not a host tool name or a permission. Distinguish product, capability, implementation, interface, workflow and environment as defined in the [architecture index](README.md). Role identity describes responsibility; a capability describes a function that role might select.

| Identity | Meaning |
|---|---|
| Product ID | Supplying engineering product and namespace |
| Capability ID | Stable logical function within that namespace |
| Capability version | Applicable behavioral definition (product-bound or independent) |
| Implementation revision | Exact code, procedure or service version where available |
| Interface binding | Selected invocation mechanism and supported contract |
| Operation ID | Particular invocation or attempted execution |

Bind actual installation and target separately using [installation identity](../installation/identity.md) and [state identity](../persistent-state/identity.md). A stable ID may survive compatible changes. An operation ID does not by itself prevent duplicates. Record limitations where exact external implementation revision is unavailable; never fabricate a pin.

## Fourteen definition responsibilities

| ID | Responsibility | Required information |
|---|---|---|
| CD-01 | Identity | Stable identifier and product binding |
| CD-02 | Purpose | Function and scope |
| CD-03 | Version | Applicable behavioral revision |
| CD-04 | Classification | Category and execution characteristics |
| CD-05 | Inputs | Required parameters and constraints |
| CD-06 | Preconditions | Required state and prerequisites |
| CD-07 | Authority | Applicable permissions and restrictions |
| CD-08 | Effects | Potential changes and disclosures |
| CD-09 | Dependencies | Resources and other capabilities |
| CD-10 | Execution | Implementation and supported environments |
| CD-11 | Outputs | Results, artifacts and actual effects |
| CD-12 | Verification | Criteria and evidence |
| CD-13 | Failure and recovery | Failure behavior and repetition semantics |
| CD-14 | Lifecycle | Compatibility, replacement and retirement |

Use consolidated Markdown, structured definitions or existing documents and references. Responsibilities may be satisfied across files, not necessarily separate fields. The [illustrative capability definition](../examples/capability-definition.json) is a fictional product-defined representation, not a universal schema, installed function or authorization. Maintain one identifiable behavioral definition and resolve its applicable revision before execution. See [versioning](versioning.md), [contracts](contracts.md) and [effects](effects.md).
