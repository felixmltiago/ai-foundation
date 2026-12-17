# Capability: connectors

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | The mission needs data from, or actions in, external systems (email, calendar, drive, warehouse, CI, APIs). |
| **Not needed when** | Everything needed is in the repository or supplied by the user. |
| **Adds** | `ai/connectors.md`: one row per connection when new configuration is needed. |
| **Cost** | Credentials, attack surface, prompt injection. |
| **Composes with** | Feeds routines and capture; bounded by Boundaries and privacy-zones. |
| **Remove** | Revoke access at the system first, then delete the row. |

## Contract

System, purpose, permissions split into read, draft and act (act defaults to ask first), where credentials live (never in files), what data may be stored back in the repo (deciding fields only).

For a Git host, distinguish native integrations, local Git and API clients using the [access guide](../adapters/git-access.md). A local checkout alone needs no connector. Record existing integrations in Setup without duplicating files. If tools or agents have different rights, record them separately. Verify the actual host identity before relying on independent approval.

For a consequential action, confirm that policy permits it, that the authorised person approved the exact change where required and that the acting identity has the necessary permission. Recheck the target before acting. Record the actual outcome. Approval on a read-only connection produces a handoff, never a success claim. Check for an existing result before retrying.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): Calendar, email and drive read-first with send on approval worked; keeping only deciding fields in the repo kept it small.
