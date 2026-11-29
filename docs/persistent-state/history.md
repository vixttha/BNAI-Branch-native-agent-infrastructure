# History, retention and archival

Use Git history for ordinary file revisions and add semantic records only when they establish facts that revision history cannot express. Git history alone does not prove authorization, external effects or execution. Do not duplicate every file change into an event ledger.

| Representation | Purpose |
|---|---|
| Current record | Present authoritative information |
| Revision history | How record content changed |
| Transition history | Meaningful operational events |
| Evidence history | What was actually observed or verified |
| Snapshot | Recoverable state at identified revisions |
| Archive | Retained inactive information |

| Retention class | Policy responsibility |
|---|---|
| Essential | Preserve required recovery, authority and current operational references |
| Historical | Retain meaningful engineering history |
| Rebuildable | Regenerate from pinned authoritative information where practical |
| Temporary | Retain only while useful and permitted |
| Restricted | Apply privacy, access, security and applicable retention constraints |

Classes can overlap; restricted data remains restricted even if essential. Set retention and deletion policy according to actual recovery needs, law, privacy and security. Do not require indefinite retention of every draft, model output, temporary file or repeated test. Preserve meaningful approval rationale and exact verification evidence or durable references; record expired/unavailable references honestly. Corrections identify superseded records and provenance; do not silently rewrite historical observations into current facts.

Secrets, credentials and unnecessary personal information must not be published to branches, receipts, logs or generated views. Removing a secret from current files does not remove historical copies; follow authorized incident response and applicable retention/deletion procedures. No promise of immutable Git history or guaranteed retention by a provider. See [recovery](recovery.md) and [installation ownership](../installation/ownership.md).
