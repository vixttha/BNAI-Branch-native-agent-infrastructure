# Freshness, compatibility and evolution

| Relevant change | Affected assessment |
| --- | --- |
| Distribution revision | Source and material claims |
| Installation identity | Identity-dependent claims |
| Configuration | Affected scope and prerequisites |
| Persistent state | State and preservation claims |
| Interface implementation | Affected interface claims |
| Authority | Affected permissions and operational conclusions |
| Execution environment | Environment-dependent evidence |
| Requirement definitions | Compatibility with current requirements |
| Unrelated content | Reuse unaffected evidence only with established rationale |

Record dependency boundaries and original requirement/check version, reference/source/target/state pins, scope, actual observation and disposition. Determine what changed and which assertions depend on it; do not automatically repeat all checks or reuse everything. If continuing applicability cannot be established, mark freshness unresolved or stale as supported, retain original result and revalidate affected claims within authority. Old passing results are not current proof by themselves. No retroactive rewriting of evidence or historical acceptance criteria.

Requirements and checks may evolve independently of product releases. Preserve stable identity/version and historical interpretation; document relevant compatibility differences, avoid silent weakening and bind current claims to applicable versions. Use [lifecycle verification](../installation-lifecycle/verification.md), [state history](../persistent-state/history.md), and [cooperation evidence](../multi-installation/verification.md); no inherited or transitive qualification. No mandatory synchronized upgrades.

For host, session, access, registration, interface or environment changes apply [cross-harness affected-claim revalidation](../cross-harness/verification.md). Preserve original evidence; revalidate dependent assertions, not automatically every unrelated check.
