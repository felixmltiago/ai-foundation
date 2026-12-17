# Capability: version-control

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | Several writers (agents and bots count), review before changes land (pull requests), CI checks, a precise history of who changed what, or a remote front end (phone bot, server agent) that reaches the workspace through a Git host. |
| **Not needed when** | One person with a local folder, vault or cloud-drive folder whose own version history is enough. |
| **Adds** | A Git repository for the workspace (local or hosted); traceable commits for every writer. |
| **Cost** | Tooling and discipline; phone-first front ends need a way to pull and push. |
| **Composes with** | Enables coordination through pull requests, agent approval of changes, CI-based evaluations and context-ops checks. |
| **Remove** | Export the current files to the chosen store; keep the history archived. |

## Contract

Attribute each change to its assignment, writer and actual host identity. Where a single integration submits several agents' patches, keep agent attribution in the change record and require an independent approver. With a host, branch protection and required reviews enforce Boundaries.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): Git gave reliable lineage across four tools and several bots; it was also the hardest part for phone-based front ends.
