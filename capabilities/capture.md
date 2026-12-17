# Capability: capture

| | |
| --- | --- |
| **Status** | Candidate |
| **Trigger** | Users give information conversationally (notes, decisions, photos of documents) that must land in the right files without them filling anything in. |
| **Not needed when** | Users only write directly in the workspace and never pass information to the agent in conversation. Writing notes in a vault and also talking to the agent still triggers it. |
| **Adds** | `ai/inbox/` and a rule in AGENTS.md for how captures are triaged. |
| **Cost** | Triage effort; an inbox nobody empties. |
| **Composes with** | Works with memory, connectors and routines. |
| **Remove** | Process the remaining items; delete the folder and rule. |

## Contract

Captures keep the user's own words for what matters, are triaged into their destination, and are archived after processing.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): 'Never fill in a table' was decisive for adoption by a non-technical user.
