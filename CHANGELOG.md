# Changelog

Semantic versions. Instances adopt changes only through the bootstrap's review mode.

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
