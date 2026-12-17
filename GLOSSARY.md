# Glossary

The terms of the foundation. The bootstrap reads this first; every file uses these words in these meanings. An instance's own vocabulary goes in the Terms section of its `AGENTS.md`, never here.

| Term | Meaning |
| --- | --- |
| **Foundation** | This method: principles, kernel, capabilities, profiles, adapters, bootstrap. It never runs and holds no data. |
| **Instance** | One AI-native environment created from the foundation, for one mission. Sovereign: it shares nothing with other instances and does not depend on the foundation at runtime. |
| **Team** | Agents working together on a mission for a person. The same person can own several independent instances, each with its own team. |
| **Workspace** | Where an instance's files live: a Git repository, a local folder, a local vault (such as Obsidian) or a cloud-drive folder. |
| **Greenfield / existing** | An empty workspace, or one that already holds work (code, docs, notes) the bootstrap must respect. |
| **Mission** | Why an instance exists, what is out of scope, and what success looks like. |
| **Principal** | A person the instance serves. Usually one. |
| **Owner** | Who decides about the instance and approves changes to its rules. Often the principal; in an organisation, the team or the organisation. |
| **Agent** | An AI worker with an id in the instance. Several agents may perform the same role. |
| **Coordinator** | The person or agent that assigns work, checks evidence and returns one result. In a simple instance the assistant does this directly. |
| **Subagent** | A worker started by a capable runtime for a bounded assignment. It gets only the context and tools that assignment permits. |
| **Role** | A reusable description of responsibilities, context and permission limits. One role can serve several agents. |
| **Assignment** | One piece of work with an owner, scope, dependencies and acceptance criteria. |
| **Connector** | An authorised connection to an external system. A Git host can be reached through a connector. |
| **Credential** | What authenticates a connection. A token is one option. Its value stays outside the instance files. |
| **Kernel** | The minimal foundation: `AGENTS.md` with its required sections, plus adapters for the tools in use. |
| **`AGENTS.md`** | The one required file, at the workspace root: mission, users and owners, context map, boundaries, ways of working, success, architecture record, optional terms. |
| **Context map** | The table in `AGENTS.md` that says where knowledge lives. Links, never copies. |
| **Core memory** | The instance's shared, curated knowledge, reached through the context map. Changed only with an owner's approval. |
| **Agent memory** | What one agent learned from its work; written by that agent only (the memory capability). |
| **Source of truth** | The authoritative location for a fact, with a named owner and allowed writers. Operational facts can remain in their source applications. |
| **Working context** | Temporary information for a task. Summaries and briefings derived from it are snapshots. |
| **Governance** | Who may read, act, approve and change the rules, how these limits are enforced, and what evidence is kept. |
| **Boundaries** | What agents do alone, what they ask first, what they never do, including data that must not leave. |
| **Capability** | An optional, independent, removable building block with a trigger, a contract, a cost and a removal path. |
| **Trigger** | The requirement, with evidence, that justifies adopting a capability. |
| **Adopt / watch / reject** | The three decisions per capability: adopted with evidence today; watched with the observable that would flip it; rejected with a reason. |
| **Established / candidate** | Capability status: a widely used practice, or one that originated in the reference implementation and awaits an instance in another domain. |
| **Profile** | A starting proposal of capabilities and express questions for a common kind of instance. Never binding. |
| **Bootstrap** | The procedure an agent follows to create or review an instance: Permission, Discover, Interview, Setup, Decide, Approve, Generate, Verify, Deliver, Detach. |
| **Express / full** | Bootstrap interview modes: three universal questions plus a profile, or the full question set. |
| **Setup** | The bootstrap phase that fixes workspace and location, front ends, execution, providers, memory and secrets. |
| **Review mode** | Re-running the bootstrap on an existing instance to add, remove or update capabilities and adopt foundation changes. |
| **Architecture record** | The section of `AGENTS.md` that records the foundation version, setup, and adopted, watched and rejected capabilities with reasons. |
| **Adapter** | A thin pointer that makes a tool or product read the instance's files. Behaviour is never defined inside a product. |
| **Front end** | Where people talk to agents: IDE or CLI agent, chat project, phone bot, local agent server, voice. |
| **Back end** | The runtime, model services and tools that perform work. The same product can also provide the front end. |
| **Runtime** | The environment that executes tools and, when supported, starts and isolates workers. |
| **Provider** | The service supplying a model to the runtime. |
| **Store** | Where memory lives, inside or outside the workspace, always as plain text. |
| **Reference implementation** | The first instance, built before the foundation, used as evidence, never as specification. |
| **Leakage** | Any domain word, data, name or decision from an instance appearing in the foundation. Always a defect. |
