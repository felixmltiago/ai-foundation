# Capability: model-routing

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | Different tasks are served measurably better or cheaper by different models or providers, or usage limits or policy require spreading load. |
| **Not needed when** | One tool and one model meet every need, or policy allows a single vendor. |
| **Adds** | `ai/runtime.md` (a table: task or role, provider, model, fallback) and a small runner script if calls are automated. |
| **Cost** | Accounts, a script, more failure modes, inconsistent behaviour between models. |
| **Composes with** | Requires evaluations: no row changes without passing cases. usage-budget for cost. |
| **Remove** | Keep the default model; delete the table and script. |

## Contract

A reported quality gap with no evaluation cases yet is a **watch**, with the observable "cases show one model wins for a task type"; adopt when the cases measure it.


One table is the only place that names models. Changing a model is one row. A fallback is defined. Each call is logged if usage-budget is adopted.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): A role-to-model table and router script were built in the reference build but not yet validated end to end.
