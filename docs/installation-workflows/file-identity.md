# File identities and safe mappings

Select distribution-appropriate exact content identities: pinned Git tree/blob with repository and revision, or package digest with algorithm and individual member identity where needed. Record file type and mode where relevant; verify actual bytes against expected identities, or explicitly record supported transformations and resulting identity. A digest establishes bytes, not trust or license. Keep distribution revision, source material identity, target baseline, observed installation revision and external state revision distinct. Resolve enclosing Git revisions externally; avoid self-digests.

| Hazard | Disposition |
|---|---|
| Absolute, escaping or parent-traversal path | Reject affected mapping |
| Duplicate destination or file/directory conflict | Resolve before publication |
| Case-equivalent or normalization-equivalent names | Evaluate actual destination behavior; reject unresolved collisions |
| Symlink or linked path component | Verify type, intended link and containment; do not follow outside authorized boundary |
| Unsupported file type, mode or encoding/transfer | Block or explicitly resolve without silent transformation |
| Unknown ownership or identity mismatch | Stop affected destructive/transfer operations |

Use repository-relative paths, inspect source and destination including link components and provider-specific normalization. Revalidate path and revision at applicable write boundary; no check-then-write atomicity claim. If safe inspection or preservation unavailable, block affected transfer. Never write secrets or private configuration to public paths/logs. No generic filesystem engine.
