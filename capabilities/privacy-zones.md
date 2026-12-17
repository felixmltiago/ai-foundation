# Capability: privacy-zones

| | |
| --- | --- |
| **Status** | Candidate |
| **Trigger** | More than one principal, with matters private to some of them (a couple, a team with HR matters). |
| **Not needed when** | One principal, or nothing private between principals. |
| **Adds** | `ai/private/<principal>/` folders and a rule in Boundaries. |
| **Cost** | Discipline; tools that read the whole repository must be pointed away from zones. Folder rules are policy, not encryption: very sensitive matters need separate repositories. |
| **Composes with** | Constrains connectors, memory and capture. |
| **Remove** | Move or delete private content with each principal's agreement. |

## Contract

Who may read each zone; that nothing from a zone is cited, linked or summarised elsewhere; any single, explicit bridge between zones.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): One private folder with one owner role and one bridge worked; it relies on the agent obeying the rule.
