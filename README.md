# AI-native foundation

**Define the foundation once. Instantiate intelligence anywhere. Own each instance independently.**

A minimal, domain-agnostic foundation for turning any workspace (an existing dbt repository, a team's codebase, a local notes vault, a cloud-drive folder) into an AI-native environment: a personal assistant, a team's AI setup, a research project, a niche specialist. Each instance is a team of AI agents (or a single agent) dedicated to **one problem**. It is a method, not a system: it never runs and holds no data. Each instance it bootstraps is fully independent: no shared memory, credentials, orchestrator or runtime link back here.

| Part | What it is |
| --- | --- |
| [GLOSSARY.md](GLOSSARY.md) | The terms of the foundation; read first |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Principles, minimal foundation, capabilities, bootstrap, implementations, security, evaluation |
| [BOOTSTRAP.md](BOOTSTRAP.md) | The procedure an AI agent follows to create or review an instance |
| [kernel/AGENTS.md](kernel/AGENTS.md) | The one required file every instance gets |
| [capabilities/](capabilities/) | Twenty-one optional, independent, removable capabilities, each with a trigger and a contract |
| [profiles/](profiles/) | Starting proposals for express mode: personal assistant, team repository, mission project, specialist |
| [adapters/](adapters/) | Thin pointers for IDE and CLI agents, chat projects, Grok Bot, OpenBot, Hermes Agent; memory stores |
| [evaluations/](evaluations/) | Scenarios that test the bootstrap's decisions |
| [tools/check.py](tools/check.py) | Checks for the foundation and for instances |
| [EVIDENCE.md](EVIDENCE.md) | What each instantiation taught, without data |

## Use cases

| Use case | The one problem | Typical team |
| --- | --- | --- |
| **Super personal assistant (company style)** | Run one person's life well | A board, operations, finance and heads per life area, aggregated into one daily briefing ([profile variant](profiles/personal-assistant.md#variant-company-style-super-personal-assistant)) |
| **Software engineering team** | Build and ship one product | Architect, developer, reviewer and tester agents with a human lead, shipping through pull requests ([profile](profiles/software-team.md)) |
| Data team repository | Reliable data models | One agent with skills and the existing tests ([profile](profiles/team-repository.md)) |
| Mission project | One bounded goal, such as a very specific house search | One agent with daily routines and scoring ([profile](profiles/mission-project.md)) |
| Specialist | Answers that must be right | One agent with heavy evaluations ([profile](profiles/specialist.md)) |

## Use it

1. Put this foundation **next to** the target repository (a sibling folder), not inside it. If it must go inside, use `.bootstrap/` and add it to `.git/info/exclude` first.
2. Open your AI agent in the target repository and say: **"Run the bootstrap in `<path>/BOOTSTRAP.md` on this repository."**
3. It checks it may read the repository, discovers what is there, asks up to thirteen short questions, and proposes what to adopt, watch and reject. Approve or cut. In an existing repository it delivers a pull request for the owners to review.

Works for empty (greenfield) and existing repositories; in an existing one it changes nothing without approval and adds its files under `ai/` plus `AGENTS.md`.

## Status

0.5.0, a draft for review. One reference implementation (built before the foundation) as evidence; the first bootstrap on an existing repository is next.
