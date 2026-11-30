# Reusable domains

| ID | Domain | Assessment responsibility | Authoritative references |
| --- | --- | --- | --- |
| ACF-01 | Source and provenance | Trusted pinned distribution, rights and notices | [IA-02 and IR-02](../installation/README.md); [PM-02–05, PM-16](../installation-workflows/distribution-manifest.md) |
| ACF-02 | Target binding | Explicit adopter repository, branch and revision | [Identity](../installation/identity.md); [plan](../installation-workflows/installation-plan.md) |
| ACF-03 | Installation identity | Independent recoverable identity | [IR-02, IA-01–02](../installation/README.md) |
| ACF-04 | Composition | Selected layers and applicable requirements | [Compositions and pairwise contracts](../composition.md); [IA-09](../installation/README.md) |
| ACF-05 | Manifest completeness | Applicable logical record responsibilities | [PM-01–18](../installation-workflows/distribution-manifest.md) |
| ACF-06 | Material integrity | Content identity, mapping, path safety | [File identity](../installation-workflows/file-identity.md); [PM-09–10](../installation-workflows/distribution-manifest.md) |
| ACF-07 | Ownership | Ownership and modification boundaries | [IA-07](../installation/README.md); [ownership](../installation/ownership.md) |
| ACF-08 | State preservation | Canonical records and retained deviations | [PS-I01–15](../persistent-state/README.md); [preservation](../installation-workflows/preservation.md) |
| ACF-09 | Discovery | Entry points, capabilities and resolvable references | [IR-01/03, IA-05](../installation/README.md); [CAP-I01–02](../capabilities/README.md) |
| ACF-10 | Authority and publication | Actual permissions and safeguards | [AOC-I03](../agent-contract/README.md); [authority](../agent-contract/authority.md); [publication](../installation-workflows/publication.md) |
| ACF-11 | Product-specific behavior | Declared operations, data semantics, derived outputs | [CAP-I03–11](../capabilities/README.md); [PS-I03–04](../persistent-state/README.md) |
| ACF-12 | Failure and recovery | Safe refusal, interruption and repetition | [OP-01–05](../persistent-state/operations.md); [recovery](../installation-workflows/recovery-verification.md) |
| ACF-13 | Evidence | Sufficient observations, pins and limitations | [VE-01–05](../capabilities/verification.md); [IR-06/07](../installation/README.md) |
| ACF-14 | Lifecycle | Compatibility, historical evidence, revalidation | [ILC-R01–12](../installation-lifecycle/verification.md); [MI-I14–15](../multi-installation/README.md) |

Domains organize coverage, not fourteen new capabilities. Apply referenced requirements in context, including [six laws and isolation/safety](../principles.md), [multi-installation relationships](../multi-installation/README.md) when selected, and applicable optional interfaces. Combine or specialize checks with explicit requirement mapping; omitted applicable requirements remain uncovered.
