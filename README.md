# AI Foundation

**One person. Many AI teams.**

Build a team of agents for each part of your life or work. You give each team a mission, choose its model and decide what it can access.

**[Start with a read-only proposal](GETTING-STARTED.md)** · **[Try the interactive guide](docs/ai-foundation.html)** (download and open locally)

Open Claude Code or Codex in your target workspace. With this repository cloned alongside it, start here.

> Follow ../ai-foundation/BOOTSTRAP.md in express mode. Start with a read-only proposal for my team. Ask only what you cannot infer. Stop before making changes.

One team can start with just `AGENTS.md`. Reuse the bootstrap for your next team.

## Pick the pieces you need

| Piece | Your choice |
| --- | --- |
| Front end | For a bot setup, a phone bot or local agent host handles orchestration only ([adapters](adapters/)). A single chat can return the team's combined answer. |
| Back end | Choose an approved cloud model such as Claude, GPT or Gemini. Test alternatives on your own tasks before switching. |
| Memory | Your workspace holds rules and approved lessons. Each fact has one source of truth. Chat memory is a cache. |
| Tools | Connect a source with MCP, run commands through a CLI or start a routine on a schedule. All are optional. |
| Control | Decide what agents may do alone, what needs your approval and what is off limits. |

Keep personal and work projects separate. Use only approved work tools and data. A shared front end must keep each team's context isolated. Verify actual model, connector and delegation support before relying on it.

## Explore when useful

- [Bootstrap instructions](BOOTSTRAP.md) and [starter file](kernel/AGENTS.md)
- [company-style personal team](profiles/personal-assistant.md#variant-company-style-personal-team), [software teams](profiles/software-team.md) and [other profiles](profiles/)
- [Operating examples](docs/operating-model.md), [adapters](adapters/), [Git access](adapters/git-access.md) and [optional capabilities](capabilities/)
- [Architecture](ARCHITECTURE.md), [glossary](GLOSSARY.md), [evaluations](evaluations/), [checks](tools/check.py) and [evidence](EVIDENCE.md)
- [Released version](VERSION) and [changes under review](CHANGELOG.md)
