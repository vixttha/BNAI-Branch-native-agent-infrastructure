# Illustrative installation profiles

Profiles represent complexity, not maturity or certification. All address the eight responsibilities; names are recommendations. A different layout may be equivalent. Layer 1 alone is sufficient when it solves the problem.

## Profile A — Minimal

```text
Product-Branch/
  README.md
  install-manifest.json
  records/
  evidence/
```

Layer 1 only: README combines discovery, reusable procedures, configuration scope, verification and lifecycle; manifest binds identity and state; records retain adopter state; evidence retains receipts. Authorized repository operations may be sufficient. No dedicated Layer 2 required.

## Profile B — Structured

```text
Product-Branch/
  README.md
  AGENTS.md
  WORKFLOW.md
  GATE.md
  LIFECYCLE.md
  install-manifest.json
  configuration/
  capabilities/
  state/
  tests/
  evidence/
```

Possible composition 1 + 2. Separate instructions and lifecycle improve recurring role and handoff discovery. Actual authorization remains external to instructions.

## Profile C — Extended

```text
Product-Branch/
  README.md
  AGENTS.md
  STANDARD.md
  WORKFLOW.md
  GATE.md
  LIFECYCLE.md
  install-manifest.json
  configuration/
  capabilities/
  state/
  skills/
  cli/
  mcp/
  schemas/
  migrations/
  tests/
  evidence/
  .github/workflows/
```

Possible composition 1 + 2 + 3 + 4 + 5, or any appropriate subset. Add optional interfaces for specific needs; presence alone proves neither implementation nor host support. Workflow execution is cross-cutting; use actual provider capabilities and authorized triggers rather than assuming a workflow on a dedicated branch is dispatchable.

## Illustrative product mappings

| Product | Design purpose | Possible composition |
|---|---|---|
| VIB | Version and issue governance | 1 + 2 + 4 |
| Provenistem | Ideas, features, decisions | 1 + 2 |
| Veraphify | Verification and visualization evidence | 1 + 4 |
| README HQ | Documentation procedures | 1 + 2 + 3 |
| Brand Identity | Brand specs and creative assets | 1 + 3 |
| Lydite | Testing templates and records | 1 + 2 + 4 |
| BART | Asset-processing operations | 1 + 2 + 3 + 4 + 5 |

Design examples, not newly observed or qualified compositions. Consult [pinned source examples](../../examples/README.md) for historical observations. No adopter installation or runtime is implied. See [all sixteen compositions](../composition.md).
