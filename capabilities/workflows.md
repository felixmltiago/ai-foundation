# Capability: workflows

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | Multi-step work with handoffs between people or roles, or approval gates (review, release, incident). |
| **Not needed when** | A single step, or a sequence one agent does alone: a skill is enough. |
| **Adds** | `ai/workflows/<workflow>.md`. |
| **Cost** | Rigidity; workflows outlive the process they describe. |
| **Composes with** | Uses skills and roles; gates follow the Boundaries section. |
| **Remove** | Delete the file; keep any gate that still matters as a Boundary. |

## Contract

Trigger, steps with an owner each, approval gates (who, what evidence), done criteria, what happens on failure.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): Fixed daily and weekly sequences worked when each step had one owner.
