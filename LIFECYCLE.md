# Reference lifecycle

Start and stop BNAI Mode using [AGENTS.md](AGENTS.md). Re-resolve reference main to an exact revision per new review; preserve older references when comparing results. Read target revisions independently. When reference or target changes during a review, identify affected findings and refresh only those.

For adopter evolution use [Installation Lifecycle Architecture](docs/installation-lifecycle/README.md); the reference and adopter lifecycles remain separate. For adopters, follow the [Layer 1 installation and lifecycle guide](docs/layers/01-persistent-branch.md). Do not install BNAI itself as a prerequisite. This reference maintains a version file, changelog, reviewed main, historical Git commits and pinned source examples; no operational adopter ledger in the reference tree. Standalone cooperative maintenance needs no VIB. A separately authorized and qualified VIB installation may manage selected versions on its dedicated branch; see [maintainer contract](AGENTS.md).

Candidate changes live on review branches. VERSION alone does not establish acceptance, integration, stability or publication. G5 accepts engineering; separate G6 approval and verified G7–G8 establish integrated, closed checkpoints. Stable-reference designation requires a specific owner decision and scoped readiness evidence, not universal adopter qualification. Formal publication/release requires separate owner approval of exact material, provenance, rights and claims. Preserve prior valid license grants, evidence and history; no force updates or silent deletion.

Independent installations evolve independently; revalidate affected relationships and reconcile coordinated effects using [Multi-Installation Architecture](docs/multi-installation/README.md). No relationship implicitly transfers identity, authority or qualification.

For initial adoption use [Installation Workflows & Portable Manifests](docs/installation-workflows/README.md). Initialization is not activation or qualification.

For scoped conformance conclusions, use [Reusable Adopter Conformance](docs/adopter-conformance/README.md): retain original historical results and revalidate affected claims after relevant changes; do not infer activation or qualification from installation or structural CI.

For development closure use [planning recovery and synchronization](docs/development-planning/recovery-synchronization.md). Preserve approved definitions and historical evidence, distinguish delivery, engineering acceptance, integration and closure; verify actual issue closure and derived projection separately.

For host changes use [cross-harness continuity](docs/cross-harness/continuity.md). Recover authoritative installation and assignment, rebind current authority and permissions, reconcile actual outstanding effects and refresh affected evidence; a host change alone does not change installation identity or authorize new operations.

Use [pattern evolution](docs/implementation-patterns/lifecycle.md) for stable pattern identities, pinned guidance and affected-claim revalidation. Reference changes never automatically migrate independent installations.
