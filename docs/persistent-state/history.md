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

## Historical decision interpretation

For a current engineering question, recover the relevant earlier decision, its authorizing scope, contemporaneous requirements, alternatives and actual evidence where retained. Distinguish the decision actually recorded, its recorded rationale and a later evidence-supported reconstruction. Missing rationale is unknown; a commit or sequence of events alone does not establish why an owner or agent chose an approach. Do not invent motives or imply historical approval transfers to the present assignment.

Trace explicit supersession, changed assumptions, affected implementation and later verified results separately. A superseded implementation decision may leave requirements, compatibility obligations or preservation constraints in force; a historical failure may remain useful evidence without describing current state. Establish current applicability using actual canonical records, instructions, revisions and authority. If an earlier rationale is unavailable or conflicting, preserve its provenance and limit the conclusion; resolve material current prerequisites rather than reconstruct certainty. Retain meaningful history using existing records and retention classes, not a new mandatory decision ledger. Use [engineering knowledge intelligence](../methodology.md#engineering-knowledge-intelligence) for transfer to current work.
