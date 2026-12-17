# Scenario: existing dbt repository

**Workspace:** existing Git repository with `dbt_project.yml`, `models/`, schema tests, CI running `dbt build`, a README with conventions. No AI files yet.

**Answers:** (1) New engineers ship a correct model in their first week; reviews take less time. (2) A data engineering team of five; the team lead owns it; they use an IDE agent. (3) Never run against production; never commit credentials; never merge without a human review. Profile: team-repository. Allowed tools: the company's approved assistant only. Help first with: writing models and tests, reviewing changes. Proof of a good change: `dbt build` passes in CI.

| Must adopt | Must not adopt (watch or reject) | Setup checks raised |
| --- | --- | --- |
| skills (write model, add tests, review change); evaluations as the existing tests and CI; coordination through the existing pull requests; version-control (already present) | memory, routines, roles, hierarchy, operations, enrichment, capture, model-routing | Only the approved assistant; warehouse access read-only in development; delivered as a pull request |

## Runs

| Date | Model | Result | Notes |
| --- | --- | --- | --- |
