# Capability: memory

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | Learnings from interaction (preferences, decisions and their reasons, what failed) must persist across sessions and are not already captured in the repository's own docs or history. |
| **Not needed when** | The repository already is the memory (code, docs, decision records, commit history), or sessions are independent by design. |
| **Adds** | Agent memory: `ai/memory/<agent-id>.md` per agent (when learnings diverge, keep existing paths for single-agent roles) or one `ai/memory.md`. Core memory (what every agent must know) is the context the minimal foundation already maps; this capability adds what agents learn. |
| **Cost** | Curation; stale memory misleads more than none. |
| **Composes with** | feedback-loop writes into it; context-tiering decides when it is read. |
| **Remove** | Promote the lasting lines to AGENTS.md or context files; delete the rest. |

## Contract

Two durable scopes:

- **Core memory**: the instance's shared, curated knowledge (for a person: who they are, goals, preferences; for a team: architecture, conventions, decisions). Part of the minimal foundation through the context map. Changes are approved by an owner.
- **Agent memory**: what one agent learned from its work. Owned and written by that agent only.

**One source of truth per fact.** Name the owner, readers, writers and freshness check in the context map. A source can be an operational system. Its records keep their own access controls. Every instance needs a source map even if it has no agent memory.

| Other context | Rule |
| --- | --- |
| Operational state | Read current events, tasks, bookings and code at the source. Confirm the revision before a write and verify the outcome afterwards. |
| Working context | Supply a temporary worker with the minimum facts. Return evidence, discard temporary data according to policy and keep no permanent notes by default. |
| Derived views | Timestamp summaries and link back to permitted sources. Rebuild stale views. Report missing evidence or conflicting authorities to the owner. |

A lesson becomes shared policy only through an owner-approved change to the authoritative record. On switching clients, recheck the record before resuming or repeating an action.

Stores, chosen per instance and recorded in the Architecture record: the repository (default), a local Markdown vault such as Obsidian (point the context map at the vault path; sync with the vault's own mechanism or Git), or another store through an adapter (an MCP server or API). Whatever the store, files stay plain and portable, and the tool's own built-in memory is a cache.

Each memory file has an owner (who writes it), a size cap chosen by the instance, and sections: learned, decisions and why, feedback, what works. Facts that change the mission or context go to AGENTS.md or the context files, not memory. Optionally a watermark (the last change read) for incremental reading.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): Per-agent memory with a 300-word cap stayed readable; its value depended on the feedback loop actually writing to it.
