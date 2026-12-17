# Glossary

The terms of the foundation. The bootstrap reads this first; every file uses these words in these meanings. An instance's own vocabulary goes in the Terms section of its `AGENTS.md`, never here.

| Term | Meaning |
| --- | --- |
| **Foundation** | This method: principles, kernel, capabilities, profiles, adapters, bootstrap. It never runs and holds no data. |
| **Instance** | One AI-native environment created from the foundation, for one mission. Sovereign: it shares nothing with other instances and does not depend on the foundation at runtime. |
| **Workspace** | Where an instance's files live: a Git repository, a local folder, a local vault (such as Obsidian) or a cloud-drive folder. |
| **Greenfield / existing** | An empty workspace, or one that already holds work (code, docs, notes) the bootstrap must respect. |
| **Mission** | Why an instance exists, what is out of scope, and what success looks like. |
| **Principal** | A person the instance serves. Usually one. |
| **Owner** | Who decides about the instance and approves changes to its rules. Often the principal; in an organisation, the team or the organisation. |
| **Agent** | An AI acting in the instance through some front end. Without roles, there is one. |
| **Role** | A named agent with its own purpose, scope and permissions (the roles capability). |
| **Kernel** | The minimal foundation: `AGENTS.md` with its required sections, plus adapters for the tools in use. |
| **`AGENTS.md`** | The one required file, at the workspace root: mission, users and owners, context map, boundaries, ways of working, success, architecture record, optional terms. |
| **Context map** | The table in `AGENTS.md` that says where knowledge lives. Links, never copies. |
| **Core memory** | The instance's shared, curated knowledge, reached through the context map. Changed only with an owner's approval. |
| **Agent memory** | What one agent learned from its work; written by that agent only (the memory capability). |
| **Boundaries** | What agents do alone, what they ask first, what they never do, including data that must not leave. |
| **Capability** | An optional, independent, removable building block with a trigger, a contract, a cost and a removal path. |
| **Trigger** | The requirement, with evidence, that justifies adopting a capability. |
| **Adopt / watch / reject** | The three decisions per capability: adopted with evidence today; watched with the observable that would flip it; rejected with a reason. |
| **Established / candidate** | Capability status: a widely used practice, or one that originated in the reference implementation and awaits an instance in another domain. |
| **Profile** | A starting proposal of capabilities and express questions for a common kind of instance. Never binding. |
| **Bootstrap** | The procedure an agent follows to create or review an instance: Permission, Discover, Understand, Setup, Decide, Approve, Generate, Verify, Detach. |
| **Express / full** | Bootstrap interview modes: three universal questions plus a profile, or the full question set. |
| **Setup** | The bootstrap phase that fixes workspace and location, front ends, AI providers, memory and secrets. |
| **Review mode** | Re-running the bootstrap on an existing instance to add, remove or update capabilities and adopt foundation changes. |
| **Architecture record** | The section of `AGENTS.md` that records the foundation version, setup, and adopted, watched and rejected capabilities with reasons. |
| **Adapter** | A thin pointer that makes a tool or product read the instance's files. Behaviour is never defined inside a product. |
| **Front end** | Where people talk to agents: IDE or CLI agent, chat project, phone bot, local agent server, voice. |
| **Provider / backend** | Who supplies the model. Named only in the runtime table when model-routing is adopted. |
| **Store** | Where memory lives, inside or outside the workspace, always as plain text. |
| **Reference implementation** | The first instance, built before the foundation, used as evidence, never as specification. |
| **Leakage** | Any domain word, data, name or decision from an instance appearing in the foundation. Always a defect. |
