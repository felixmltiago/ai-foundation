# Capability: routines

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | Work must happen without being asked: a daily summary, a check on a schedule, a reaction to an event. |
| **Not needed when** | The instance only acts when a user asks. |
| **Adds** | `ai/routines.md`: what runs, when, on which host, what it reads, where output goes, and when it stays silent. |
| **Cost** | Usage, noise, a host that must keep running. |
| **Composes with** | Often uses connectors and capture; usage-budget recommended. |
| **Remove** | Disable at the host first, then delete the entry. |

## Contract

Every routine names its host (a scheduler, CI, a chat product's tasks), stops early when nothing changed, and respects the Boundaries section.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): A morning briefing and weekly report were the most-used outputs; routines with nothing new to say were noise.
