# Capability: continuity

| | |
| --- | --- |
| **Trigger** | Work spans sessions, tools or people, and the next session must pick up where the last stopped without re-reading everything. |
| **Not needed when** | Every request is self-contained. |
| **Adds** | `ai/handoff.md`: a short, overwritten state note (last result, waiting on whom, next step, pending decisions). |
| **Cost** | Discipline at the end of each session. |
| **Composes with** | Read first by every session; pairs with focus and memory. |
| **Remove** | Delete the note and the rule. |

## Contract

Overwritten at the end of any session that leaves work to resume; a size cap (for example 300 words); history lives in version control or the store's own history, never in the note.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): A handoff note under 300 words let four different tools continue the same work; it drifted only when sessions skipped the update.
