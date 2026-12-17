# Capability: evaluations

| | |
| --- | --- |
| **Status** | Established |
| **Trigger** | Errors are costly, outputs are reused or acted on, or models and tools change and quality must be protected. |
| **Not needed when** | Low-stakes, easily checked outputs where the user's judgement on real requests is enough. |
| **Adds** | `ai/evals/` with cases and a short README on how to run them. |
| **Cost** | Writing and maintaining cases; running them. |
| **Composes with** | Gates model-routing changes; can test skills and workflows. |
| **Remove** | Archive the cases; remove the gate from the architecture record. |

## Contract

The trigger's evidence is the **cost of error**, not the existence of cases: when errors are costly and no cases exist yet, adopt and make writing the first cases the first task. Evaluations gate changes (models, tools, prompts); per-answer rules such as "always cite" are enforced by a skill's checks or by Boundaries, and that limit is stated.


Each case: input, context needed, expected properties (not exact text unless it must be exact), how to judge (rule, script, or human), owner. Run before adopting a new model, tool or major prompt change.

## Evidence

From the reference implementation (see [EVIDENCE.md](../EVIDENCE.md)): The reference build judged new models on three real requests by the owner: cheap, informal, not reproducible. Stronger evaluation is an open gap.
