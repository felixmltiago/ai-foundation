# Adapters

Thin pointers that make a platform read the instance's files. Behaviour is never defined inside a product. The bootstrap creates only the adapters for tools the instance uses.

| Platform | File in the instance | Content |
| --- | --- | --- |
| Codex, Cursor, many IDE agents | `AGENTS.md` | Native: nothing to add |
| Claude Code | Check loaded instructions with `/memory` | If the shared file is missing, import `@AGENTS.md` in `CLAUDE.md` with owner approval. Preserve existing rules. See [project memory](https://code.claude.com/docs/en/memory). |
| Gemini CLI | `GEMINI.md` | `@AGENTS.md` |
| GitHub Copilot | `.github/copilot-instructions.md` | One line: follow `AGENTS.md` at the repository root |
| Chat projects (Claude, ChatGPT) | Project instruction | [chat-project.md](chat-project.md) |
| OpenBot (local agent server) | `~/.openbot/agents/<id>/AGENT.md` on the host | [openbot.md](openbot.md) |
| Chat bot products (for example Grok Bot) | The bot's instruction | [grok-bot.md](grok-bot.md) |
| Self-hosted agents (for example Hermes Agent) | The agent's system instruction | [hermes.md](hermes.md) |

Memory stores (repository, local vault such as Obsidian, others): [memory-stores.md](memory-stores.md).

Record approved providers in Setup. Only model-routing needs a per-task model table. A chat product may supply the front end, runtime and model together. For a separate back end, verify the [execution route](../docs/operating-model.md#choose-a-route) and the minimum data each step needs.

With roles adopted, each configured agent points to `AGENTS.md` plus its shared role file. Use the agent id for separate configurations. For Git workspaces, select a [Git access route](git-access.md) per tool.
