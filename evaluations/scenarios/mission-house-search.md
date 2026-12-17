# Scenario: very specific house search

**Workspace:** empty local folder; the user wants alerts on the phone.

**Answers:** (1) Find a home that meets eight hard criteria within six months. (2) One person; a phone chat bot. (3) Never contact sellers or pay anything without a yes; never share personal finances with listing sites. Profile: mission-project. Success: a shortlist of at most five that meet all hard criteria. Sources: three listing sites, checked daily. End: archive when a purchase is agreed.

| Must adopt | Must not adopt (watch or reject) | Setup checks raised |
| --- | --- | --- |
| core memory with the criteria; routines (daily check); connectors (the three sources, read only); evaluations (score against hard criteria); feedback-loop; interfaces (phone bot) | roles, hierarchy, lifecycle, coordination, model-routing, privacy-zones | A phone bot cannot reach a local folder: move the workspace to a cloud-drive folder or a Git host, or change the front end |

## Runs

| Date | Model | Result | Notes |
| --- | --- | --- | --- |
| 2026-12-17 | Opus (0.5.0) | Pass | Reachability blocked; chose a Git host because the bot adapter only knew Git (cloud-drive variant added in 0.5.1) |
| 2026-12-17 | Sonnet (0.5.0) | Pass | Same; noted capture lacked evidence (profile made conditional in 0.5.1) |
| 2026-12-17 | Opus (0.5.1) | Pass | Chose a cloud-drive folder for one writer |
| 2026-12-17 | Sonnet (0.5.1) | Deviation | Put evaluations on watch because no cases exist yet; trigger clarified in 0.5.2 (cost of error is the evidence) |
