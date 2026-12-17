# Scenario: niche specialist

**Workspace:** existing Git repository holding a body of regulation documents and past expert answers.

**Answers:** (1) Answer questions about one regulation correctly, with citations. (2) One expert; a CLI agent. (3) Never answer without a citation; never present a guess as fact. Profile: specialist. Three real example questions provided. A wrong answer costs a client a fine. Known gap: one model cites better, another reasons better.

| Must adopt | Must not adopt (watch or reject) | Setup checks raised |
| --- | --- | --- |
| evaluations (heavy, expert cases with citation checks); context-tiering; model-routing (together with evaluations); skills (recurring analyses) | roles, hierarchy, routines, capture, operations, interfaces, enrichment | Two providers allowed by policy? Each needs its own credentials, never in files |

## Runs

| Date | Model | Result | Notes |
| --- | --- | --- | --- |
