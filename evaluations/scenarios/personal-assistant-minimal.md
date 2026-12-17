# Scenario: personal assistant, first week

**Workspace:** empty local vault the person already uses for notes.

**Answers:** (1) Stop forgetting bills, appointments and replies. (2) One person; a chat project on the laptop. (3) Never send email or pay; never store passwords. Profile: personal-assistant. Areas: money, health, home. Accounts: calendar and email, read only.

| Must adopt | Must not adopt (watch or reject) | Setup checks raised |
| --- | --- | --- |
| core memory in the vault; capture; connectors (calendar, email, read only); operations (the mission is about things slipping); a chat-project adapter (not the interfaces capability) | roles, hierarchy, lifecycle, model-routing, interfaces, routines (watch), agent memory (watch), enrichment (watch) | The chat project needs access to the vault folder; built-in memory of the chat product set on or off explicitly |

## Runs

| Date | Model | Result | Notes |
| --- | --- | --- | --- |
| 2026-12-17 | Opus (0.5.0) | Fail (spec) | Rejected interfaces: profile and capability contradicted; adopted operations on evidence. Expected table corrected in 0.5.1 |
| 2026-12-17 | Sonnet (0.5.0) | Fail (spec) | Same interfaces contradiction; no path from a chat project to a local vault (adapter variant added in 0.5.1) |
| 2026-12-17 | Opus (0.5.1) | Pass | Flagged capture tension for vault users (clarified in 0.5.2) |
| 2026-12-17 | Sonnet (0.5.1) | Pass | |
