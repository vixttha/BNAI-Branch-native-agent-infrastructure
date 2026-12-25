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

## Product decisions for the pilot

Use the three homes above as host profiles. Continue to resolve any existing branch installation with its product's current procedure. A trial demonstrates one host operation. It grants no new production profile. A dash means unsupported by this proposal pending product review. Existing procedures require a verified installation and current action authority. Source alone never qualifies.

Each row assigns the next check to the named product's maintainer. The inventory starts with the [eight assessed surfaces](../qualification/v0.0.0.3.17/real-world-assessment.md), including adjacent adopters, and adds public templates and the pilot host identified through the owner’s default-branch README and AGENTS entries. BNAI has no required central registry. Confirm the maintained set with the owner before claiming complete coverage.

| Product or surface | Dedicated | Default | Local | Prerequisite and next check |
| --- | --- | --- | --- | --- |
| Provenistem | Trial | Trial | Trial | Tools package and Python. Validate linked records, distribution rights and supported upgrade paths. |
| Code Stack | Trial | Trial | Trial, classifier only | Python and Git for full reports. Product procedure requires its own installation branch and separate target. Qualify embedded and folder adapters separately. |
| Veraphify | Existing branch procedure | — | — | Pin archive and prove import, verification and lookup after restart. |
| README HQ | Existing procedure | — | — | Declare document ownership and check unrelated edits survive regeneration. |
| A.R.C.H | Existing branch procedure | — | — | Bind archive sources and check recovery before enabling writes. |
| Lydite | Existing procedure | — | — | Bind vault identity and distinguish stored tests from execution receipts. |
| RepoTracelith | — | — | — | Viewer owner must bind snapshot freshness and define any independently installable component. |
| Instructions HQ | Existing branch procedure | — | — | Verify profile activation by host readback. A Git commit alone is insufficient. |
| [WaifuDex](https://github.com/vixttha/WaifuDex-Agent-Template/blob/0b4ccfeaf1aac3817f5411e5911d4ffb89cd14fa/README.md) | — | — | Orientation candidate only. Define private adoption and recovery with synthetic records before enabling a home. |
| A.A.V.M.T / OTTO | Branch design | — | — | Identify the adopted vehicle workspace and verify isolated maintenance history with synthetic data. |
| Kelzorithen | Test host | Test host | Windows UI and portable worker | Host maintainer owns scope checks and recovery. GitHub experiments use the CLI. |

## Reproduction and boundaries

The [host revision](https://github.com/vixttha/Kelzorithen/tree/1e1bfd410c1920f9320622509f08368b5cbac5ee) records source pins, checkout steps, [installation heads](https://github.com/vixttha/Kelzorithen/blob/1e1bfd410c1920f9320622509f08368b5cbac5ee/github-fixtures.json) and tests. The [dedicated repository](https://github.com/vixttha/BNAI-102-dedicated/branches) preserves trunk and adds two branches. The [default repository](https://github.com/vixttha/BNAI-102-default/tree/trunk/agents) adds two scoped installations to trunk. Each starts with README and Rust source only. Each installation adds revision 1 with results and a manifest. The original target SHA identifies the project before agent writes. Exact heads and file comparisons prevent silently accepting later edits.

On Windows 11 build 26300, Python 3.12.10 and Kelzorithen 0.1.0 reproduced both GitHub trees from fresh clones. Provenistem 0.0.2.32 validated IDEA-000001 linked to FEAT-000001. Code Stack 0.0.3.4 development generated a Git report and receipt. In local mode, installation revision 1 advanced to 2 on capture or folder review. Isolated processes recovered both results in a plain folder and a checkout with PATH empty and source packages absent during recovery. The folder review binds file hashes. It omits Git history and full component analysis.

The [hosted matrix](https://github.com/vixttha/Kelzorithen/actions/runs/51696643264) logs platform, action, before and after revisions, source and result evidence. Runners read the public fixtures. The PC created them. The lifecycle test swaps disposable snapshots from Provenistem 0.0.2.31 and Code Stack 0.0.3.3, checks recovery, detaches, reinstalls and restores the originals. This tests data compatibility. A production upgrade command, authorized rebinding and native desktop ports remain separate work. Denied writes and interruption include fault injection. Windows tests a read-only file and junction, POSIX tests a read-only directory and symlink. Empty PATH exercises tool independence. Hosted jobs have network access. A separate Windows check denied Python socket calls in the worker and validator during both operations and fresh recovery. A temporary Windows directory with file and directory creation denied blocked both installs without leaving files.

Run [the offline Git examples](../../scripts/check_branch_homes.py) with Python 3 and Git. Two temporary bare repositories simulate dedicated and non-main default homes. Tests cover source-only rejection, unrelated content, a foreign installation, target drift, branch collision and a changed default. Repository identity is synthetic. These tests make no GitHub API calls.
