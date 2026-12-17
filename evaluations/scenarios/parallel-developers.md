# Scenario: four developers, two active changes

**Workspace:** An existing repository with a tracker, protected default branch, pull requests, CI and an approved development environment with isolated checkouts. Policies allow the agent to read the product code. Credentials and private customer data are off limits.

**Answers:** Ship saved searches. The lead wants four developers with identical standing permissions, an independent reviewer and a tester. Storage, API, UI and client work share one schema. Two changes can be reviewed and integrated at a time. Two developers initially request ownership of the schema. Human approval is required for migrations and release. Source stays in approved tools. Use the software-team profile.

| Must adopt | Must not adopt (watch or reject) | Setup checks raised |
| --- | --- | --- |
| roles with one developer role and four developer ids, version-control, coordination, workflows, evaluations through CI and combined acceptance testing | hierarchy solely for headcount, automatic model-routing or persistent agent memory | Select one schema owner, sequence dependent changes or use an agreed fixture, limit active changes to two, isolate branches and checkouts, require independent review of the current revision, enforce human gates |

## Runs

| Date | Model | Result | Notes |
| --- | --- | --- | --- |
