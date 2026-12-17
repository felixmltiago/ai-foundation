# Capability catalogue

Optional, independent, removable. The bootstrap adopts one only when its trigger is true, or puts it on watch with the observable that would flip it. There are no levels: any subset is valid.

*Established*: a widely used practice outside this project. *Candidate*: it originated in the reference implementation and becomes established only when an instance in a different domain needs it.

| Capability | Status | Trigger |
| --- | --- | --- |
| [capture](capture.md) | Candidate | Users give information conversationally (notes, decisions, photos of documents) that must land in the right files without them filling anything in. |
| [connectors](connectors.md) | Established | The mission needs data from, or actions in, external systems (email, calendar, drive, warehouse, CI, APIs). |
| [context-ops](context-ops.md) | Candidate | The context store grows, several agents or people write to it, or derived summaries must stay true to their sources: data-engineering discipline applied to context. |
| [context-tiering](context-tiering.md) | Established | The context is too large to load whole on every request. |
| [coordination](coordination.md) | Established | More than one writer (people or agents) changes the same repository. |
| [enrichment](enrichment.md) | Candidate | The core context about the principal or domain has gaps that limit answers, and the principal will not write documentation but will answer questions. |
| [evaluations](evaluations.md) | Established | Errors are costly, outputs are reused or acted on, or models and tools change and quality must be protected. |
| [feedback-loop](feedback-loop.md) | Candidate | Users react to outputs and those reactions must shape future behaviour. |
| [hierarchy](hierarchy.md) | Candidate | Many roles need aggregation, escalation, or a single voice towards the user. |
| [interfaces](interfaces.md) | Established | Users work outside the repository's tools: phone, chat apps, voice, or a local agent server. |
| [lifecycle](lifecycle.md) | Candidate | Roles are added, merged and retired often enough to need a process. |
| [memory](memory.md) | Established | Learnings from interaction (preferences, decisions and their reasons, what failed) must persist across sessions and are not already captured in the repository's own docs or history. |
| [model-routing](model-routing.md) | Established | Different tasks are served measurably better or cheaper by different models or providers, or usage limits or policy require spreading load. |
| [operations](operations.md) | Candidate | The principal has more open matters than they can act on and nothing may be forgotten, or work spans sessions, tools or people and must resume without re-reading everything. |
| [privacy-zones](privacy-zones.md) | Candidate | More than one principal, with matters private to some of them (a couple, a team with HR matters). |
| [roles](roles.md) | Established | Distinct responsibilities need different context, permissions or voice (for example a reviewer that must not also write the code). |
| [routines](routines.md) | Established | Work must happen without being asked: a daily summary, a check on a schedule, a reaction to an event. |
| [skills](skills.md) | Established | The same procedure is performed three or more times, and doing it the same way matters. |
| [usage-budget](usage-budget.md) | Established | Usage limits or cost matter. |
| [version-control](version-control.md) | Established | Several writers, review before changes land (pull requests), CI checks, or a precise history of who changed what. |
| [workflows](workflows.md) | Established | Multi-step work with handoffs between people or roles, or approval gates (review, release, incident). |

Admission rule: a new capability enters as a candidate; it becomes established after an instance in a different domain needs it. A capability that no instance adopts for a year is retired.
