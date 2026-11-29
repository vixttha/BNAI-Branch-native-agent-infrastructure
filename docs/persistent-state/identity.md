# Record identity and revisions

Distinguish these identities: installed product version; stable installation identity; exact installation branch revision; stable logical record identity; record revision; schema version; external resource revision; actual target project revision. See [installation identity](../installation/identity.md). None are interchangeable.

| Record property | Responsibility |
|---|---|
| Record ID and type | Identify logical record and interpretation |
| Installation identity/namespace | Bind adopter and avoid cross-installation collisions |
| Schema version | Establish interpretation and compatibility |
| Record revision | Identify observed state |
| Provenance | Identify source and relevant revision |
| Relationships | Stable typed references to dependencies |
| Status | Current recorded condition |
| Evidence references | Support applicable outcome claims |

Properties may be supplied by surrounding metadata, Git or external bindings rather than duplicated in each record. Scope IDs by installation/declared namespace; validate references against actual target and intended namespace. A record's logical integer version does not provide a concurrency guarantee unless enforced at write boundary. Resolve actual Git SHA externally; do not embed a commit's own SHA in its content. Pin external revisions or disclose limits.

[Illustrative state record](../examples/state-record.json) is fictional, uses a product-defined schema and no real credentials, authorization or executed result. Its relationship is a fictional reference, not a claim that an actual feature exists. An empty evidence list means no evidence is asserted. A next-action field is proposed context, not permission.

When schema is unknown or incompatible, preserve original state and block affected writes until interpretation/migration is authorized and verified. Do not infer missing IDs or automatically accept stale records. See [concurrency](concurrency.md) and [recovery](recovery.md).
