# Your first AI team

Build a travel team that compares two day trips. You need Git, access to this private repository and one signed-in assistant. The first exercise uses made-up data and needs no external connector.

## 1. Prepare the folders

Start in an empty parent directory. [Clone the repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) once. These commands use the review branch. After it merges, omit `--branch review/adaptive-ai-bootstrap` to use the default branch.

```sh
git clone --branch review/adaptive-ai-bootstrap https://github.com/felixmltiago/ai-foundation.git
mkdir travel-team
cd travel-team
```

Already have this branch? Create the new team folder **beside** your existing clone and enter it. If the clone has another name, adjust the prompt below.

| Folder | What belongs there |
| --- | --- |
| `ai-foundation/` | Reusable instructions. Keep the team's files and data out of this folder. |
| `travel-team/` | Your team's instructions, approved memory and any optional role files. Start your assistant here. |

Run **one** command in the team folder, either [`claude`](https://code.claude.com/docs/en/quickstart) or [`codex`](https://developers.openai.com/codex/cli/). If the assistant cannot read the neighbouring foundation folder, grant it read access to that folder or attach the relevant files. It only needs write access to the team folder after approval.

## 2. Tell the assistant what the team should do

Paste this into the assistant.

> Follow ../ai-foundation/BOOTSTRAP.md in express mode. Help me build a travel team with a route planner and a budget checker. Use this folder for memory. For now, use only examples I provide. Show me the plan before writing anything.

Expect questions about the job, the result, who decides and what must never happen. For example, “Compare two day trips under €120. Only I decide what to book.” The agent should use what it already knows. No sign-ins or installation belong in the interview.

## 3. Check one setup proposal

- **Memory.** Start with `travel-team/AGENTS.md` for the mission, rules and approved preferences. Link to existing sources. Later, give a specialist its own short notes only if needed. A chat summary can go stale.
- **Execution.** Use the current assistant first. If it can launch separate workers, let it propose a planner and a budget checker. Otherwise it can do both jobs sequentially. The first exercise needs neither a separate runtime nor a bot.
- **Access.** Leave all travel accounts disconnected. Approve only the files and actions you want. Check the generated instructions before using the team.

## 4. Try it from a fresh conversation

In the same team folder, ask the assistant to read `AGENTS.md`, then send this.

> I have €120 for a day trip. Option A is a €45 return ticket plus €30 for lunch. Option B is €95 plus €35. Compare both, recommend one and don’t book anything.

A passes at €75 with €45 left. B costs €130 and exceeds your budget by €10. The answer should recommend A and make no booking. Ask where the team's rules live. It should point to the team workspace.

## Optional upgrades

**Need live dates?** Pick one calendar and a supported connector. Sign in through the tool's settings, restrict it to read-only access and verify a harmless test event. Confirm the account, allowed fields and data destination. If access is missing, keep the example manual. Never paste a token into chat or a team file. [Git access](adapters/git-access.md) is a separate choice if a remote tool needs the team repository. Cloning the foundation grants no access to the team.

**Want a chat front end?** Use a supported Grok Bot or OpenBot integration to route requests to this team. Verify that it can read the team's current instructions or reach an authorised runtime. Choose the cloud model separately. Test the same trip again before enabling a routine.

**Want another team?** Reuse the clone. Make a separate folder for coding, research or Life OS. Give each team its own purpose and sources. Keep personal and work credentials separate.
