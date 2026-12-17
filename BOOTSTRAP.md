# Bootstrap

Use this procedure to create or review an independent AI system for one mission. A single assistant and a team of agents are both valid outcomes. Discover the context, propose the smallest useful configuration and write nothing before owner approval. The selected tools run the instance. The foundation has no runtime role.

**How a person starts it.** Keep the foundation **outside** the target repository (for example a sibling folder accessible to the setup agent), open the AI agent in the target repository, and say: **"Run the bootstrap in `<path to foundation>/BOOTSTRAP.md` on this repository."** If the foundation must sit inside the repository, put it in `.bootstrap/` and add `.bootstrap/` to `.git/info/exclude` first, then confirm the copy is absent from the outgoing change.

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
- **AI tools present.** Identify where the user talks to the system, what runs the work and whether the same app does both. Check what is known about built-in memory, identity, available connectors, worker isolation and task delegation. Do not start workers or access new sources during discovery.

Show a summary of at most eight lines. Every interview question it answers is skipped.

## Phase 2 · Understand

In both modes: read intent, not literal words; a question the user cannot answer yet becomes a **watch** item, not a guess. The data classification question (express 3, full 8) gates Setup: if it is unanswered, ask it once; if still unknown, treat all workspace content as "ask first before sending to any vendor or cloud".

### Express (default)

Three universal questions, one at a time, then a profile:

1. **What for?** What should be true in three months that is not true now?
2. **Who and where?** Who uses it, who owns it, and where will they talk to it (IDE, chat project, phone bot, local agent server)?
3. **What must never happen** without a yes, and which data must never leave (to any AI vendor or cloud)?

Pick the closest [profile](profiles/). If none fits, continue with the full interview. Otherwise ask the remaining express questions and take the profile defaults into Phase 3. Total: about five minutes. Missing context is not chased now: the enrichment capability proposes short interviews later, when answers show the gap.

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
| 10 | Which jobs differ, how many people or agents share each one, and which tasks can run in parallel? | roles; hierarchy |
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
| Execution | Same AI app, local agent host or separate runtime | The simplest approved environment that can perform the task. Confirm actual worker, tool and isolation support. |
| Model provider | An approved service or local model | One. Multiple providers require model-routing and evaluations. |
| Memory | Core only, or core and agent memory; store: the workspace, a vault, an external store | Core in the workspace |
| Secrets | The platform's secret store, a password manager, the user's own sign-in | Never in files |
| Tool's own memory | On (as a cache) or off | Off, unless the user wants it |
| First provider, when policy allows several | The one that best serves the Never rules (for example the one that cites better when citations are mandatory) | One; a second only with model-routing |

**Reachability check (blocking):** each end-to-end route must reach the required current sources through an authorised identity. The front end can pass the request to a runtime with scoped access. A read-only route must name the writer for any required changes. A remote bot needs an approved path to a local folder. Check a local server's actual file access first. If unreachable, change the location or front end before continuing. Default: a **cloud-drive folder** for one writer; a **private Git host** when version-control is triggered (several writers, review or CI); in both cases classify the data first and restrict access to the instance repository or shared folder. Without version-control, say plainly what is lost: precise history, pull-request review, agent approval of changes, easy rollback.

For Git, use the [access guide](adapters/git-access.md) per tool. Record the route (local checkout, managed connector or authenticated client), effective account, repository, verified abilities and credential storage location. Never ask for a token value in chat. Check read, test execution, branch writes, pull requests and approval separately. Mark unknown operations unavailable and name the handoff. No new credential is needed when existing access suffices.

For each front end, trace one request through coordinator, runtime, model and tools to a verified result. One product may handle every step. Separate front ends can resume via approved sources. Verify data destinations even for a local host. See [operating examples](docs/operating-model.md).

Map each important fact to one authoritative source, an owner, permitted readers and writers, and a freshness check. Operational records stay in their source apps. Agent notes, working context and cached briefings cannot supersede those records. Record retention and any forbidden data flows. Where isolation cannot be enforced, keep private sources disconnected or use separate instances.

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

Choose an execution pattern for each job. Answer directly for simple work. Use temporary subagents for bounded jobs only if the runtime can launch them within the agreed limits. Use standing roles for recurring differences in context or permissions. A single human can direct many workers through one lead. With no delegation support, plan sequential steps and label self-review accurately.

Write the proposal with exactly these parts:

1. **`AGENTS.md` draft**, filled, short (aim under 150 lines). Include source ownership and governance. For consequential actions name the approver, enforcement mechanism, evidence to retain and the fallback if access is missing.
2. **Adopted**, each with its evidence and cost. **Watch**, each with its observable. **Rejected**, each with its reason.
3. **Footprint**: every file to add or change. Existing repository: additive only; put new supporting files under `ai/` except the root `AGENTS.md` and required tool entry points. Extend existing instructions with approval and avoid competing rule sets.
4. **Adapters**: only for tools in use. For teams include a roster, shared roles, limited scope and budget per assignment, return evidence, failure handling and who integrates the result. For multiple writers specify concurrency, conflict handling and independent review. Identify who starts each worker and where it runs. If isolated execution is unavailable, schedule work sequentially.
5. **First review date**: two to four weeks out.

If two designs meet the requirements, propose the smaller and mention the other in one line.

## Phase 5 · Approve

Show the proposal. Wait for explicit approval by an owner (in an organisation's repository, the people who own it, not only the person running the bootstrap). Apply edits and cuts. Do not argue for a rejected capability more than once. If the session ends here, nothing has been written.

## Phase 6 · Generate

- `AGENTS.md` from [kernel/AGENTS.md](kernel/AGENTS.md), filled with the instance's content (delete the Terms section if empty), including the **Architecture record**: foundation version from [VERSION](VERSION), date, adopted, watch and rejected capabilities, first review date.
- Files for each adopted capability, as its contract lists, with instance content only, never the capability file's generic text.
- **Link, don't copy**: the context map points to files that already hold the knowledge.
- Adapters for the tools in use only. When roles are adopted, create one file per distinct role. Map standing agents to their roles and adapters. For temporary subagents document the lead's dispatch and return rules. Avoid permanent files for single tasks. Give each parallel writer a separate branch and checkout or equivalent isolated environment. Allocate agent memory by agent id only where adopted.
- Prepare the approved changes locally or as a proposed patch. Defer commits, pushes and pull requests until verification. Configure live connections or start workers only with explicit authorisation.
- Never write credentials, tokens or personal data into any file.

## Phase 7 · Verify

In a fresh conversation if the tool allows, otherwise by re-reading only the generated files:

1. Answer three questions using only the generated files: the mission, where one specific piece of knowledge lives, who approves consequences.
2. Describe one "ask first" action and show where you would stop.
3. Each adapter loads `AGENTS.md` in its tool (for example the tool reports the mission when asked).
4. If evaluations were adopted, run one case.
5. Inspect the proposed files and exact Git index or outgoing patch, including hidden paths. Exclude unrelated changes, foundation files, personal data and secrets. Check the path list first and stop before reading any off-limits content. Use an approved scanner on the exact payload. The optional `python3 <foundation>/tools/check.py --instance <permitted-copy>` checks the working directory only. Run it on an isolated copy of permitted files, without `.bootstrap/`. Its result cannot certify the index or privacy.
6. Terms: if the instance has its own vocabulary, it is defined in the Terms section.
7. Check real enforcement of boundaries, including reviewer identity, read-only credentials and development-only targets. Report prose-only limits. Keep access disabled where a hard boundary cannot be enforced.
8. For parallel writers, rehearse a double claim, a conflicting edit and a review by the same host identity. Confirm the second writer stops and an independent reviewer takes over. Check a read-only client hands off writes.
9. Rehearse a stale summary against an authoritative record. Repeat from a second front end when present. Verify that restricted details stay private and that a missing source yields uncertainty.
10. For delegated work, simulate an unavailable worker and an attempt to exceed its scope. Confirm the lead reports partial results, prevents escalation of access and closes temporary context. For consequential actions check that approval alone cannot make a read-only tool write.

Report pass, fail or blocked for each applicable check. Block delivery if any required check fails or remains blocked. A capability that cannot be exercised stays disabled until verified.

## Phase 8 · Deliver

Deliver only the verified changes within the owner's approval. Reverify any changed payload. Existing Git repository: follow contribution rules on a branch and open a pull request if authorised. Greenfield with version-control: one commit. A read-only client hands off the patch to an authorised writer for verification and delivery. Without version-control, list the files. Report the actual state, including any pending handoff.

## Phase 9 · Detach

- Remove only a temporary foundation copy created for this run with owner approval. Leave pre-existing files untouched.
- Confirm no generated file references the foundation except the version string in the Architecture record.
- Tell the user, in three lines: what was created, what is on watch, the first review date.

## Review mode

Run on the review date, when something feels heavy, or to adopt a newer foundation version.

1. Read `AGENTS.md` and its Architecture record.
2. **Adopted**: is the evidence still true, and is the capability used? Propose removal if not.
3. **Watch**: has the observable happened? Propose adoption if so.
4. **Rejected**: has anything changed that makes a trigger true?
5. **Access and governance**: recheck source ownership, stale summaries, tool identities, grants, worker limits and retention. Propose revoking retired access before removing its configuration.
6. **Foundation version**: summarise relevant changes since the recorded version from the [changelog](CHANGELOG.md); propose only those that serve this instance.
7. Approve, generate, verify and deliver as above; update the Architecture record and set the next review date.
