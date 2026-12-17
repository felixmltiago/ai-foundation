# Capability: connectors

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | The mission needs data from, or actions in, external systems (email, calendar, drive, warehouse, CI, APIs). |
| **Not needed when** | Everything needed is in the repository or supplied by the user. |
| **Adds** | `ai/connectors.md`: one row per system. |
| **Cost** | Credentials, attack surface, prompt injection. |
| **Composes with** | Feeds routines and capture; bounded by Boundaries and privacy-zones. |
| **Remove** | Revoke access at the system first, then delete the row. |

## Contract

System, purpose, permissions split into read, draft and act (act defaults to ask first), where credentials live (never in files), what data may be stored back in the repo (deciding fields only).

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): Calendar, email and drive read-first with send on approval worked; keeping only deciding fields in the repo kept it small.
