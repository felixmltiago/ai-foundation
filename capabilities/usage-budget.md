# Capability: usage-budget

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | Usage limits or cost matter. |
| **Not needed when** | Unlimited or negligible usage. |
| **Adds** | A budget rule in AGENTS.md and a usage log outside version control. |
| **Cost** | Logging. |
| **Composes with** | With routines and model-routing. |
| **Remove** | Delete the rule and log. |

## Contract

Per-call or per-routine usage logged; a threshold and what is dropped above it; reviewed on a cadence.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): A shared pool with a midweek threshold kept routines within limits.
