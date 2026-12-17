# Capability: roles

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | Distinct responsibilities need different context, permissions or voice (for example a reviewer that must not also write the code). |
| **Not needed when** | One responsibility, or several that share the same context and permissions: write them as sections of AGENTS.md instead. |
| **Adds** | `ai/roles/<role>.md`, one per role; a roster table in AGENTS.md with one row per agent. |
| **Cost** | Coherence across files; every role is more context to load. |
| **Composes with** | hierarchy, lifecycle and coordination build on it. memory may be scoped per agent. |
| **Remove** | Fold the role's still-useful rules into AGENTS.md. Reassign or retire every agent using that role before deleting its file and roster entries. |

## Contract

Each role file states: id, purpose, scope, what it reads, what it may change, boundaries that differ from AGENTS.md, how it is called (for example `@<id>`). AGENTS.md stays the shared base; role files only add or narrow.

Several agents can reuse the same role. Map agent id to role, tool, team if any, and permitted scope. The assignment narrows that scope further. Keep live tasks in the tracker. If all developers share instructions and permissions, a coordination roster alone is enough. An agent id does not create a separate account on the host.

A lead can use [temporary workers](../docs/operating-model.md#delegate-one-assignment) under an approved role. Check runtime support. Record the assignment, return contract and stop condition. Fall back to sequential execution if delegation is unavailable. Never fabricate an independent review.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): Fourteen roles worked for a multi-area personal assistant; overlap between roles was the main maintenance cost.
