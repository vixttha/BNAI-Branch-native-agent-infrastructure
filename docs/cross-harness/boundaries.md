# Host boundaries and description

CHP-D01, D02, D07; CHP-C01 Host Description Contract. Apply [installation identity](../installation/identity.md) and [execution profiles](../execution.md). Changing a host, account, session or execution environment does not by itself change installation identity.

| Entity | Responsibility |
| --- | --- |
| BNAI reference | Shared architectural methodology |
| Reusable product | Product-specific capabilities and responsibilities |
| Installation | Persistent adopter-specific identity, configuration and state |
| Persistent agent | Declared durable agent identity and architecture type, where one exists; distinct from the harness and session |
| Agent harness | Host environment providing agent facilities |
| Agent session | Temporary context and authorized assignment |
| Host integration | Applicable mappings between product responsibilities and host facilities |
| Execution environment | Actual environment in which an operation executes |

One host can use several execution environments; multiple hosts may interact with one installation only within applicable authority and concurrency safeguards. An agent role is not the host identity or a distinct independent agent. A product version is not an installation state revision.

## AIBCR-001 — Agent architecture boundaries

BNAI is a reference architecture, not itself an agent or adopter installation. A **Repo Agent** is a separate repository-native architecture with an explicitly declared canonical home; its default branch is not a BNAI installation merely because it hosts the agent. A **BNAI Branch Agent** is backed by a verified BNAI Layer 1 installation with a dedicated canonical installation branch. An external agent session may operate through a host without claiming either persistent identity, and non-agent automation remains distinct from both.

A host/session may execute on behalf of a separately verified persistent agent, but the session is not the persistent identity. A combined environment may connect a Repo Agent with independent BNAI Branch Agents through explicit, compatible relationships; identity, canonical state, ownership and authority remain independent. The Repo Agent's repository home, BNAI installation branches, project workspaces, product/tool branches and data/memory branches must be classified by their actual declared purposes, not their names. See [AIBCR-001 identity](../installation/identity.md), [branch purposes](../installation/branch-patterns.md) and [BNAI installation discovery](../installation/discovery.md).

BNAI installation discovery answers whether a candidate branch satisfies the BNAI Layer 1 installation definition. A “Not an installation” result does not prove that no Repo Agent or other agent architecture exists. Branch-purpose classification, agent architecture identity, installation status, capability readiness and authority are separate determinations.

## CHP-C01 responsibilities

| Responsibility | Recoverable information |
| --- | --- |
| Identity | Host, edition, mode and applicable version where observable |
| Mechanisms | Supported repository, instruction, tool and execution facilities |
| Configuration | Relevant enabled or disabled mechanisms |
| Dependencies | Integrations and environment prerequisites |
| Restrictions | Access, execution, privacy and cost limits |
| Provenance | Actual source, scope, revision/time and freshness |
| Uncertainty | Unknown or inaccessible observations and affected operations |

Distinguish a documented host feature, present configuration, and actual session access. A product name, marketing claim or historical session is not current evidence. Do not guess unavailable editions, versions or identities; record unknown and block only affected claims. No host description grants authority, native registration, availability or actual execution. Do not record authentication material. Use flexible representations as described in [records](records.md).

Example: a connector can expose a pinned repository without a shell. It does not establish a local workspace or any specific compute availability. A workspace tool may use remote compute; inspect the actual operation context before selection. Both may consult the same installation without requiring equivalent tools.

See the [installation home proposal](../installation/homes.md) for the dedicated, default and local profiles and their recovery checks. Existing branch requirements remain in force.
