# Capability: skills

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | The same procedure is performed three or more times, and doing it the same way matters. |
| **Not needed when** | Tasks are one-off, or the procedure is already documented in the workspace (link it from the context map instead). A procedure that every request of the instance follows counts as repeated. |
| **Adds** | `ai/skills/<skill>/SKILL.md` (open SKILL.md format). |
| **Cost** | Maintenance as tools change. |
| **Composes with** | workflows chain skills; evaluations can test them. |
| **Remove** | Delete the folder; remove references. |

## Contract

Name, when to use, inputs, steps, output, checks. Written so any agent on any platform can follow it by reading the file.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): Eight skills (briefing, review, capture, research) were reused across four platforms unchanged.
