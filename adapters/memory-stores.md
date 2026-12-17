# Memory stores

Where core and agent memory live is an instance choice, recorded in the Architecture record. The format is always plain Markdown.

| Store | When | How |
| --- | --- | --- |
| The instance repository (default) | Agents can read and commit to it | `ai/` folder; history from version control |
| A local Markdown vault (for example Obsidian) | The principal already keeps notes there, or wants memory to stay on their machine | Context map points to vault paths; the agent needs file access to the vault; sync with the vault's mechanism or Git; keep agent-written files in their own folder |
| Another store (a notes app, a database) | Required by the environment | Through an adapter (an MCP server or API) that reads and writes Markdown-equivalent records; document it as a connector with read and write permissions |

Rule for every store: one source per fact; the tool's own built-in memory is a cache, on or off by explicit choice.
