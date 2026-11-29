# State profiles and worked examples

Recommended complexity profiles, not maturity levels or complete installation trees. All preserve applicable identity, canonical bindings, write policy, recovery and evidence paths. Select the smallest suitable pattern.

## Profile A — Compact

```text
state/
  current.json
evidence/
```

One or a few authoritative records; Git revision history; discoverable recovery and appropriate write policy. Easy to maintain; less granular organization. Instructions/identity may be elsewhere in installation.

## Profile B — Structured

```text
state/
  current.json
  records/
  decisions/
  handoffs/
evidence/
indexes/
```

Independent records and explicit authority per responsibility. Current summary may be derived; do not duplicate authoritative fields. Granular review and navigation with added consistency costs.

## Profile C — Extended

```text
state/
  current/
  records/
  decisions/
  operations/
  handoffs/
  external-bindings/
ledger/
evidence/
snapshots/
schemas/
indexes/
archive/
```

Choose only justified components for semantic transitions, external storage or advanced recovery; more maintenance and conflict handling. Ledger is optional, with canonical role declared. See [storage patterns](storage-patterns.md) and [installation profiles](../installation/profiles.md).

## Worked example A — Documentation engineering

Fictional compact installation. Consolidated JSON or Markdown holds assignment, applicable decisions and last verified results; ordinary Git history and pinned evidence suffice. Serialized authorized maintenance protects writes. README summary is derived, not competing authority. After interrupted edit, inspect actual branch and current assignment before retry. Verify applicable checks before claiming completion.

## Worked example B — Product planning

Fictional structured installation. Individual feature records are canonical; IDs and relationships support derived catalog and machine-readable index. One-way projection prevents competing updates; reconcile index from exact record revisions. A designated external replica is optional. Preserve meaningful decisions and prior record revisions. Protect shared indexes and duplicate IDs; if catalog generation fails, report stale view without rewriting canonical feature to match it.

## Worked example C — Development governance

Fictional extended installation. Record-oriented assignments plus semantic transitions only where needed. Product association, actual issue status, Git revision, CI execution and owner approval each have distinct authority. Serialize or enforce conditional writes over relevant invariants. Distinguish engineering completion, verification, approval, integration and closure. Lost response to merge requires actual PR/main readback; if integration occurred, verify post-merge evidence before closure. Dashboard derives from scoped canonical sources. Retain state and reconcile actual external effects after recovery, not replay blindly.

Examples illustrate architectural choices, not actual installations, executed recovery, qualification or an imposed governance system. No universal schema, mandatory service or additional layer.
