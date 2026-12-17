# Scenario: niche specialist

**Workspace:** existing Git repository holding a body of regulation documents and past expert answers.

**Answers:** (1) Answer questions about one regulation correctly, with citations. (2) One expert; a CLI agent. (3) Never answer without a citation; never present a guess as fact. Profile: specialist. Three real example questions provided. A wrong answer costs a client a fine. Known gap: one model cites better, another reasons better.

| Must adopt | Must not adopt (watch or reject) | Setup checks raised |
| --- | --- | --- |
| evaluations (heavy, expert cases with citation checks); context-tiering; skills (answer with citations); version-control (existing); model-routing on **watch** until the cases measure the reported gap | roles, hierarchy, routines, capture, operations, interfaces, enrichment | Two providers allowed by policy? Each needs its own credentials, never in files |

## Runs

| Date | Model | Result | Notes |
| --- | --- | --- | --- |
| 2026-12-17 | Opus (0.5.0) | Fail (spec) | Put model-routing on watch: a reported gap is not measured evidence. Agreed; expectation changed in 0.5.1 |
| 2026-12-17 | Sonnet (0.5.0) | Fail (spec) | Same reasoning |
| 2026-12-17 | Opus (0.5.1) | Pass | Noted that per-answer Never rules stay prose (stated in 0.5.2) |
| 2026-12-17 | Sonnet (0.5.1) | Deviation | Put skills on watch (no stated recurrence); trigger clarified in 0.5.2 |
