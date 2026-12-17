# Profile: personal assistant

For one person's life or part of it. Can be created for someone else: they are the principal and owner; whoever runs the bootstrap only helps.

**Express questions** (beyond the three universal ones): Which areas need help first? Which accounts may it read, and which details must stay private even from other agents? What should reach you in one briefing, and when?

| Capability | Default | Why |
| --- | --- | --- |
| core memory | Adopt (part of the minimal foundation) | Who the person is and what they want |
| capture | Adopt | They will not fill in forms |
| connectors | Adopt only the accounts named; read and draft, act asks first | Least privilege |
| interfaces | Adopt for a phone bot, voice or local agent server; an IDE, CLI or chat project gets only an adapter | Where they already talk |
| roles | Watch: adopt when one assistant's context gets crowded or areas need different permissions | Start with one assistant |
| enrichment | Watch: adopt when answers show missing context | Interviews on demand, not upfront |
| operations | Adopt if the mission is about things slipping (bills, replies, appointments); otherwise watch | Evidence decides |
| memory (agent), feedback-loop | Watch: adopt when the same correction recurs | Recurrence shows only after use |
| routines | Watch: a morning summary is the usual first | |
| everything else | Reject | Add on evidence |

Style (company, coach, single assistant) is the person's choice and lives in AGENTS.md, not in the foundation.

## Variant: company style (super personal assistant)

### Life OS

Choose the smallest arrangement that solves the current problem. These examples keep one conversation even when the team grows.

| Size | Who works | Evidence to justify it |
| --- | --- | --- |
| 1 | One assistant checks authorised tasks and calendar entries. | The principal needs reminders and a daily plan. |
| 5 | A chief of staff consolidates finance, health, home and career specialists. | Different access boundaries or distinct expertise matter. |
| 14 | The chief of staff, a strategy adviser, four area leads and two specialists per area. | Recurring work within each area needs a further split and a weekly strategy review. |

For example, pair bills with budgeting, appointments with routines, deliveries with maintenance, and meetings with deadlines. Only call the workers needed for each request. The chief of staff receives permitted summaries, such as a busy interval instead of a private record. The strategy adviser reviews priorities on the agreed cadence. The principal owns core preferences and consequential decisions.

Trace a [travel briefing](../docs/operating-model.md#trace-one-request) during setup. If workers cannot be isolated, retain a single assistant with the allowed sources or separate private workspaces. Confirm every new connection with the principal.

| Capability | In this variant | Why |
| --- | --- | --- |
| roles | Adopt: one role per life area (for example finance, operations, health, career) | Areas need different context and permissions |
| hierarchy | Adopt when aggregation is needed: chief of staff, optional strategy adviser and area leads | One voice to the person; escalation |
| operations | Adopt: a few active fronts, open loops, handoff | Many areas compete for attention |
| routines | Adopt for an agreed schedule with a supported scheduler | The team works without being asked |
| memory (agent), feedback-loop | Adopt once the first week shows recurring corrections | Each head learns its area |
| enrichment | Adopt | Core context about the person grows through short interviews |
| interfaces | Adopt for a verified bot or local server. One interface may serve the whole team. A regular chat project needs only an adapter. | Daily use from the phone |
| lifecycle | Watch: adopt when roles start changing often | Hiring and retiring roles |
| model-routing | Watch: requires evaluations | Different models per role only on evidence |
