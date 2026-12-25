# Installation Lifecycle Architecture

Expand IR-08 of [Installation Architecture](../installation/README.md), within Layer 1. This is a reference specification, not a sixth layer, installer, runtime, upgrade service, migration engine, registry or universal schema. Owner-approved [issue #18](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/18), cooperative lane, not a VIB assignment.

## Approved decisions
| ID | Decision |
|---|---|
| ILC-D01 | Standard responsibilities, flexible implementations |
| ILC-D02 | Descriptive states and separate activities |
| ILC-D03 | Standard initialization responsibilities, flexible procedures |
| ILC-D04 | Readiness plus operation-specific authority |
| ILC-D05 | Explicit bounded maintenance delegation |
| ILC-D06 | Pinned distributions and explicit compatibility assessment |
| ILC-D07 | Ownership-aware revision-bound planning |
| ILC-D08 | Standard migration responsibilities, product-specific implementations |
| ILC-D09 | Risk-appropriate staging and revision safeguards |
| ILC-D10 | Effects-aware and compatibility-aware recovery |
| ILC-D11 | Durable suspension and verified resumption |
| ILC-D12 | Verified installation continuity |
| ILC-D13 | Separate retirement, archival, disconnection and deletion |
| ILC-D14 | Scope-appropriate existing evidence architecture |
| ILC-D15 | Three profiles, flexible representations |

## Fifteen invariants
These refine existing laws and invariants, not replace them.

| ID | Invariant |
|---|---|
| ILC-I01 | Recoverable installation identity throughout the lifecycle |
| ILC-I02 | Six distinct lifecycle boundaries |
| ILC-I03 | Initialization does not establish authority or qualification |
| ILC-I04 | Applicable authority governs lifecycle operations |
| ILC-I05 | Exact source, installation and state revisions for consequential changes |
| ILC-I06 | Evidence-based compatibility |
| ILC-I07 | Adopter information preserved or explicitly migrated |
| ILC-I08 | Local modifications and ownership conflicts reconciled |
| ILC-I09 | Actual concurrency and revision safeguards |
| ILC-I10 | Partial and uncertain effects reconciled before repetition |
| ILC-I11 | No silent unrelated state rewind or restoration of expired authority |
| ILC-I12 | Suspension and resumption preserve identity and establish operational boundaries |
| ILC-I13 | No silent transfer of unrelated data or authority during relocation/replacement |
| ILC-I14 | Retirement does not authorize deletion |
| ILC-I15 | Intended, attempted, actual and verified outcomes distinguished |

## Reader routes
- [Boundaries](boundaries.md)
- [States](states.md)
- [Initialization](initialization.md)
- [Maintenance](maintenance.md)
- [Compatibility](compatibility.md)
- [Upgrades](upgrades.md)
- [Migrations](migrations.md)
- [Recovery](recovery.md)
- [Suspension](suspension.md)
- [Continuity](continuity.md)
- [Retirement](retirement.md)
- [Verification](verification.md)
- [Profiles](profiles.md)

Reuse [authority](../agent-contract/README.md), [state](../persistent-state/README.md) and [capabilities](../capabilities/README.md). Keep installation state, activities and request readiness separate. Issues #5, #10 and #11 remain separate. Definition and structural verification only; no actual adopter operation, behavioral or cross-harness qualification is claimed.

Revalidate affected relationships after independent lifecycle changes using [Multi-Installation Architecture](../multi-installation/lifecycle.md); do not implicitly transfer authority, identity or qualification.

See the [installation home proposal](../installation/homes.md) for the dedicated, default and local profiles and their recovery checks. Existing branch requirements remain in force.
