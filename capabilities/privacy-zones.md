# Capability: privacy-zones

| | |
| --- | --- |
| **Status** | Candidate |
| **Trigger** | More than one principal, with matters private to some of them (a couple, a team with HR matters). |
| **Not needed when** | One principal, or nothing private between principals. |
| **Adds** | `ai/private/<principal>/` folders and a rule in Boundaries. |
| **Cost** | Discipline; tools that read the whole repository must be pointed away from zones. Require enforceable read and write isolation. When unavailable, use separate instances or leave the private source disconnected. |
| **Composes with** | Constrains connectors, memory and capture. |
| **Remove** | Move or delete private content with each principal's agreement. |

## Contract

Specify who can read and write each zone. Never cite, link or summarise a private record outside its zone. Test access through every interface and delegated identity. Fail closed if access cannot be isolated.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): One private folder with one owner role and one bridge worked; it relies on the agent obeying the rule.
