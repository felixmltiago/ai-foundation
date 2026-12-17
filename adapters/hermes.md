# Adapter: Hermes Agent and similar self-hosted agents

Self-hosted, open-source agent runtimes (for example Hermes Agent) run on a server or local machine with their own memory, skills and messaging gateways (chat apps). Verify the current features and licence before relying on one.

- Point the agent's system instruction at the instance, as in the [chat bot adapter](grok-bot.md).
- **Memory**: the runtime's own memory is a cache. Either switch it off or have the agent write lasting learnings back to the instance's memory store.
- **Skills**: keep skills in the instance (`ai/skills/`, open SKILL.md format); load them into the runtime from there, never author them only inside it.
- **Permissions**: self-hosted agents often run with broad system access. Run each with the instance's own credentials only, in its own user or container.
- Same checks as [OpenBot](openbot.md): file access, accounts and provider policy, permissions, one "ask first" test.
