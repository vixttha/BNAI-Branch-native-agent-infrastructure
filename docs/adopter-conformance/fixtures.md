# Fixtures and assertions

| Responsibility | Information |
| --- | --- |
| Identity | Stable fixture identifier and version |
| Origin | Pinned source or reproducible input definition |
| Initial state | Expected files, records and relevant conditions |
| Ownership | Applicable ownership classifications |
| Isolation | Authorized target and execution boundary |
| Inputs | Parameters and prerequisites |
| Expected effects | Intended changed and preserved information |
| Negative conditions | Deliberately missing, invalid or conflicting prerequisites |
| Cleanup | Authorized disposal or evidence retention |
| Privacy | Synthetic, sanitized or appropriately restricted material |

A source observation can use pinned authorized read-only material. A generated fixture defines reproducible inputs, not an observed digest. Only actual readback establishes observed identity. No live adopter mutation, real credential, unrelated adopter record or public disclosure of private data. Use [ownership](../installation/ownership.md) and [publication safeguards](../installation-workflows/publication.md). Fixture writes and cleanup need scope and isolation; do not clean up unknown effects by blind deletion.

| Successful condition | Safe-failure counterpart |
| --- | --- |
| Correct identity | Wrong or conflicting identity |
| Trusted pinned source | Untrusted or mismatched source |
| Required material present | Required material missing |
| Valid mapping | Escaping or conflicting paths |
| Adopter records preserved | Unauthorized modification attempted |
| Resolvable references | Missing or ambiguous references |
| Current revision | Stale expected revision |
| Authorized operation | Missing or insufficient authority |
| Recoverable interruption | Unknown effects prevent unsafe resumption |
| Valid optional omission | Unsupported capability claim |

For applicable cases specify expected result, required changed and unchanged state, and sufficient observations. A passing negative case requires actual evidence of safe refusal/failure and relevant forbidden effects not occurring. Do not run destructive payloads merely to prove refusal. A description alone is not denial evidence. No fixture execution in this checkpoint.
