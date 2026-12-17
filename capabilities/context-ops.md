# Capability: context-ops

| | |
| --- | --- |
| **Status** | Candidate |
| **Trigger** | The context store grows, several agents or people write to it, or derived summaries must stay true to their sources: data-engineering discipline applied to context. |
| **Not needed when** | A small context with one writer. |
| **Adds** | A Context operations section in AGENTS.md and optional checks in CI or a script. |
| **Cost** | Setting up checks; rules to follow. |
| **Composes with** | Underpins memory, context-tiering, coordination and operations. |
| **Remove** | Drop the checks; keep 'one source per fact' as a habit. |

## Contract

Layers: raw (inbox, captures) → core (curated, one source per fact) → derived (summaries regenerated from sources, marked as derived). Contracts: required fields per file type. Lineage: every change attributed to its writer and tool. Incremental reads from a watermark. Retention: archive by default, delete only with an owner's yes. Quality checks: broken links, size caps on the always-read tier, stale files, duplicated facts.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): One source per fact, regenerated derived summaries, size caps and archive-by-default kept a multi-writer repository coherent; broken links and stale derived files were the usual failures.
