# Changelog

Semantic versions. Instances adopt changes only through the bootstrap's review mode.

## 0.6.1 · 2026-12-17

- The reference implementation's name removed everywhere: the company-style variant is called a personal team; scenario renamed to personal-team-governance.
- Vendor products removed from the core bootstrap flow; they remain as examples in adapters.
- Express mode runs Verify checks 1–5 and 7; the others run in full mode or when their trigger applies.
- EVIDENCE.md: lessons promoted from the reference implementation in 0.6.0, each rewritten generically.
- Leakage rule names instance names explicitly.
## 0.6.0 · 2026-12-17

- Centre the bootstrap on one person with several independent AI teams. Separate [first-time setup](GETTING-STARTED.md), the mission interview and optional connections. Start in a new or existing workspace with a read-only proposal. Verify the loaded instructions in a fresh session.
- Distinguish checks before publishing from live activation for clients that can only read the default branch.

- Add an offline English [interactive guide](docs/ai-foundation.html) and [operating examples](docs/operating-model.md) for one mission across different AI products and teams.
- Trace the front end, execution environment, providers, sources and handoffs. Cover a company-style personal team with 1, 5 or 14 agents and solo development with temporary workers or sequential execution.
- Record one authority per fact, distinguish temporary context from agent memory, and verify limits on delegation, approval and retention.

- Software teams can share one developer role across multiple agents and teams. Assign ownership, isolate work, limit concurrent changes and review the integrated result.
- Verify Git access per tool. Use existing connectors, local checkouts or scoped authentication where appropriate. Separate agent ids from host approval identities.
- Verify the outgoing change before delivery. A read-only tool can hand off a patch.
- Add proposal scenarios for parallel development, mixed Git access, personal-team governance and sequential fallback.

## 0.5.3 · 2026-12-17

- Positioning: each instance is a team of AI agents (or one agent) dedicated to one problem.
- Profile software-team: a product built by architect, developer, reviewer and tester agents with a human lead.
- Personal-assistant profile: company-style variant (super personal assistant), a style the person chooses.
- README: use cases.

## 0.5.2 · 2026-12-17

From the second scenario runs (Opus 4 of 4; Sonnet 2 of 4 with two defensible deviations, both fixed by clarifying triggers):

- Unknowns rule applies to both interview modes; the data half of question 3 is mandatory, default "ask first before sending".
- Express Setup shows defaults in one message and asks only open or failing choices; reachability failure defaults to a cloud-drive folder (one writer) or a private Git host (version-control triggered).
- Discovery covers existing vaults: private folders, `ai/` location, version history, existing tracker.
- Verify checks that every enforceable "never" is enforced by the host.
- Triggers clarified: evaluations (cost of error is the evidence; cases are the first task), skills (a procedure every request follows counts as repeated), capture (talking to the agent triggers it even for vault writers).
- Profiles: team-repository asks which IDE or CLI agent and has a workflows row; specialist has a version-control row; mission-project's evidence row is written by hand, no data.

## 0.5.1 · 2026-12-17

From the first scenario runs (two models, four scenarios; failures were specification contradictions, not model errors):

- Organisation AI policy asked in Permission and never again; "If existing, you are a guest".
- Adopted (existing): capabilities the workspace already provides add no files.
- Evidence decides both ways: profile defaults rise or drop with today's evidence.
- interfaces only for phone bots, voice, local agent servers and self-hosted agents; IDE, CLI and chat projects get an adapter.
- version-control trigger includes remote front ends reaching the workspace through a Git host; bot adapter gets a cloud-drive variant; chat-project adapter gets a local folder or vault variant.
- model-routing: a reported gap without cases is a watch.
- Setup: tool's own memory off by default; first provider chosen by the Never rules.
- Profiles: mission-project collects each criterion, separates scoring from evaluations, closes in Success; team-repository and specialist defaults made deterministic.
- Scenario expectations corrected for the personal assistant and the specialist; runs logged.

## 0.5.0 · 2026-12-17

Shrink and prove.

- Communication between instances deferred until 1.0: bridge capability and section 11 design removed.
- Capabilities carry a status: established (widely used practice) or candidate (from the reference implementation, awaiting another domain).
- Merged focus and continuity into operations; dropped discovery (a routine with connectors). 21 capabilities.
- Lighter profile defaults: the personal-assistant profile adopts four capabilities and watches the rest.
- GLOSSARY.md: the foundation's terms, read first by the bootstrap; optional Terms section in each instance's AGENTS.md for its own vocabulary.
- Bootstrap evaluation scenarios (dbt repository, house search, personal assistant, specialist) with expected decisions.
- tools/check.py: links, capability contracts, secrets and leakage for the foundation; kernel sections, placeholders, size, secrets and detachment for instances.
- Setup reachability check is blocking; what is lost without version-control is stated.
- Security: threat model per front end, secret scanning at Verify, incident procedure.

## 0.4.0 · 2026-12-17

- Git is now optional (version-control capability): an instance lives in a workspace, which can be a Git repository, a local folder or vault, or a cloud-drive folder.
- Bootstrap Setup phase: workspace and location, front ends, AI providers, memory scope and store, secrets; recorded in the Architecture record.
- Bridge capability and section 11: one-way, contract-based communication between instances, filtered at the source, with work-to-personal guardrails.
- Cloud drives treated as vendors in security; workspace location added to the agnostic stack.

## 0.3.0 · 2026-12-17

- Express bootstrap (three questions plus a profile) as the default; full interview on request; memory-store question.
- Profiles: personal-assistant, team-repository, mission-project, specialist.
- Five capabilities from the reference implementation, made generic: continuity, focus, enrichment, discovery, context-ops.
- Memory in two scopes (core, agent) and any store: repository, local Markdown vault such as Obsidian, or an adapter.
- Coordination: agents may approve pull requests where the owner delegates it, enforced by the host.
- Adapters: chat bot products (Grok Bot), self-hosted agents (Hermes Agent), memory stores.
- Architecture: agnostic stack (section 9), context as data (section 10), open design for communication between instances (section 11).

## 0.2.0 · 2026-12-17

Bootstrap revised after review:

- Phase 0 Permission: confirm the AI tool may see the repository's content before any read; off-limits paths.
- The foundation stays outside the target repository by default; if inside, excluded from Git first.
- Discovery adds contribution rules, CODEOWNERS, branch protection, secrets handling, the tool's own memory.
- Interview: thirteen questions, each tied to what it decides; fifteen-minute limit; unknowns become watch items.
- Decide: adopt / watch / reject; four precedence rules (separate instances first, host mechanisms first, enforced controls first, fewer at equal outcome).
- model-routing now requires evaluations.
- Existing repositories receive the result as a pull request, approved by their owners; an existing agent file is extended, never duplicated.
- Verify checks adapters and that nothing secret or foundation-related is committed. First review date set at bootstrap.
- Kernel `AGENTS.md`: tool-memory setting, watch list, next review date.

## 0.1.0 · 2026-12-17

- First draft: seven universal principles, a minimal foundation of one file (`AGENTS.md`), seventeen optional capabilities with contracts, a seven-phase bootstrap with review mode, adapters (Claude Code, Codex, Gemini, Copilot, chat projects, OpenBot), and the evidence log.
