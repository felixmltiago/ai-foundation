# Capability: context-tiering

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | The context is too large to load whole on every request. |
| **Not needed when** | AGENTS.md and the files it links fit comfortably in one request. |
| **Adds** | Tiers in the context map: always (read every time), when relevant, search only. |
| **Cost** | Rules about what to read; risk of missing context. |
| **Composes with** | With memory and roles. |
| **Remove** | Drop the tier column. |

## Contract

Each context-map row gets a tier; agents read only the 'always' tier plus what the request needs; incremental reading from a watermark is optional.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): Hot, warm and cold tiers plus size caps on the hot layer kept per-request reading small.
