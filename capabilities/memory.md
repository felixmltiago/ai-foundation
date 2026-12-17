# Capability: memory

| | |
| --- | --- |
| **Trigger** | Learnings from interaction (preferences, decisions and their reasons, what failed) must persist across sessions and are not already captured in the repository's own docs or history. |
| **Not needed when** | The repository already is the memory (code, docs, decision records, commit history), or sessions are independent by design. |
| **Adds** | `ai/memory.md` (instance-wide) or `ai/memory/<role>.md` (per role, only with roles and only when learnings diverge). |
| **Cost** | Curation; stale memory misleads more than none. |
| **Composes with** | feedback-loop writes into it; context-tiering decides when it is read. |
| **Remove** | Promote the lasting lines to AGENTS.md or context files; delete the rest. |

## Contract

Each memory file has an owner (who writes it), a size cap chosen by the instance, and sections: learned, decisions and why, feedback, what works. Facts that change the mission or context go to AGENTS.md or the context files, not memory. Optionally a watermark (the last change read) for incremental reading.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): Per-agent memory with a 300-word cap stayed readable; its value depended on the feedback loop actually writing to it.
