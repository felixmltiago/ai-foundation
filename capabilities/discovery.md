# Capability: discovery

| | |
| --- | --- |
| **Trigger** | The mission benefits from new information the principal is not looking for: releases, opportunities, events, research. |
| **Not needed when** | The work is self-contained or the principal already follows the sources. |
| **Adds** | `ai/discovery.md`: sources, relevance rules, a cap per digest, where findings go. |
| **Cost** | Usage; noise. |
| **Composes with** | Uses connectors and routines. |
| **Remove** | Delete the file and any routine. |

## Contract

Findings are filtered against the mission and the core context, capped (for example two per digest), each with why it matters; lasting learnings go to the core context through the normal approval.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): A capped radar (at most two items per briefing) was read; uncapped lists were ignored.
