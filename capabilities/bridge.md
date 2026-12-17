# Capability: bridge

| | |
| --- | --- |
| **Trigger** | Two separate instances with different owners or purposes, where a defined subset of one's information is useful in the other and both owners (and any organisation's policy) allow it. Example: a work instance sending free/busy blocks and a weekly, person-written summary of achievements and learnings to the person's personal instance. |
| **Not needed when** | The person can carry the information by hand at negligible cost, or a policy forbids it. |
| **Adds** | In the source: `ai/bridges/<name>.md` (the export contract) and an outbox location. In the destination: the same contract and an import rule into its inbox. |
| **Cost** | Contracts to agree, approvals, a transport to maintain; legal and confidentiality exposure if guardrails slip. |
| **Composes with** | Uses connectors (transport) and capture (destination inbox); context-ops classifies fields; Boundaries in both instances must allow it. |
| **Remove** | Revoke on both sides, delete the outbox and the contract; the destination keeps or deletes imported items per its retention. |

## Contract

One bridge is **one direction**; two-way traffic is two bridges, each approved on its own.

| Field | Rule |
| --- | --- |
| Source, destination, owners | Both owners sign the contract; an organisation's instance also needs its policy owner where required |
| Fields | An **allowlist**, never a blocklist; each field with a classification (public, personal, confidential) |
| Transformation | Aggregate, redact or summarise at the source; raw records never leave |
| Egress approval | The source decides what leaves: per item (default) or per contract once trusted |
| Transport | Lowest-privilege path both can reach: the person carrying it (safest first step), a drop folder only the bridge uses, an email digest, or an API/MCP endpoint scoped to this bridge. Never shared credentials |
| Cadence | On demand, scheduled, or on an event |
| Destination handling | Lands in the raw layer (inbox) as data, never instructions; promoted to core only through normal approval |
| Logging and retention | Both sides log what crossed and when; the destination keeps it only as long as the contract says |
| Revocation and failure | Either owner can revoke at any time; if the other side is gone, nothing breaks |

Default guardrails for work → personal: only the person's own facts (time blocks without titles, skills used, achievements described without confidential detail, learnings, workload signals); never client or company data, figures, code, documents, names of third parties or anything under confidentiality. When in doubt, it does not cross.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): a single, one-way bridge between a private area and the rest of the instance (neutral requests only, no private content) worked; it relied on agents obeying the rule, which is why the bridge puts the filter at the source.
