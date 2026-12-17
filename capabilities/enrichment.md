# Capability: enrichment

| | |
| --- | --- |
| **Status** | Candidate |
| **Trigger** | The core context about the principal or domain has gaps that limit answers, and the principal will not write documentation but will answer questions. |
| **Not needed when** | The domain is fully documented, or the principals prefer to write it themselves. |
| **Adds** | A gaps section in `ai/context.md` (or the core memory) and the skill `ai/skills/enrich/SKILL.md`. |
| **Cost** | The principal's time; risk of asking too much. |
| **Composes with** | Writes core memory; pairs with feedback-loop and routines (suggested at reviews). |
| **Remove** | Delete the gaps section and the skill. |

## Contract

Agents note a gap when an answer was weaker for lack of context; the system proposes a short interview (three to seven questions, one at a time) at a suitable moment; answers are written in the principal's words into the core context after confirmation; gap analysis compares where the principal is with where they want to be.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): Incremental interviews built the core profile faster than any form; 'work from the gaps' produced the most valued suggestions.
