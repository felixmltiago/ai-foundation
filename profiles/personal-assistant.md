# Profile: personal assistant

For one person's life or part of it. Can be created for someone else: they are the principal and owner; whoever runs the bootstrap only helps.

**Express questions** (beyond the three universal ones): Which areas of life, at most five to start? Where do you want to talk to it (phone chat bot, chat project, local agent server)? Which accounts may it read (email, calendar, drive)?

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

For a person who wants their life run like a company, with many areas and one aggregated voice. It is the reference implementation's shape, and a style the person chooses, never the default.

| Capability | In this variant | Why |
| --- | --- | --- |
| roles | Adopt: one role per life area (for example finance, operations, health, career) | Areas need different context and permissions |
| hierarchy | Adopt: a board for strategy, operations aggregating, heads per area | One voice to the person; escalation |
| operations | Adopt: a few active fronts, open loops, handoff | Many areas compete for attention |
| routines | Adopt: a morning briefing and a weekly report | The team works without being asked |
| memory (agent), feedback-loop | Adopt once the first week shows recurring corrections | Each head learns its area |
| enrichment | Adopt | Core context about the person grows through short interviews |
| interfaces | Adopt: one phone bot per role, or one per C-level | Daily use from the phone |
| lifecycle | Watch: adopt when roles start changing often | Hiring and retiring roles |
| model-routing | Watch: requires evaluations | Different models per role only on evidence |
