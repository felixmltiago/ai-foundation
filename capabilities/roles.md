# Capability: roles

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | Distinct responsibilities need different context, permissions or voice (for example a reviewer that must not also write the code). |
| **Not needed when** | One responsibility, or several that share the same context and permissions: write them as sections of AGENTS.md instead. |
| **Adds** | `ai/roles/<role>.md`, one per role; a roster table in AGENTS.md. |
| **Cost** | Coherence across files; every role is more context to load. |
| **Composes with** | hierarchy, lifecycle and coordination build on it. memory may be scoped per role. |
| **Remove** | Fold the role's still-useful rules into AGENTS.md; delete the file and the roster row. |

## Contract

Each role file states: id, purpose, scope, what it reads, what it may change, boundaries that differ from AGENTS.md, how it is called (for example `@<id>`). AGENTS.md stays the shared base; role files only add or narrow.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): Fourteen roles worked for a multi-area personal assistant; overlap between roles was the main maintenance cost.
