# AI-native foundation

**Define the foundation once. Instantiate intelligence anywhere. Own each instance independently.**

A minimal, domain-agnostic foundation for turning any repository (an existing dbt project, a team's codebase, a personal assistant, a research project, a niche specialist) into an AI-native environment. It is a method, not a system: it never runs and holds no data. Each repository it bootstraps is fully independent: no shared memory, credentials, orchestrator or runtime link back here.

| Part | What it is |
| --- | --- |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Principles, minimal foundation, capabilities, bootstrap, implementations, security, evaluation |
| [BOOTSTRAP.md](BOOTSTRAP.md) | The procedure an AI agent follows to create or review an instance |
| [kernel/AGENTS.md](kernel/AGENTS.md) | The one required file every instance gets |
| [capabilities/](capabilities/) | Seventeen optional, independent, removable capabilities, each with a trigger and a contract |
| [adapters/](adapters/) | Thin pointers for Claude Code, Codex, Gemini, Copilot, chat projects and OpenBot |
| [EVIDENCE.md](EVIDENCE.md) | What each instantiation taught, without data |

## Use it

1. Copy this repository's contents into the target repository as `.bootstrap/` (or give your agent read access to it).
2. Open your AI agent in the target repository and say: **"Run .bootstrap/BOOTSTRAP.md."**
3. Answer its questions. Approve or cut its proposal. It writes the files, verifies them and removes `.bootstrap/`.

Works for empty (greenfield) and existing repositories; in an existing one it changes nothing without approval and adds its files under `ai/` plus `AGENTS.md`.

## Status

0.1.0, a draft for review. One reference implementation (built before the foundation) as evidence; the first bootstrap on an existing repository is next.
