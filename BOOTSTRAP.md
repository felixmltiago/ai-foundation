# Bootstrap

Instructions for an AI agent. A person starts it by copying this foundation into the target repository as `.bootstrap/` (or giving the agent read access to it) and saying: **"Run .bootstrap/BOOTSTRAP.md."**

You are bootstrapping an AI-native repository. Follow the phases in order. Understand before you propose; propose before you write; write nothing until an owner approves. Read [ARCHITECTURE.md](ARCHITECTURE.md) once for the principles; read a capability file only when you consider that capability.

Modes: **create** (default) builds a new instance; **review** re-checks an existing one (see the end).

## Phase 1 · Detect

Determine, without changing anything:

- **Greenfield or existing.** An empty or near-empty repository is greenfield. Anything else is existing: from here on you are a guest; you change no existing file without explicit approval.
- **For an existing repository, scan read-only:** README and docs; languages and package files; build, test and lint tooling; CI configuration; data tooling (for example `dbt_project.yml`, `models/`, `schema.yml`, `profiles` references); existing AI files (`AGENTS.md`, `CLAUDE.md`, `.cursor/`, `.github/copilot-instructions.md`, `GEMINI.md`); contribution rules; ownership files.
- **Which AI tools are present** in this environment (the one running you included).

Write a five-line environment summary and show it to the user.

## Phase 2 · Understand

Interview the user. **One question at a time.** Skip any question the scan already answered: state what you found and ask only for confirmation. Accept short answers; read intent, not literal words. Stop when you can fill every required section of `AGENTS.md`.

1. **Mission.** What should this AI-native setup achieve here, in one or two sentences? What is explicitly out of scope?
2. **Users and owners.** Who will work with it? Who decides about it, and who may change its rules?
3. **Environment.** Which AI tools and platforms will be used (IDE agent, chat, CLI, a local agent server, phone)? Are some mandated or forbidden by policy?
4. **Constraints.** Which data is sensitive or must never be sent to an AI vendor? Budget or usage limits? Rules from an organisation?
5. **Outcomes.** How will you know in a month that it was worth it? Name one or two measures.
6. **Cadence.** Should it only act when asked, or also on a schedule or on events?
7. **Risk.** What may it do alone, what must it ask first, what must it never do?
8. **Shape.** Is there more than one distinct responsibility, more than one person writing, or more than one principal with private matters? (Ask only if earlier answers suggest it.)

Then list the requirements you derived, each in one line, and ask the user to confirm or correct them.

## Phase 3 · Decide

Start from **zero capabilities**. For each requirement, check the triggers in the capability table of [ARCHITECTURE.md](ARCHITECTURE.md#3-optional-capabilities); open a capability file only when its trigger seems met, and confirm its "not needed when" does not apply.

Produce a proposal with exactly these parts:

1. **`AGENTS.md` outline**: the seven required sections, filled in briefly.
2. **Capabilities adopted**: for each, the requirement that triggers it and its cost.
3. **Capabilities rejected**: every capability in the catalogue not adopted, each with a one-line reason. This list is as important as the first.
4. **Footprint**: every file to be created or changed. For an existing repository: additive only, new files under `ai/`, `AGENTS.md` at the root (or a new section in an existing one).
5. **Adapters**: only for the tools named in Phase 2.
6. **Open questions**, if any.

Prefer fewer capabilities. If two designs meet the requirements, propose the smaller and mention the other in one line.

## Phase 4 · Approve

Show the proposal. Wait for an owner's explicit approval. Apply their edits and cuts. Do not argue for a rejected capability more than once.

## Phase 5 · Generate

- Write `AGENTS.md` from [kernel/AGENTS.md](kernel/AGENTS.md), filled with the instance's content. Fill the **Architecture record** with the foundation version from [VERSION](VERSION), the date, and the adopted and rejected capabilities with reasons.
- For each adopted capability, create the files its contract lists, filled with instance content, never with the capability file's generic text.
- **Context map: link, don't copy.** In an existing repository, point to the files that already hold the knowledge.
- Create adapters from [adapters/](adapters/) for the tools in use only.
- Make one commit or one change request, with a message that summarises the design. Follow the repository's own contribution rules.
- Never write credentials, tokens or personal data into any file.

## Phase 6 · Verify

Run a smoke test in a fresh conversation if the tool allows, or by re-reading only `AGENTS.md`:

1. Answer three questions about the instance (its mission, where some piece of knowledge lives, who approves consequences), using only the generated files.
2. Show that one "ask first" boundary is respected: describe what you would do and where you would stop.
3. If evaluations were adopted, run one case.

Report pass or fail per check, and fix failures before finishing.

## Phase 7 · Detach

- Delete `.bootstrap/` (or tell the user to remove the copy). The instance must not depend on the foundation at runtime.
- Confirm that no generated file links to the foundation, except the version string in the Architecture record.
- Tell the user, in three lines: what was created, what was deliberately left out, when to run review mode.

## Review mode

Run when the Success review date arrives, when something feels heavy, or to adopt a newer foundation version.

1. Read `AGENTS.md` and the Architecture record.
2. For each adopted capability: is its trigger still true, and is it used? Propose removal if not.
3. For each rejected capability: has a trigger become true? Propose adoption if so.
4. Compare the instance's foundation version with the current one; summarise relevant changes from the changelog; propose only those that serve this instance.
5. Approve, generate, verify as above. Update the Architecture record.
