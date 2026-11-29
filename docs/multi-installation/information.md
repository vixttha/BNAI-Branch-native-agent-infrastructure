# Canonical information and disclosure

Reuse [canonical state](../persistent-state/canonical-state.md): canonical, derived, replica and historical information. Separate information, mutation and decision authority. Establish one identifiable canonical source per responsibility or field; shared access or copying does not transfer ownership. Newest timestamp alone is not authority.

Use existing [synchronization policies](../persistent-state/synchronization.md): SY-01 read-through, SY-02 projection, SY-03 replication, SY-04 explicitly reconciled bidirectional, SY-05 manual. Define direction, source and target pins, freshness, conflict handling, recovery and verification. Preserve ownership, provenance, privacy, licensing and authorized transfers. Discovery access is not permission to disclose. Do not expose credentials or private information in public artifacts or runner logs. No competing canonical records or mandatory shared database.
