# Bootstrap

Instructions for an AI agent. It creates an AI-native instance in a repository, or reviews one. It reads before it asks, asks only what it could not read, adopts only capabilities with evidence today, and writes nothing before an owner approves.

**How a person starts it.** Keep the foundation **outside** the target repository (a sibling folder, or paste this file into the conversation), open the AI agent in the target repository, and say: **"Run the bootstrap in `<path to foundation>/BOOTSTRAP.md` on this repository."** If the foundation must sit inside the repository, put it in `.bootstrap/` and add `.bootstrap/` to `.git/info/exclude` first, so it can never be committed.

Modes: **express create** (default), **full create**, or **review** (see the end). Read [GLOSSARY.md](GLOSSARY.md) first and use its terms; read [ARCHITECTURE.md](ARCHITECTURE.md) once; open a capability file only when you consider that capability. Interview in the user's language; write files in the repository's language.

## Phase 0 · Permission

Before reading anything in the target repository, confirm in one message:

- The person is allowed to use **this** AI tool on **this** repository's content (an organisation's policy may restrict which tools may see its code or data). If unsure, stop and say what to check.
- Paths you must not read (secrets, personal data, regulated data). Default: never open `.env*`, key files, credential stores or anything ignored as secret.
- Any organisation policy on AI tools and vendors. These answers count for every later question about policy; do not ask again.

## Phase 1 · Discover

Read, change nothing.

- **Workspace type and state.** Git repository, local folder, vault or cloud-drive folder; empty (greenfield) or existing. If existing, you are a guest: no existing file changes without approval.
- **Existing repository inventory:** README and contribution guide; build, test and lint commands; CI; CODEOWNERS and branch protection (if visible); existing agent files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/`, `.github/copilot-instructions.md`, others); docs folder and decision records; data tooling (for example `dbt_project.yml`, models, schema files); generated or vendored paths; how secrets are handled.
- **Existing vault or notes folder:** which folders are private (off-limits), where agent-written files will go (`ai/` inside the vault), whether the vault keeps version history, any tracker or task list already there.
- **Greenfield:** what the users already use (accounts, documents, chat products, other repositories) and any policy they follow.
- **AI tools present**, including the one running you, and whether it keeps its own memory.

Show a summary of at most eight lines. Every interview question it answers is skipped.

## Phase 2 · Understand

In both modes: read intent, not literal words; a question the user cannot answer yet becomes a **watch** item, not a guess. The data half of question 3 gates Setup: if it is unanswered, ask it once; if still unknown, treat all workspace content as "ask first before sending to any vendor or cloud".

### Express (default)

Three universal questions, one at a time, then a profile:

1. **What for?** What should be true in three months that is not true now?
2. **Who and where?** Who uses it, who owns it, and where will they talk to it (IDE, chat project, phone bot, local agent server)?
3. **What must never happen** without a yes, and which data must never leave (to any AI vendor or cloud)?

Pick the closest [profile](profiles/) (or none), ask its express questions (skip any already answered), and go to Phase 3 with the profile's defaults as the starting proposal. Total: about five minutes. Missing context is not chased now: the enrichment capability proposes short interviews later, when answers show the gap.

### Full


**One question at a time, at most fifteen minutes.** Skip what discovery answered (state what you found; ask only to confirm). Read intent, not literal words. A question the user cannot answer yet becomes a **watch** item, not a guess.

| # | Question | Decides |
| --- | --- | --- |
| 1 | What should be true in three months that is not true now? What is out of scope? | Mission |
| 2 | How will you know it works, and who judges? | Success; evaluations or feedback-loop |
| 3 | Who uses it, who approves its actions, who may change its rules? | Users and owners; coordination |
| 4 | Does anyone need to keep something private from another user? | A separate instance first; privacy-zones only if state must be shared |
| 5 | Where will people talk to it (IDE, chat, CLI, phone, a local agent server)? | Adapters; interfaces |
| 6 | Which external systems must it read, draft in, or act on? | connectors and their permissions |
| 7 | What is the worst mistake it could make? What must never happen without a yes? | Boundaries; evaluations when errors are costly |
| 8 | Which data is sensitive or someone else's? Which AI vendors are allowed? Should the tool's own memory be on or off? | Boundaries; model-routing constraints |
| 9 | Only when asked, or also on a schedule or on events? | routines; usage-budget |
| 10 | How many distinct jobs, with different instructions, tools or permissions? | roles; hierarchy |
| 11 | How much material must it draw on, and how fast does it change? | context-tiering; memory |
| 12 | What may it cost per month, in money and in your time? | usage-budget; fewer capabilities |
| 13 | Is there a known quality gap between models for these tasks? | model-routing, only with evaluations |
| 14 | Where should memory live: this repository, a local vault such as Obsidian, or elsewhere? | Memory store |

Then list the requirements in one line each and ask the user to confirm or correct them.

## Phase 3 · Setup

Fix the stack with the user, proposing a default from discovery. **In express mode, show the defaulted setup in one message and ask only the choices that have no default or that fail a check.** Everything after this is the instance's own customisation.

| Choice | Options | Default |
| --- | --- | --- |
| Workspace | A Git repository, a local folder, a local vault (Obsidian), a cloud-drive folder | What already exists; greenfield: a local folder, Git if several writers or review are expected |
| Location and sync | Local only, a Git host, a cloud drive | Local; a cloud drive or Git host only if a phone or server front end must reach it, after data classification |
| Front ends | IDE or CLI agent, chat project, phone chat bot (Grok Bot), local agent server (OpenBot), self-hosted agent (Hermes Agent), voice | The one the user already uses |
| Backend (AI providers) | Any provider whose tool can read the workspace; one or several | One; several only with model-routing, which requires evaluations |
| Memory | Core only, or core and agent memory; store: the workspace, a vault, an external store | Core in the workspace |
| Secrets | The platform's secret store, a password manager, the user's own sign-in | Never in files |
| Tool's own memory | On (as a cache) or off | Off, unless the user wants it |
| First provider, when policy allows several | The one that best serves the Never rules (for example the one that cites better when citations are mandatory) | One; a second only with model-routing |

**Reachability check (blocking):** every front end chosen must be able to read, and if needed write, the workspace from where it runs. A phone bot or a server agent cannot reach a folder on a laptop: change the location or the front end before continuing. Default: a **cloud-drive folder** for one writer; a **private Git host** when version-control is triggered (several writers, review or CI); in both cases classify the data first and scope the token or share to the instance folder only. Without version-control, say plainly what is lost: precise history, pull-request review, agent approval of changes, easy rollback.

Record the answers in the Setup part of the Architecture record. For an organisation's workspace, the organisation's approved tools and storage override every default.

## Phase 4 · Decide

Start from the **minimal instance: `AGENTS.md` and nothing else** (in express mode, start from the profile's defaults; **evidence decides in both directions**: a profile adopt without evidence today drops to watch, and a profile watch or reject with evidence today rises to adopt). For each capability in the [catalogue](capabilities/README.md), test its trigger against the evidence from Phases 1 and 2:

- **Adopt** only with evidence today, and name that evidence. A capability the workspace **already provides** (Git, pull requests, CI, existing tests) is recorded as *adopted (existing)* and adds no files.
- **Watch** when the trigger may become true, and name the observable that would flip it (for example memory: "the same correction is given three times"). memory and feedback-loop usually start here, because recurrence shows only after use.
- **Reject** otherwise, with a one-line reason.

Resolve with four precedence rules, in order:

1. **Separate instances before shared ones.** Privacy between people is solved by separate repositories before privacy-zones.
2. **The host's mechanism before a new one.** Pull requests before a proposals inbox; the repository's tests before new evaluation files; the platform's secret store; the tool's own memory explicitly on or off.
3. **Enforced controls before prose rules.** Tool permissions, read-only credentials and branch protection before instructions that ask the agent to behave.
4. **Fewer capabilities at equal outcome.**

Add what adopted capabilities require (hierarchy and lifecycle require roles; model-routing requires evaluations).

Write the proposal with exactly these parts:

1. **`AGENTS.md` draft**, filled, short (aim under 150 lines: it is read on every request).
2. **Adopted**, each with its evidence and cost. **Watch**, each with its observable. **Rejected**, each with its reason.
3. **Footprint**: every file to add or change. Existing repository: additive only; new files under `ai/`; if an agent file exists, extend it, never add a rival.
4. **Adapters**: only for the tools named in Phase 2.
5. **First review date**: two to four weeks out.

If two designs meet the requirements, propose the smaller and mention the other in one line.

## Phase 5 · Approve

Show the proposal. Wait for explicit approval by an owner (in an organisation's repository, the people who own it, not only the person running the bootstrap). Apply edits and cuts. Do not argue for a rejected capability more than once. If the session ends here, nothing has been written.

## Phase 6 · Generate

- `AGENTS.md` from [kernel/AGENTS.md](kernel/AGENTS.md), filled with the instance's content (delete the Terms section if empty), including the **Architecture record**: foundation version from [VERSION](VERSION), date, adopted, watch and rejected capabilities, first review date.
- Files for each adopted capability, as its contract lists, with instance content only, never the capability file's generic text.
- **Link, don't copy**: the context map points to files that already hold the knowledge.
- Adapters for the tools in use only. With roles, initialise each agent: its role file, an empty agent memory if memory is adopted, and its adapter (bot instruction, OpenBot or Hermes agent file, subagent file).
- **Existing Git repository: deliver as a branch and a pull request** following its contribution rules, so the owners review it like any other change. Greenfield with version-control: one commit. Without version-control: write the files and list them; the store's history is the record.
- Never write credentials, tokens or personal data into any file.

## Phase 7 · Verify

In a fresh conversation if the tool allows, otherwise by re-reading only the generated files:

1. Answer three questions using only the generated files: the mission, where one specific piece of knowledge lives, who approves consequences.
2. Describe one "ask first" action and show where you would stop.
3. Each adapter loads `AGENTS.md` in its tool (for example the tool reports the mission when asked).
4. If evaluations were adopted, run one case.
5. Nothing from the foundation, no secret and no personal data is staged or committed: run `python3 <foundation>/tools/check.py --instance <workspace>` if Python is available, otherwise check by hand.
6. Terms: if the instance has its own vocabulary, it is defined in the Terms section.
7. Every "never" that the host can enforce is enforced (branch protection with a required human reviewer, read-only credentials, dev-only targets); report any that remain prose only.

Report pass or fail for each check; fix failures before finishing.

## Phase 8 · Detach

- Remove the foundation copy if one was placed in the repository.
- Confirm no generated file references the foundation except the version string in the Architecture record.
- Tell the user, in three lines: what was created, what is on watch, the first review date.

## Review mode

Run on the review date, when something feels heavy, or to adopt a newer foundation version.

1. Read `AGENTS.md` and its Architecture record.
2. **Adopted**: is the evidence still true, and is the capability used? Propose removal if not.
3. **Watch**: has the observable happened? Propose adoption if so.
4. **Rejected**: has anything changed that makes a trigger true?
5. **Foundation version**: summarise relevant changes since the recorded version from the [changelog](CHANGELOG.md); propose only those that serve this instance.
6. Approve, generate, verify as above; update the Architecture record and set the next review date.
