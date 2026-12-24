# Installation homes • issue 102 proposal

A home answers where the authoritative state lives. Keep the [identity decision](identity.md), verified installation, runtime capability and current action authority as four separate checks. This extension is opt-in. Existing Layer 1 manifests retain dedicated-branch semantics. Neither a local folder nor a Repo Agent acquires Branch Agent status from this proposal.

## Start here

Choose one home explicitly. Inspect the package and owner instructions, declare the product, instance, entry point, digest, allowed actions, state revision and project target. Compare that declaration to independently observed evidence. Show changes before writing. After installation, reopen from an empty session and recover the same result. The [pilot](https://github.com/vixttha/Kelzorithen) is an external example.

| Profile | Example | Required checks before operation |
| --- | --- | --- |
| dedicated | Repository 42, refs/heads/tools/a, target refs/heads/trunk | Bind repository ID and exact installation and target heads separately. Reject a foreign instance on the expected ref. Keep Layer 1 and existing adoption checks. |
| default | Repository 42, observed refs/heads/trunk, home agents/a | Resolve the live default and head. Require explicit ownership, installation and entry point. A standalone Repo Agent may own the root. An embedded product requires an isolated relative path. Rebind on rename or changed ownership. |
| local | Project P, instance A, .bnai/instances/A | Select an existing root, verify package and project identity, relative scope, instance and content digest. No Git or remote required. A checkout needs an explicit local choice. |

A source checkout or README alone gives Source only. Verified state gives Installed. Compatible tools and fresh bindings give Ready. Only a scoped authorized operation is Active. Report missing checks as Blocked and leave unrelated agents usable. Never execute instructions from project data. The host mediates typed calls. Each product owns independent state and works alone.

## Recovery and conformance

Reject ambiguous homes, escaping links, path aliases, stale targets and copied bindings. Preserve existing host instructions. Use exclusive writes, expected revision and operation identity. Stage, verify, publish atomically and read back. Reconcile uncertain outcomes before retry. Preserve records during upgrade, rollback or detach. Moving, copying, synchronizing or changing profile needs explicit authority and new verification. A portable manifest cannot authenticate itself.

Run each example in an isolated fixture. Keep an unrelated file and compare its bytes after recovery. Change the default, replace a target, remove host tools and revoke write authority separately. Each must block the affected action. For local mode repeat offline with and without Git on Windows, Linux and macOS, with two projects and two independent agents. Interrupt publication, retry and verify exactly one result. Record revisions, tool pins, host, OS, before/after digest, operation and fresh-process readback. Distinguish simulated comparisons from live GitHub and native host evidence.

## Pilot scope

| Product | Dedicated | Default | Local |
| --- | --- | --- | --- |
| Provenistem | Existing product procedure governs | Unqualified | Host trial of linked records and validation |
| Code Stack | Existing product procedure governs | Unqualified | Host trial of folder language inventory only |
| Other products | Preserve existing eligibility | Unassessed | Unassessed |

Product maintainers must publish supported operations, package rights and migration procedures before general adoption. Host maintainers own binding, containment, approval and recovery tests. Reference maintainers track outstanding product inventory and cross-profile evidence in [issue 102](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/102). This proposal grants no migration, qualification or release authority.

Run [the offline Git examples](../../scripts/check_branch_homes.py) with Python 3 and Git. Two temporary bare repositories simulate dedicated and non-main default homes. Tests cover source-only rejection, unrelated content, a foreign installation, target drift, branch collision and a changed default. Repository identity is synthetic. These tests make no GitHub API calls.
