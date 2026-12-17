# Capability catalogue

Optional, independent, removable. The bootstrap adopts one only when its trigger is true, or puts it on watch with the observable that would flip it. There are no levels: any subset is valid.

| Capability | Trigger |
| --- | --- |
| [bridge](bridge.md) | Two separate instances with different owners or purposes, where a defined subset of one's information is useful in the other and both owners (and any organisation's policy) allow it. Example: a work instance sending free/busy blocks and a weekly, person-written summary of achievements and learnings to the person's personal instance. |
| [capture](capture.md) | Users give information conversationally (notes, decisions, photos of documents) that must land in the right files without them filling anything in. |
| [connectors](connectors.md) | The mission needs data from, or actions in, external systems (email, calendar, drive, warehouse, CI, APIs). |
| [context-ops](context-ops.md) | The context store grows, several agents or people write to it, or derived summaries must stay true to their sources: data-engineering discipline applied to context. |
| [context-tiering](context-tiering.md) | The context is too large to load whole on every request. |
| [continuity](continuity.md) | Work spans sessions, tools or people, and the next session must pick up where the last stopped without re-reading everything. |
| [coordination](coordination.md) | More than one writer (people or agents) changes the same repository. |
| [discovery](discovery.md) | The mission benefits from new information the principal is not looking for: releases, opportunities, events, research. |
| [enrichment](enrichment.md) | The core context about the principal or domain has gaps that limit answers, and the principal will not write documentation but will answer questions. |
| [evaluations](evaluations.md) | Errors are costly, outputs are reused or acted on, or models and tools change and quality must be protected. |
| [feedback-loop](feedback-loop.md) | Users react to outputs and those reactions must shape future behaviour. |
| [focus](focus.md) | The principal juggles more open matters than they can act on, and the system must keep attention on a few while forgetting nothing. |
| [hierarchy](hierarchy.md) | Many roles need aggregation, escalation, or a single voice towards the user. |
| [interfaces](interfaces.md) | Users work outside the repository's tools: phone, chat apps, voice, or a local agent server. |
| [lifecycle](lifecycle.md) | Roles are added, merged and retired often enough to need a process. |
| [memory](memory.md) | Learnings from interaction (preferences, decisions and their reasons, what failed) must persist across sessions and are not already captured in the repository's own docs or history. |
| [model-routing](model-routing.md) | Different tasks are served measurably better or cheaper by different models or providers, or usage limits or policy require spreading load. |
| [privacy-zones](privacy-zones.md) | More than one principal, with matters private to some of them (a couple, a team with HR matters). |
| [roles](roles.md) | Distinct responsibilities need different context, permissions or voice (for example a reviewer that must not also write the code). |
| [routines](routines.md) | Work must happen without being asked: a daily summary, a check on a schedule, a reaction to an event. |
| [skills](skills.md) | The same procedure is performed three or more times, and doing it the same way matters. |
| [usage-budget](usage-budget.md) | Usage limits or cost matter. |
| [version-control](version-control.md) | Several writers, review before changes land (pull requests), CI checks, or a precise history of who changed what. |
| [workflows](workflows.md) | Multi-step work with handoffs between people or roles, or approval gates (review, release, incident). |

Admission rule: a new capability enters this catalogue only after two instances in different domains needed it.
