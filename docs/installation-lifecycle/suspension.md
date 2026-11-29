# Suspension and resumption

Durably establish reason, scope, restricted operations and writers, accessible inspection/recovery, pending work, authority and resumption conditions. Distinguish declared restrictions from actual enforcement: a state label does not stop external writers. No implied credential revocation, cancellation or deletion.

Reconcile in-flight operations, cancel only when safe and authorized, verify actual effects and retain unresolved work. Restrict the smallest applicable scope. Before resumption recover identity, revisions and contract, check current authority, configuration, dependencies and readiness; reconcile uncertain effects, verify restrictions can be lifted and retain those still blocked. Agent activation is separate. See [activation](../agent-contract/activation.md) and [readiness](../capabilities/discovery.md).
