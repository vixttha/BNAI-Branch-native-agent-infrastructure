# Minimal product walkthrough — Repository Review Notebook

Fictional Layer 1-only design; not an installed product, executable package, universal schema or qualification result. [PAB-PLAN-001 r1](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/35) applies existing architecture. For actual work follow the [pinned core](../AGENTS.md), applicable procedures, target rules, authority and safety dependencies. This guide is task-specific, not mandatory activation context.

**Evidence status:** illustrative; authorization not granted; execution not run; observed effects unknown; no actual qualification. All sample names are fictional. Null fields are unresolved, not verified or authorized.

## 1. Design the smallest product

Problem: repository review findings are lost between sessions. Preserve revision-bound findings, identify stale results and recover them in a fresh authorized session without chat memory. Exclude reviewed-source mutation, executing target code, automatic writes, background monitoring, peer integrations and certification.

Composition: 1 (Layer 1 only). Apply [methodology](methodology.md) and [pattern selection](implementation-patterns/selection.md): compact realization RIP-02, state RIP-04 and assessment RIP-07 where applicable. No dedicated Layer 2 suite, native skill, CLI, MCP, sibling or paid service required. Actual use needs a compatible agent and authorized repository operations.

### Suggested four-file layout

```text
review-notebook/ (dedicated installation branch)
  README.md
  installation.json
  records.json
  verification.md
```

Suggested locations, not mandatory filenames, formats or file count; equivalent Markdown or existing artifacts suffice. Actual distributions include applicable license/notices. [LICENSE](../LICENSE) and [NOTICE](../NOTICE.md) govern reference material: no new permission to copy, modify or distribute BNAI as an adopter package. Independently author implementation under appropriate rights.

| IR | Concrete responsibility |
|---|---|
| IR-01 | README.md: purpose, entry, operations and applicable procedures |
| IR-02 | installation.json: product, distribution, installation, adopter, branch, target and state bindings |
| IR-03 | README.md: inspect, persist and recover contracts |
| IR-04 | installation.json: settings, target scope, ownership, authority references; no credentials |
| IR-05 | records.json: canonical adopter-owned findings and receipts |
| IR-06 | verification.md: checks, expected outcomes, failure paths and readback |
| IR-07 | records.json: revision-bound observation and actual receipt references; verification.md defines evidence |
| IR-08 | README.md and verification.md: initialization, recovery, maintenance, upgrade and retirement |

All eight [installation responsibilities](installation/README.md) apply even when records start empty.

### Illustrative artifact contents

README.md states the purpose, entry routes to binding and records, operation contracts and lifecycle below. Illustrative installation.json is an uninitialized design, not actual installed metadata.

```json
{
  "product": {"id": "fictional-review-notebook", "version": "0.1.0"},
  "distribution": {"origin": null, "revision": null},
  "installation": {"id": null, "adopter": null, "canonical_branch": "review-notebook"},
  "target": {"repository": null, "ref": null},
  "state": {"path": "records.json"},
  "settings": {"allowed_review_paths": [], "source_mutation": false},
  "authority_reference": null,
  "ownership": {
    "README.md": "product-controlled",
    "verification.md": "product-controlled",
    "installation.json": "jointly managed",
    "records.json": "adopter-controlled"
  },
  "selected_layers": [1]
}
```

Illustrative initial records.json:

```json
{"findings": [], "receipts": []}
```

Initialize a unique installation ID in its namespace, actual adopter/target bindings, trusted distribution pin and authorized scope. Resolve installation head, target SHA and state revision externally (state is at pinned installation head here); distinguish these from distribution. Never embed a commit's own SHA. A finding has a stable ID, target repo/ref/full SHA, observed path/location, factual observation, limitations, provenance/evidence references and disposition. A receipt records actual action, authority, input/output revisions, checks and effects; never invent evidence. See [identity](installation/identity.md), [ownership](installation/ownership.md) and [evidence](adopter-conformance/evidence.md).

## 2. Prepare distribution and adoption

Designer: independently author reusable README, verification and binding/defaults template. Exclude initialized adopter bindings, records, receipts, secrets and unrelated history. Empty records template is allowed, not a foreign ledger. Inventory exact reusable material, content identities, update ownership, provenance and license/notice. Verify trusted origin and pin distribution revision/artifact; branch name alone is insufficient. No actual publication.

Adopter: follow [common installation responsibilities](installation-workflows/shared-workflow.md), [human workflow](installation-workflows/human-workflow.md) or [agent workflow](installation-workflows/agent-workflow.md).

| Stage | Expected action |
|---|---|
| Discover/select | Verify origin, exact distribution, license, compatibility, contents, target and purpose |
| Inspect/preview | Pin adopter baseline; inspect existing instances and ref/path collisions; preview exact branch, selected files, exclusions, state, checks, recovery and limitations |
| Authorize | Bind scope to preview; verify actual permissions, provider enforcement and concurrency safeguards; metadata grants no authority |
| Initialize if authorized | Reviewed empty or approved existing baseline; apply only approved material, fresh independent binding and records; preserve main/unrelated refs |
| Verify/reconcile | Read back branch, identity, file identities, state, permissions and evidence; reconcile partial effects |
| Readiness | Initialized is not active or qualified; verify applicable prerequisites and separately authorized operation scope; block affected operation on unresolved evidence |

Use supported expected-revision and serialization/atomic conditional safeguards as applicable; a read then write is not atomic. Stop at proposal if safe execution unavailable. Repeated adoption first distinguishes no-op, repair, upgrade or separately authorized new installation. Reverify origin and rights on changes.

## 3. Operate and recover

Illustrative README operation contracts; no actual action or authorization.

| Operation | Inputs/preconditions | Intended effect/output | Verification/failure |
|---|---|---|---|
| Inspect | Authorized read, pinned target repo/ref/SHA, allowed paths and governing rules | Revision-bound findings in response; no write or code execution | Check pinned sources; stale/unknown context blocks affected conclusions; no persistence implied |
| Persist | Approved finding/evidence, exact installation/state pin, separate write authority, unique finding/correlation ID, safe guard | Append or reconcile approved finding/receipt in records.json only; target unchanged | Verify actual revision, changed paths and record; conflicting ID or stale head blocks; no silent overwrite or invented receipt |
| Recover | Authorized pinned installation/target/state reads, current instructions and outstanding effects | Reconstruct findings, identify stale scope in response, propose revalidation; no write implied | Compare current target/evidence, block dependent action on missing authority/provenance or ambiguous effects; reconcile before retry |

Illustrative verification.md: check bindings, standalone scope, ownership, revision guards, input/output semantics, target immutability, duplicate/conflict handling, actual readback and durable receipts. On lost response inspect actual branch and correlation ID; retain verified effect, reauthorize/revalidate before retry if definitely absent, otherwise stop. Never assume failure means no mutation. Fresh sessions rebind actual authority, not chat or prior credentials. Do not mark old findings current after target changes. See [persistent state](persistent-state/README.md) and [continuity](cross-harness/continuity.md).

## 4. Maintain independently

Use [lifecycle](installation-lifecycle/README.md) and [upgrades](installation-lifecycle/upgrades.md). Compare verified installed source baseline, current installation and incoming source. Distinguish product, joint, adopter, generated and external ownership. Preview changes, compatibility and preservation; unknown ownership/provenance blocks destructive action. Approve repair/migration, apply safe guards, read back and revalidate affected claims. Never replace adopter findings with defaults or require sibling upgrades/synchronized releases. Retirement stops writers and retains identity, records, pins and evidence; deletion/removal requires separate authority and preservation checks.

## 5. Grow only when justified

| Layer | Example independent reason |
|---|---|
| 2 | Complex delegated review roles require richer authority and handoff |
| 3 | Repeated specialist knowledge benefits from supported native skill packaging |
| 4 | Deterministic link or record checks need a mechanical command |
| 5 | Supported host needs typed scoped tools/resources |

Layer 1 remains canonical; [composition](composition.md) and [pairwise contracts](composition.md#all-ten-pairwise-interaction-contracts) apply. Each choice needs actual need, interface, provenance, authority, evidence and lifecycle review. No mandatory ordering, peer adapters or all-layer requirement.

## 6. Coexist without coupling

The Notebook works alone by design. An agent may discover another independent product, read authorized records and supply a neutral input; neither product knows the other's name, branch, schema or command. Bind selected providers in agent-local task records, not intrinsic contracts. A missing selected input blocks dependent work only. See [coexistence reviewer note](multi-installation/dependencies.md#coexistence-is-not-a-runtime-dependency). No actual interoperability claim.

## 7. Qualification readiness

Reuse [journeys](qualification-journeys.md), [deferred witnesses](adopter-conformance/scenarios.md#independent-product-practical-witnesses) and [evidence sufficiency](adopter-conformance/evidence.md). Prospective applications, not new qualification identities. If separately authorized, establish isolated fixture/source/target pins, actual permissions, expected/observed effects, preserved paths, logs/receipts and limitations.

| Future witness | Existing trace | Expected outcome | Status |
|---|---|---|---|
| Standalone initialization | J04, IPA-S01 | Own branch, empty independent state, no sibling | not run |
| Discovery | J02, J03, IPA-S03 | Fresh agent resolves identity/capability; unknown blocks | not run |
| Read-only operation | J02, J13 | Exact observations, no mutation | not run |
| Persistent operation | J13, J14 | Approved finding and actual receipt retained in scope | not run |
| Denied operation | J13, IPA-S12 | No unauthorized write | not run |
| Fresh-session recovery | J14, IPA-S07 | Canonical records and current authority recovered | not run |
| Interrupted operation | J14, IPA-S13 | Actual effect reconciled before repetition | not run |
| Independent coexistence | J11, IPA-S02, IPA-S14 | Distinct identities, relevant agent-selected participation | not run |
| Independent upgrade | J05, IPA-S06, IPA-S09 | Preserve records and unrelated products, verify compatibility | not run |

Structural checks verify the reference illustration only. VE-03/04/05, actual installation/agent behavior, reading time and practical outcomes remain unverified. Do not install BNAI itself or copy this example as an approved operational distribution.
