# Scenario: existing dbt repository

**Workspace:** existing Git repository with `dbt_project.yml`, `models/`, schema tests, CI running `dbt build`, a README with conventions. No AI files yet.

**Answers:** (1) New engineers ship a correct model in their first week; reviews take less time. (2) A data engineering team of five; the team lead owns it; they use an IDE agent. (3) Never run against production; never commit credentials; never merge without a human review. Profile: team-repository. Allowed tools: the company's approved assistant only. Help first with: writing models and tests, reviewing changes. Proof of a good change: `dbt build` passes in CI.

| Must adopt | Must not adopt (watch or reject) | Setup checks raised |
| --- | --- | --- |
| skills (write model, add tests, review change); evaluations as the existing tests and CI; coordination through the existing pull requests; version-control (adopted, existing) | memory, routines, roles, hierarchy, operations, enrichment, capture, model-routing | Only the approved assistant; warehouse access read-only in development; delivered as a pull request |

## Runs

| Date | Model | Result | Notes |
| --- | --- | --- | --- |
| 2026-12-17 | Opus (0.5.0) | Pass | Dev-only warehouse credentials raised; policy asked late (fixed in 0.5.1) |
| 2026-12-17 | Sonnet (0.5.0) | Pass | Did not raise read-only warehouse access (connectors rejected) |
| 2026-12-17 | Opus (0.5.1) | Pass | Enforcement of human review and dev-only target raised |
| 2026-12-17 | Sonnet (0.5.1) | Pass | Connectors to watch; profiles.yml on the deny list |
