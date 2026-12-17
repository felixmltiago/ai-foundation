# Capability: coordination

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | More than one writer (people or agents) changes the same repository. |
| **Not needed when** | One writer, including one person with one agent. |
| **Adds** | A Coordination section in AGENTS.md, or `ai/coordination.md`. |
| **Cost** | Rules to follow; occasional conflicts. |
| **Composes with** | Usually with roles; complements the repository's own contribution rules, never replaces them. |
| **Remove** | Delete the section once one writer remains. |

## Contract

Who writes what (zones), how changes outside one's zone are proposed and who applies them, branch and merge rules, how conflicts are resolved.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): Write zones plus proposals prevented most conflicts with several bots on one branch; main-only commits were flagged for review as writers grew.

## Agent approval of changes (requires version-control)

The usual shape is one person and several agents. The owner may delegate review and approval of pull requests to a reviewer agent, within limits written in Boundaries (for example: agents may merge changes to their own zones and to agent memory; changes to core memory, boundaries or connectors need the person). Enforce it with the host's controls (branch protection, required reviewers, path rules), not only with prose.
