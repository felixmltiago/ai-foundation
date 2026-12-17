# Architecture

Version 0.5.0 · draft for review

**Define the foundation once. Instantiate intelligence anywhere. Own each instance independently.**

The foundation creates **teams of AI agents, each dedicated to one problem** (or a single agent when that is enough). The foundation itself is not a system. It never runs, holds no data, chooses no model and has no agents. It is a method: a few universal principles, one required file, a catalogue of optional capabilities, adapters, and a bootstrap that turns a mission into an AI-native **workspace**: a Git repository, a local folder, a local vault (such as Obsidian) or a cloud-drive folder. Git is a capability, not a requirement. Every instance it produces is sovereign: no shared memory, credentials, orchestrator, communication or runtime dependency on the foundation.

Design test, applied to every part below: *would this still make sense if the reference implementation had never existed?*

## Contents

Terms used throughout are defined in [GLOSSARY.md](GLOSSARY.md).

1. [Universal principles](#1-universal-principles)
2. [Minimal foundation](#2-minimal-foundation)
3. [Optional capabilities](#3-optional-capabilities)
4. [Bootstrap methodology](#4-bootstrap-methodology)
5. [Independent implementations](#5-independent-implementations)
6. [Security and isolation](#6-security-and-isolation)
7. [Evaluation and evolution](#7-evaluation-and-evolution)
8. [What was challenged from the reference implementation](#8-what-was-challenged-from-the-reference-implementation)
9. [Agnostic stack: front ends, providers, stores](#9-agnostic-stack-front-ends-providers-stores)
10. [Context as data](#10-context-as-data)
11. [Deferred: communication between instances](#11-deferred-communication-between-instances)

---

## 1. Universal principles

Seven principles hold for every instance, from a one-file niche specialist to a thirty-agent team. Anything that does not hold for all of them is a capability, not a principle.

| # | Principle | Means | Fails when |
| --- | --- | --- | --- |
| P1 | **Mission before mechanism** | An instance states its purpose, its users and what success looks like before any agent, tool or model is chosen. | Architecture is picked first and a purpose found for it later. |
| P2 | **Context is owned and portable** | What an AI must know lives as plain, human-readable text in a workspace the owners control: a Git repository, a local folder or vault (such as Obsidian), a cloud-drive folder, or another store through an adapter. Any model can read it. Vendor memory is a cache. | Knowledge sits only in a chat history, a vendor's memory feature or someone's head. |
| P3 | **Minimal by default, justified by requirement** | An instance starts with the minimal foundation. Every capability added names the requirement it serves and its cost, and is recorded. | Capabilities are added because they exist, or because another instance has them. |
| P4 | **Humans own consequences** | Each instance draws an explicit boundary: what the AI does alone, what needs a human, what it never does. | The boundary is implicit, or set by whichever tool is in use. |
| P5 | **Vendor-neutral by construction** | Instructions are written once in neutral files; each platform gets a thin pointer. Changing a model or tool is configuration, never a rewrite. | Behaviour is defined inside one product's settings. |
| P6 | **Sovereign instances** | The foundation is copied, never linked. Instances share nothing at runtime and never communicate. | An instance needs the foundation, or another instance, to work. |
| P7 | **Verified outcomes** | Each instance says how it will know it works and checks it. Unused capabilities are removed. | Activity is measured instead of results, or nobody checks. |

These are deliberately not principles: multiple agents, memory per agent, a hierarchy, scheduled routines, Git as a memory store, model routing, lifecycle management, multiple providers. Each is useful somewhere and wrong somewhere else.

## 2. Minimal foundation

**One required file: `AGENTS.md` at the root of the instance workspace** (a repository, a local folder or vault, or a cloud-drive folder). It is the cross-vendor convention most coding and chat agents already read. A single capable model reading this file, inside a repository, is a complete instance.

Required sections ([template](kernel/AGENTS.md)):

| Section | Answers | Principle |
| --- | --- | --- |
| Mission | Why this instance exists; what is out of scope | P1 |
| Users and owners | Who it serves; who decides; who may change this file | P1, P4 |
| Context map | Authoritative source per fact, owner, readers, writers and freshness check | P2 |
| Boundaries | Alone / ask first / never, data limits, controls, approvers and evidence | P4 |
| Ways of working | Tone, language, conventions, definition of done | P1 |
| Success | How outcomes are measured and when they are reviewed | P7 |
| Architecture record | Foundation version, setup, capabilities adopted, watched and rejected, each with its reason | P3, P6 |
| Terms (optional) | The instance's own vocabulary: names that mean something specific here | P2 |

Plus, only for platforms actually in use, a thin adapter (for example `CLAUDE.md` containing `@AGENTS.md`). See [adapters](adapters/).

**Core memory** is what the context map points to: the instance's shared, curated knowledge (for a person, who they are and what they want; for a team, architecture and conventions). Every instance has it. **Agent memory**, what each agent learns, is the optional memory capability.

What the minimal foundation deliberately does **not** include: roles, memory files, a router, schedules, folders, a specific VCS workflow, a model choice. When `AGENTS.md` grows past what one file holds well, sections move to files that it links (`ai/context.md`, `ai/boundaries.md`); that split is a layout choice, not a capability.

### Greenfield and existing repositories

| | Greenfield | Existing repository |
| --- | --- | --- |
| `AGENTS.md` | Created | Created, or an AI-native section added to an existing one with the owners' approval |
| Context | Written by the bootstrap from the interview | **Mapped, not copied**: links to the README, docs, schemas, model definitions, CI config already there |
| Conventions | Proposed | **Discovered** from the code and tooling, then confirmed |
| Footprint | Whatever the instance needs | Additive only: no existing file is changed without explicit approval; new files go in one place (`ai/`) |

## 3. Optional capabilities

Complexity is **modular, not hierarchical**: capabilities are independent, picked à la carte, with no levels to climb. A single-agent instance may use evaluations, model routing and routines; a multi-agent instance may use none of them.

Each capability has its own contract in [capabilities/](capabilities/): trigger, not needed when, what it adds, contract, cost, how it composes, how to remove it.

| Capability | Trigger: the requirement that justifies it | Main cost | Requires |
| --- | --- | --- | --- |
| [roles](capabilities/roles.md) | Distinct responsibilities that need different context, permissions or voice | Coherence across role files | — |
| [memory](capabilities/memory.md) | Learnings from interaction must persist and are not already captured in the repo's own docs | Curation; stale memory misleads | — |
| [skills](capabilities/skills.md) | The same procedure is done three or more times | Maintenance as tools change | — |
| [workflows](capabilities/workflows.md) | Multi-step work with handoffs or approval gates | Rigidity | — |
| [evaluations](capabilities/evaluations.md) | Errors are costly, outputs are reused, or models change | Writing and keeping cases | — |
| [model-routing](capabilities/model-routing.md) | Different tasks are served measurably better or cheaper by different models, or limits and policy force it | A script, accounts, more failure modes | evaluations |
| [routines](capabilities/routines.md) | Work must happen without being asked | Usage, noise, a host that runs them | — |
| [connectors](capabilities/connectors.md) | The mission needs data from, or actions in, external systems | Credentials, attack surface | — |
| [capture](capabilities/capture.md) | Users give information conversationally that must land in files | Triage | — |
| [coordination](capabilities/coordination.md) | More than one writer (humans or agents) changes the same workspace | Rules and conflicts | — (pull requests need version-control) |
| [privacy-zones](capabilities/privacy-zones.md) | More than one principal, with matters private to some | Access discipline | — |
| [hierarchy](capabilities/hierarchy.md) | Many roles need aggregation, escalation or one voice to the user | Latency, overhead | roles |
| [lifecycle](capabilities/lifecycle.md) | Roles are added and retired often enough to need a process | Process | roles |
| [feedback-loop](capabilities/feedback-loop.md) | Users react to outputs and preferences must shape behaviour | Logging discipline | — |
| [usage-budget](capabilities/usage-budget.md) | Usage limits or cost matter | Logging | — |
| [interfaces](capabilities/interfaces.md) | Users work outside the repository's tools (phone, chat, voice, a local agent server) | A product to configure per user | — |
| [context-tiering](capabilities/context-tiering.md) | The context is too large to load whole on every request | Rules about what to read | — |
| [operations](capabilities/operations.md) | More open matters than the principal can act on, or work that spans sessions and tools | Upkeep; end-of-session discipline | — |
| [enrichment](capabilities/enrichment.md) | The core context has gaps and the principal answers questions rather than writing docs | The principal's time | — |
| [context-ops](capabilities/context-ops.md) | The store grows, has several writers, or has derived summaries | Checks and rules | — |
| [version-control](capabilities/version-control.md) | Several writers, review before changes land, CI, or precise history | Tooling; harder for phone front ends | — |

Each capability carries a **status**. *Established*: a widely used practice outside this project (subagents, skills, evaluations, version control, CI, scheduled jobs, connectors). *Candidate*: it originated in the reference implementation and enters the stable catalogue only when an instance in a different domain needs it.

Rules of composition:

- **Default is none.** The bootstrap starts from zero capabilities and adds only what a requirement triggers. A capability whose trigger may become true later is put on **watch** with the observable that flips it.
- **Requirements are hard only where logic demands it**: hierarchy and lifecycle need roles; model-routing needs evaluations, because routing without evidence is guesswork (the reference build assigned models by judgement and could not tell which was better). Everything else is a recommendation.
- **Every capability is removable.** Its file says what to delete and what to keep.
- **Instance-specific content never enters a capability file.** Capability files are contracts; the instance fills them.

## 4. Bootstrap methodology

The bootstrap is the product. Any capable agent runs it inside the target repository by following [BOOTSTRAP.md](BOOTSTRAP.md). It understands before it proposes, and proposes before it writes.

```
Permission → Discover → Understand → Setup → Decide → Approve → Generate → Verify → Detach
```

| Phase | Does | Output |
| --- | --- | --- |
| Permission | Confirms this AI tool may see this repository's content, and which paths are off-limits | Go or stop |
| Discover | Greenfield or existing; scans an existing repo read-only (README, contribution rules, build and test commands, CI, CODEOWNERS, existing agent files, data tooling such as `dbt_project.yml`, secrets handling) | Summary of at most eight lines |
| Understand | At most fifteen minutes, one question at a time, fourteen questions each tied to what it decides; skips what discovery answered; unknowns become watch items | Requirements list |
| Setup | Fixes the stack with the user: workspace and location (Git, local folder or vault, cloud drive), front ends, execution environment, providers, source ownership, memory store and sync, where secrets live | Setup record; adapters to generate |
| Decide | From `AGENTS.md` alone, each capability is adopted (evidence today), watched (observable named) or rejected (reason); four precedence rules: separate instances first, host mechanisms first, enforced controls first, fewer at equal outcome | Proposal: `AGENTS.md` draft, adopted / watch / rejected, footprint, first review date |
| Approve | An owner approves, edits or cuts the proposal | Approved design |
| Generate | Writes `AGENTS.md`, the files of each adopted capability, adapters for tools in use; prepares an additive patch for an existing repository | Files |
| Verify | Answers three questions from the files alone, stops at one boundary, adapters load, one evaluation case if adopted, nothing secret or foundation-related committed | Pass or fix |
| Deliver | Deliver the verified changes by pull request where authorised or hand off the patch to an authorised writer | Pull request, commit, files or handoff |
| Detach | Removes the bootstrap copy; records the foundation version in the architecture record | A sovereign instance |

**Express mode** is the default for speed: three universal questions (what for, who and where, what must never happen), then a [profile](profiles/) (personal assistant, software team, team repository, mission project, specialist) supplies a starting proposal and targeted questions. Repository and agents are initialised in minutes; the gaps are filled later by the enrichment capability, which proposes short interviews when answers show missing context. The full interview remains available.

The same procedure in **review mode** re-checks an existing instance: are the triggers still true, which capabilities to add or remove, and which foundation changes to adopt.

## 5. Independent implementations

Illustrations of what the bootstrap would choose. Every row is a separate repository, owned separately, sharing nothing.

| Instance | Shape | Capabilities chosen | Notable rejections |
| --- | --- | --- | --- |
| Existing dbt repository | One agent, in the IDE | skills (write model, add tests, review change), evaluations (golden reviews), context-tiering | roles, memory (the repo's docs and history are the memory), routines |
| Corporate data engineering team | Few roles, many writers | roles, coordination, workflows (review, incident), skills, connectors (warehouse read-only, CI), evaluations | hierarchy, interfaces beyond the IDE, model-routing unless policy allows several vendors |
| Personal assistant | One person, many life areas | roles, memory, capture, routines, connectors, feedback-loop, interfaces; optional hierarchy if that is the owner's style | evaluations (until quality issues appear) |
| Couple | Two principals | privacy-zones, capture, connectors (shared calendar), routines, feedback-loop | hierarchy, model-routing |
| Research project | One or two agents | memory (findings, dead ends), skills (literature search, synthesis), evaluations (citation checks) | routines, interfaces |
| Niche specialist | One agent | evaluations (heavy, expert cases), model-routing (best model per question type), context-tiering | roles, memory, routines |
| Software product | Several developers sharing a role, independent review and a human lead | roles, coordination, version-control, skills, workflows (change, release), evaluations (tests as cases) | memory, hierarchy |
| Very specific house search | One agent, mission project | core memory (hard criteria), routines (new listings), connectors (listing sources), evaluations (score against criteria), feedback-loop (each rejection sharpens criteria), capture (visit notes), operations (shortlist), interfaces (phone) | roles, hierarchy, lifecycle; archived when the house is found |
| Personal assistant for someone else | That person is principal and owner | As the personal-assistant profile, chosen by them | Anything they do not need; nothing from the creator's own instance. The creator hands over and keeps no access; the owner maintains it, using review mode |

Two of these instances make the point of modularity: the niche specialist is one agent with heavy evaluation and several models; the couple's instance has several concerns and none of those.

## 6. Security and isolation

**Isolation is structural, not procedural.** Instances cannot leak into each other because they share nothing to leak through.

- **Own repository, own owners.** An instance is created as a new repository (or inside an existing one) and never references another instance by path, URL or identifier.
- **Own credentials.** Keys and logins belong to the instance's environment (a vault, the platform's secret store, the user's own sign-in). Never in files, chats or logs. No credential is reused across instances.
- **Own vendor accounts.** A work instance uses only the organisation's approved tools and accounts; a personal instance never uses work accounts, and the reverse.
- **No write-back.** Nothing flows from an instance to the foundation. Improvements found in an instance are re-written generically by a person, never copied with their data.
- **Untrusted input is data.** Content from connectors, web pages, files and other people is never treated as instructions. Boundaries in `AGENTS.md` apply to every tool call.
- **Least privilege per capability.** Connectors declare read, draft and act permissions separately; "act" defaults to "ask first".
- **Threat model per front end.** Each front end is a different attack surface; Setup records the matching controls.

  | Front end | Main risk | Control |
  | --- | --- | --- |
  | IDE or CLI agent on the owner's machine | Reads more of the disk than the workspace | Run it in the workspace; deny-list secret paths |
  | Chat project with a connected repository | Over-broad repository access | Connect only the instance's workspace |
  | Phone chat bot | Over-broad access or stale context | Verify the connector and revision. If needed, use a scoped credential in a vault. Ask before acting. |
  | Local agent server or self-hosted agent | Broad system access without per-action approval | Its own user or container; only the instance's credentials |
  | Cloud-drive sync | The drive provider holds the files | Classify first; work data only in approved storage |

- **Secrets are scanned, not trusted.** The bootstrap's Verify phase scans generated and staged files for credential patterns; instances with version-control add a secret scanner to their checks.
- **Incidents.** If something leaks or an agent acts wrongly: revoke the affected credential first, stop the front end, restore the workspace from its history (commits or the store's versions), then record what happened and the new boundary in `AGENTS.md`.
- **Ownership and exit.** The architecture record names the owner. A work instance belongs to the organisation and can outlive its creator; a personal instance never depends on an employer.
- **Cloud drives are vendors too.** Syncing a workspace to a cloud drive gives that provider the files; classify before choosing, and keep work data in the organisation's approved storage only.
- **One principal by default.** Most instances serve one person with several agents. With version-control, agents may review and approve each other's pull requests where the owner delegates it in Boundaries, enforced by the host (branch protection, required reviewers, path rules); changes to core memory, boundaries or connectors stay with the person.
- **Data classification lives in Boundaries.** What may be sent to which vendor is decided per instance, before any connector is added.

## 7. Evaluation and evolution

### Of an instance

- **Outcomes**: the Success section defines measures and a review date. Activity metrics (messages, agents, files) are never success measures.
- **Capability review** (bootstrap review mode): each adopted capability is kept only if its trigger is still true and it is used. Removal is normal, not failure.
- **Model and tool changes**: with evaluations adopted, a new model or tool must pass the cases before it replaces the current one. Without them, the owner judges on a few real requests.

### Of the foundation

- **Semantic versions**, a changelog, and no automatic propagation: each instance adopts changes in review mode, at its own pace, or never.
- **The foundation's own test**: instantiate it in contexts that differ from each other and from the reference implementation. Record each in [EVIDENCE.md](EVIDENCE.md) (context type, capabilities chosen and rejected, time to first useful answer, files generated, whether anything domain-specific leaked into the foundation).
- **Admission rule for new capabilities**: a capability enters the catalogue only after at least two instances in different domains needed it. One instance's need is that instance's custom file.
- **Removal rule**: a capability that no instance adopts for a year is retired.
- **Leakage check** on every change: the foundation must contain no domain words, data, names or decisions from any instance. `tools/check.py` checks links, capability contracts, secrets and leakage terms kept outside the foundation.
- **The bootstrap is evaluated** with [scenarios](evaluations/scenarios/): given a user's answers, the proposal must reach the expected adopt, watch and reject decisions, on at least two models, after every change to the bootstrap, a profile or a trigger.

## 8. What was challenged from the reference implementation

The reference implementation is a multi-agent personal assistant run as a company, live since December 2026. It is evidence of what can work, not a specification. Each of its abstractions was re-decided:

| Reference abstraction | Decision | Why |
| --- | --- | --- |
| Company hierarchy (board, C-level, heads) | **Optional** (hierarchy) | An owner's style. A dbt repo or a niche specialist gains nothing from it. |
| A memory file per agent | **Optional** (memory), scope chosen per instance | Many instances have one agent, or their repository already is the memory. |
| Git as the memory store | **Optional** (version-control) | A local folder, vault or cloud-drive folder is a valid workspace. Git is adopted for several writers, review or CI. |
| Interface/brain split with a router | **Optional** (model-routing, interfaces) | Not validated end to end in the reference build; unnecessary for single-tool instances. |
| Levels 0 to 4 of complexity | **Dropped** | Complexity is modular, not a ladder. |
| Autonomy levels 0 to 4 | **Simplified** to alone / ask first / never | Three states cover every instance; finer levels are an instance policy. |
| Write zones and proposals | **Optional** (coordination) | Only needed with several writers. |
| Scheduled routines and briefings | **Optional** (routines) | Many instances only act when asked. |
| Role lifecycle (postings, votes, archive) | **Optional** (lifecycle) | Needed only where roles change often. |
| Derived one-page brief, operating manual, goals files | **Instance content** | Domain artefacts of a personal assistant, not foundation. |
| Word caps, quiet hours, decision cards | **Instance policy** | Good rules for one owner; meaningless for a repository. |
| One source per fact, link instead of copy | **Kept** inside P2 | Holds in every context; it is why existing repos are mapped, not copied. |
| Read intent, not words | **Kept** as a default in the `AGENTS.md` template's ways of working | Holds wherever humans write requests. |
| Credentials never in the system; human approval for consequences | **Kept** as P4 and section 6 | Holds everywhere. |
| Canon (core profile) and its incremental interviews | **Kept** as core memory plus the enrichment capability | Every instance has core knowledge; interviews are optional. |
| Now fronts, open loops, done log, session handoff | **Candidate** (operations) | Valuable wherever attention is scarce or work spans sessions; a team tracker replaces it in repositories. |
| Radar of discoveries | **Dropped** as a capability | A routine with connectors and a cap; not a structure of its own. |
| Temporary specialist agents with an end date | **Optional** (part of lifecycle) | Useful for time-boxed goals. |
| One source per fact, derived summaries, retention, size caps, watermarks | **Kept** as the context-ops capability and section 10 | Data-engineering discipline that holds for any growing store. |
| The one private bridge between two areas | **Deferred** (section 11) | Communication between instances is out of scope until there is evidence. |

What the reference build proved, and what it did not, is logged in [EVIDENCE.md](EVIDENCE.md).

## 9. Agnostic stack: front ends, providers, stores

During Setup, trace one request from the user to a verified result. An AI application can provide both conversation and execution. Alternatively, a bot can pass work to a separate runtime. Check the actual route before relying on delegation. See [operating model](docs/operating-model.md) and [adapters](adapters/).

| Layer | Examples | Rule |
| --- | --- | --- |
| Front end (where people talk) | IDE and CLI agents, chat projects, phone chat bots (Grok Bot), local agent servers (OpenBot), self-hosted agents (Hermes Agent), voice apps | A thin pointer to the instance; behaviour never defined inside the product |
| Execution environment | Built-in assistant, local host or separate runtime | Verify available tools, identity and isolation. Use sequential steps when delegation is unavailable. |
| Model provider | An approved hosted service or local model | Record allowed providers in Setup. Use a routing table only when model-routing is adopted. |
| Memory (where context lives) | The repository, a local Markdown vault (Obsidian), another store through an adapter | [memory-stores.md](adapters/memory-stores.md); plain text, one source per fact |
| Workspace location | Local only, a Git host, or a cloud drive (Google Drive, OneDrive, iCloud, Dropbox) | Cloud sync means that vendor holds the files: classify data first; work data only in the organisation's approved storage; phone and server front ends need the workspace reachable (cloud folder, Git host or a sync) |

**Parallel development.** A role defines responsibilities. A roster maps multiple agents to a role. An assignment defines one owner's work. Several teams can serve one product with shared integration checks. The [software team profile](profiles/software-team.md) covers planning, review capacity and conflict resolution. A team requires people or an execution environment to start its agents.

**Access.** Pick the [Git access route](adapters/git-access.md) separately from the role and model. Verify the actual host identity, especially when several tools share an account. A reviewer using the author's identity can advise but cannot independently approve.

**One interface, several workers.** The lead selects only relevant workers, limits context and permissions, checks returned evidence and reports unresolved risks. The [Life OS example](profiles/personal-assistant.md#life-os) scales from a single assistant to fourteen agents through one conversation. Team size alone requires neither a new provider nor a hierarchy.

## 10. Context as data

The context map names one owner and authoritative source for each important fact. A source may be external. A cached briefing never overrides the current record. The owner approves any change to shared rules. See the [memory contract](capabilities/memory.md).

An instance's context is a dataset that agents read and write. The disciplines of data engineering apply, scaled to the instance (the [context-ops](capabilities/context-ops.md) capability makes them explicit):

| Data-engineering practice | Applied to context |
| --- | --- |
| Layers (raw → curated → marts) | Inbox and captures → core memory (curated, approved) → derived summaries (regenerated, never edited by hand) |
| Single source of truth | One source per fact; everything else links to it |
| Contracts and schemas | Required sections per file type (agent, memory, skill, capability) |
| Lineage | Every change attributed to its writer and tool (commits with version-control; otherwise the store's version history or a change log file) |
| Incremental processing | Agents read only what changed since their watermark |
| Data quality tests | Broken links, size caps on the always-read tier, stale files, duplicated facts |
| Retention | Archive by default; delete only with an owner's yes |
| Observability and cost | Usage logged per call or routine; reviewed on a cadence |

## 11. Deferred: communication between instances

Out of scope until 1.0. Instances do not communicate; isolation is the default and the safest property. If several instances later need to exchange information, it will be designed as an optional capability from evidence of real need, with the same rules as everything else: opt-in by both owners, no orchestrator, no shared memory or credentials, no runtime dependency.
