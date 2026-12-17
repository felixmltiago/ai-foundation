# Evidence

What instances taught. One row per instantiation, no data, no names: context type, what was chosen, what happened. This log is how the foundation earns or loses capabilities.

## Instantiations

| Date | Context type | Mode | Capabilities adopted | Rejected | Time to first useful answer | Files generated | Leakage into foundation | Outcome |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12 | Personal assistant, one owner, many life areas (reference implementation, built before the foundation) | Greenfield | roles, hierarchy, memory (core + agent), skills, routines, connectors, capture, coordination, privacy-zones, lifecycle, feedback-loop, usage-budget, interfaces, context-tiering, model-routing, operations, enrichment, context-ops (discovery and a bridge also existed, now dropped or deferred) | evaluations | Days (hand-built) | Many | Source of the first draft; challenged in ARCHITECTURE.md section 8 | Live |

## Reference implementation: what it proved and what it did not

Proved, in daily use:

- Plain-text files in one repository can serve as shared context across four vendors and several products without rewriting instructions.
- Thin adapters per platform avoided drift; instructions written inside products drifted.
- Capture without forms was decisive for a non-technical user.
- One-tap feedback produced usable signal; literal reading of requests was the most frequent failure.
- Keeping only deciding fields from connectors kept the repository small.

Not proved, or overhead:

- The interface-to-model router: built, not validated end to end.
- Model choice per role: assigned by judgement, not by evaluation.
- Company hierarchy and role lifecycle: fit one owner's style; cost was coherence work across many files.
- Fine-grained autonomy levels: three states (alone, ask first, never) covered every real case.
- Outcome measures: defined, not yet measured over a full cycle.

## Next instantiations planned

| Context type | Mode | Purpose |
| --- | --- | --- |
| Existing documentation repository of a data team | Existing | First real test of the bootstrap on someone else's repository, with an organisation's tools |
| Corporate data engineering team | Existing or greenfield | Multi-writer, policy-constrained |
| Shared system for two people | Greenfield | Two principals, privacy zones |
| Very specific search for a home | Greenfield, mission project | Routines, scoring against criteria, archived at the end |
| Personal assistant for another person | Greenfield, personal assistant | The bootstrap used by someone who did not build the foundation |
