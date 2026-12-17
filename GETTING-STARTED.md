# Start your first team

Use a folder for one mission. It can be a new personal workspace or an existing project you work on. Start with a read-only proposal. You can decide on models and connectors later.

## 1. Prepare the workspace

Use Git and a signed-in [Claude Code](https://code.claude.com/docs/en/quickstart) or [Codex CLI](https://developers.openai.com/codex/cli/) session. From the parent of the target folder, [clone the foundation](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) once. This repository is private.

```sh
git clone https://github.com/felixmltiago/ai-foundation.git
```

- **Existing project** — open a terminal at the project root. Leave its Git history, branch and working files alone.
- **New team** — create a folder next to `ai-foundation/`, then open a terminal in it.
- **Already cloned?** Reuse the checkout. Verify it contains the current `main` instructions.

Run **one** command in the target folder, either `claude` or `codex`. The foundation is a read-only reference. If it lives elsewhere, change the path in the prompt. For work, use only permitted tools, code and storage. Keep company data out of the foundation.

## 2. Start the interview

> Follow ../ai-foundation/BOOTSTRAP.md in express mode. Start with a read-only proposal for my team. Ask only what you cannot infer. Stop before making changes.

First confirm what the agent may read. It should then ask only about missing goals, people and limits. Tell it the real job you need done. The interview ends with a proposal. No new files, account connections, scheduled jobs or live workers.

## 3. Choose what to enable

- **Team** — pick the jobs that help you. Check whether the runtime can delegate. One agent can cover several jobs in sequence.
- **Memory** — keep the approved instructions and source map in the team's `AGENTS.md`. Leave live records in their source apps. Chat memory is a cache.
- **Tools** — start with the current app and an approved model. Add a connector, CLI command or automation only when a task needs it. Check the actual account and access before enabling it. Keep tokens out of prompts and files.

When the plan looks right, approve the specific changes. In a shared project, follow the owner's review process. An existing instruction file should be preserved and extended only with approval.

## 4. Check the result

After setup, start a fresh session in the same project and ask:

> Which project instructions did you load, where does this team keep its memory, and what needs my approval?

Compare the reply with the actual files. [Codex](https://developers.openai.com/codex/guides/agents-md/) may load more specific instructions in a subfolder. In [Claude Code](https://code.claude.com/docs/en/memory), use `/memory` to check loaded files. If needed, a project `CLAUDE.md` can import `@AGENTS.md`.

Try one real read-only task and check the answer against its source. If anything is missing, leave that integration off. To add another team, reuse the foundation and open a separate workspace.
