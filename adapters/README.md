# Adapters

Thin pointers that make a platform read the instance's files. Behaviour is never defined inside a product. The bootstrap creates only the adapters for tools the instance uses.

| Platform | File in the instance | Content |
| --- | --- | --- |
| Codex, Cursor, many IDE agents | `AGENTS.md` | Native: nothing to add |
| Claude Code | `CLAUDE.md` | `@AGENTS.md` |
| Gemini CLI | `GEMINI.md` | `@AGENTS.md` |
| GitHub Copilot | `.github/copilot-instructions.md` | One line: follow `AGENTS.md` at the repository root |
| Chat projects (Claude, ChatGPT) | Project instruction | [chat-project.md](chat-project.md) |
| OpenBot (local agent server) | `~/.openbot/agents/<id>/AGENT.md` on the host | [openbot.md](openbot.md) |
| Chat bot products (for example Grok Bot) | The bot's instruction | [grok-bot.md](grok-bot.md) |
| Self-hosted agents (for example Hermes Agent) | The agent's system instruction | [hermes.md](hermes.md) |

Memory stores (repository, local vault such as Obsidian, others): [memory-stores.md](memory-stores.md).

AI providers are never named in instance files except in `ai/runtime.md` (model-routing) or a Ways of working line; any provider whose tool can read the instance works.

With roles adopted, a per-role adapter points to `AGENTS.md` plus that role's file (for example a Claude Code subagent in `.claude/agents/<role>.md`).
