# AI Foundation

**One bootstrap. Many AI systems.**

Start with a mission. An AI agent follows the [bootstrap](BOOTSTRAP.md) with you to discover the context, propose the smallest useful team, configure approved tools and verify a real task. The result is an **instance** you own. It can be a single assistant in a notes folder, a Life OS with one conversation and several specialists, or multiple development teams shipping one product.

**[Explore the interactive guide](docs/ai-foundation.html)** · Download the HTML and open it locally in a browser. It works offline. Try three Life OS team sizes, switch between front ends, test an approval decision and explore six more teams. All examples are illustrative.

## What stays the same

- One mission and an owner. The owner chooses what agents may do alone, what needs approval and what is forbidden.
- One authoritative source per fact. Chat history and summaries can be refreshed from the sources each agent may read.
- One independent instance. Its tools execute the work. It keeps its own data, memory and credentials and needs no running foundation.

## What can change

A regular AI app can provide both chat and execution. Alternatively, a phone bot or a local interface can hand work to a separate runtime. Check each route before use. A single lead can answer directly, delegate to temporary workers or coordinate standing teams. See [execution and governance](docs/operating-model.md) for examples and fallbacks.

| Part | What it is |
| --- | --- |
| [GLOSSARY.md](GLOSSARY.md) | The terms of the foundation; read first |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Principles, minimal foundation, capabilities, bootstrap, implementations, security, evaluation |
| [BOOTSTRAP.md](BOOTSTRAP.md) | The procedure an AI agent follows to create or review an instance |
| [kernel/AGENTS.md](kernel/AGENTS.md) | The one required file every instance gets |
| [capabilities/](capabilities/) | Twenty-one optional, independent, removable capabilities, each with a trigger and a contract |
| [profiles/](profiles/) | Starting proposals for express mode: personal assistant, software team, team repository, mission project, specialist |
| [adapters/](adapters/) | Thin pointers for IDE and CLI agents, chat projects, Grok Bot, OpenBot, Hermes Agent; memory stores |
| [evaluations/](evaluations/) | Scenarios that test the bootstrap's decisions |
| [tools/check.py](tools/check.py) | Checks for the foundation and for instances |
| [EVIDENCE.md](EVIDENCE.md) | What each instantiation taught, without data |

## Use cases

| Use case | The one problem | Typical team |
| --- | --- | --- |
| **Personal assistant / Life OS** | Run one person's life well | One assistant, a five-agent team or a fourteen-agent Life OS with one briefing ([profile variant](profiles/personal-assistant.md#variant-company-style-super-personal-assistant)) |
| Solo developer | Ship a safe change | One lead with temporary implementation, test and review workers when available ([example](profiles/software-team.md#solo-developer)) |
| **Software engineering team** | Build and ship one product | Several developers sharing a role, independent review and integrated tests under a human lead ([profile](profiles/software-team.md)) |
| Data team repository | Reliable data models | One agent with skills and the existing tests ([profile](profiles/team-repository.md)) |
| Mission project | One bounded goal, such as a very specific house search | One agent with daily routines and scoring ([profile](profiles/mission-project.md)) |
| Specialist | Answers that must be right | One agent with heavy evaluations ([profile](profiles/specialist.md)) |

The [team examples](docs/operating-model.md#team-examples) also cover data investigations, supplier research, support and home searches. Profile choices remain proposals.

## Working in parallel

Start with a backlog and a human lead. Give each independent change one developer, an isolated branch and a reviewer. Four developers can share one role file. See the [worked example](profiles/software-team.md) and [Git access options](adapters/git-access.md) for bots, local agents and connectors.

## Use it

1. Keep this foundation outside the target workspace, for example in a sibling folder. Give the setup agent access to the foundation files.
2. Open your AI agent in the target workspace and say **"Run the bootstrap in `<path>/BOOTSTRAP.md` on this workspace."**
3. It checks it may read the repository, discovers what is there, asks only the questions still open, and proposes what to adopt, watch and reject. Approve or cut. After verification it delivers the approved changes or hands them to an authorised writer.

Start in an empty folder, a vault, a cloud workspace or an existing repository. The minimum is one `AGENTS.md` file. In existing projects reuse local conventions and request approval before any changes.

## Status

See [VERSION](VERSION) for the released version and [CHANGELOG.md](CHANGELOG.md) for proposed changes. One reference implementation (built before the foundation) as evidence; the first bootstrap on an existing repository is next.
