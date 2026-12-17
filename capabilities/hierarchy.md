# Capability: hierarchy

| | |
| --- | --- |
| **Status** | Candidate |
| **Trigger** | Many roles need aggregation, escalation, or a single voice towards the user. |
| **Not needed when** | Few roles, or users happy to address roles directly. |
| **Adds** | A structure section in AGENTS.md: who reports to whom, who aggregates, escalation path. |
| **Cost** | Latency, overhead, more context per request. |
| **Composes with** | Requires roles; often with lifecycle and routines. |
| **Remove** | Flatten: roles answer the user directly; delete the section. |

## Contract

Each role names its escalation target; one role may aggregate for the user; the hierarchy never overrides Boundaries.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): A company structure suited one owner's way of working; it is a style, not a requirement.
