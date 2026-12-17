# Capability catalogue

Optional, independent, removable. The bootstrap adopts one only when its trigger is true. There are no levels: any subset is valid.

| Capability | Trigger |
| --- | --- |
| [roles](roles.md) | Distinct responsibilities need different context, permissions or voice (for example a reviewer that must not also write the code). |
| [memory](memory.md) | Learnings from interaction (preferences, decisions and their reasons, what failed) must persist across sessions and are not already captured in the repository's own docs or history. |
| [skills](skills.md) | The same procedure is performed three or more times, and doing it the same way matters. |
| [workflows](workflows.md) | Multi-step work with handoffs between people or roles, or approval gates (review, release, incident). |
| [evaluations](evaluations.md) | Errors are costly, outputs are reused or acted on, or models and tools change and quality must be protected. |
| [model-routing](model-routing.md) | Different tasks are served measurably better or cheaper by different models or providers, or usage limits or policy require spreading load. |
| [routines](routines.md) | Work must happen without being asked: a daily summary, a check on a schedule, a reaction to an event. |
| [connectors](connectors.md) | The mission needs data from, or actions in, external systems (email, calendar, drive, warehouse, CI, APIs). |
| [capture](capture.md) | Users give information conversationally (notes, decisions, photos of documents) that must land in the right files without them filling anything in. |
| [coordination](coordination.md) | More than one writer (people or agents) changes the same repository. |
| [privacy-zones](privacy-zones.md) | More than one principal, with matters private to some of them (a couple, a team with HR matters). |
| [hierarchy](hierarchy.md) | Many roles need aggregation, escalation, or a single voice towards the user. |
| [lifecycle](lifecycle.md) | Roles are added, merged and retired often enough to need a process. |
| [feedback-loop](feedback-loop.md) | Users react to outputs and those reactions must shape future behaviour. |
| [usage-budget](usage-budget.md) | Usage limits or cost matter. |
| [interfaces](interfaces.md) | Users work outside the repository's tools: phone, chat apps, voice, or a local agent server. |
| [context-tiering](context-tiering.md) | The context is too large to load whole on every request. |

Admission rule: a new capability enters this catalogue only after two instances in different domains needed it.
