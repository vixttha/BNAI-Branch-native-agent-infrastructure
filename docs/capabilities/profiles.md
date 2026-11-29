# Capability profiles and worked examples

Recommended layouts, not maturity levels or complete installation trees. Choose the smallest adequate structure; all applicable responsibilities remain discoverable through suitable files or bindings.

## Profile A — Compact

```text
README.md
capabilities.md
state/
evidence/
```

Small set of reasoning or repository-native operations. Minimal maintenance, less granular navigation. No executable interface required.

## Profile B — Modular

```text
capabilities/
  README.md
  inspect.md
  generate.md
  validate.md
schemas/
implementation/
state/
evidence/
```

Independent definitions and reusable implementations where useful. Clearer organization with coordinated maintenance. Schemas/code only where applicable.

## Profile C — Extended

```text
capabilities/
  catalog.json
  definitions/
schemas/
implementation/
interfaces/
  cli/
  mcp/
compositions/
tests/
state/
evidence/
```

Multiple operations and selected interfaces, with higher compatibility/verification burden. CLI/MCP directories optional independently; no orchestration engine. See [installation profiles](../installation/profiles.md).

## Worked example A — Documentation inspection

Fictional documentation.inspect-links, mechanical or hybrid. Inputs: explicit target revision, selected document paths and internal link resolution policy. Effects: read and compute, disclose any network/logs (this example excludes external fetching). Requires authorized target read and suitable inspection implementation. Repository procedure or optional CLI only if actual execution is available. Outputs: actual inspected paths, findings, scope limitations. Verify resolved revision, actual paths and observed findings; repeat read-only within current scope, re-pin if freshness matters. No canonical writes. [Definition](../examples/capability-definition.json), [catalog](../examples/capability-catalog.json), [result](../examples/capability-result.json) share fictional identities and revisions. None is executed evidence.

## Worked example B — Feature management

Fictional planning.create-feature, hybrid; inputs approved feature information, installation and expected revision. Effects generate record and modify canonical state; requires explicit creation scope, unique ID and actual concurrency guard or safe serialization. Repository-native or optional mechanical interface. Validate required fields, uniqueness, write outcome and readback; derived catalog may update separately. If response lost, correlate intended creation and inspect actual state before retry; never assume a new ID is safe. Record-creating repetition. No implicit integration or new product activation.

## Worked example C — Mesh optimization

Fictional assets.optimize-mesh, mechanical or hybrid. Inputs pinned source artifact, explicit optimization constraints and no-clobber output destination. Effects read, compute and generate; preserve original asset, disclose resource and temporary-output effects. Requires compatible Blender execution, actual access and authorized output scope. Optional CLI or MCP where supported. Verify actual geometry, constraints, artifact identity and environment; report partial/invalid outputs without claiming successful optimization. Repetition depends on implementation and output policy; reconcile partial outputs before retry. No automatic installation or paid execution.

These examples demonstrate methodology, not actual README HQ, Provenistem or BART implementation/qualification. No universal schema, required interface or runtime.
