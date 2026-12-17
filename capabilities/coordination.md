# Capability: coordination

| | |
| --- | --- |
| **Trigger** | More than one writer (people or agents) changes the same repository. |
| **Not needed when** | One writer. |
| **Adds** | A Coordination section in AGENTS.md, or `ai/coordination.md`. |
| **Cost** | Rules to follow; occasional conflicts. |
| **Composes with** | Usually with roles; complements the repository's own contribution rules, never replaces them. |
| **Remove** | Delete the section once one writer remains. |

## Contract

Who writes what (zones), how changes outside one's zone are proposed and who applies them, branch and merge rules, how conflicts are resolved.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): Write zones plus proposals prevented most conflicts with several bots on one branch; main-only commits were flagged for review as writers grew.
