# Capability: interfaces

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | Users work outside the repository's tools: phone, chat apps, voice, or a local agent server. |
| **Not needed when** | Users work in an IDE, a CLI or a chat project: those get only an adapter. Adopt for phone bots, voice, local agent servers and self-hosted agents, which need their own configuration. |
| **Adds** | `ai/interfaces.md` and the adapter for each product (see [adapters](../adapters/): chat bots such as Grok Bot, local agent servers such as OpenBot or Hermes Agent, chat projects, IDE and CLI agents). |
| **Cost** | A product per user to configure and pay for; drift between product settings and files. |
| **Composes with** | Often with routines, capture, model-routing. |
| **Remove** | Delete the product's configuration, then the entry. |

## Contract

Each interface is a thin pointer to AGENTS.md (and a role file if any); behaviour is never defined inside the product; what the interface may do alone versus hand to a stronger model is stated.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): Chat bots on the phone made the system usable daily; keeping their instructions as pointers avoided drift.
