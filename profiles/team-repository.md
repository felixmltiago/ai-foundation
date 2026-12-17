# Profile: team repository

For an existing or new repository a team works in: a data project (for example dbt), an application, a documentation or knowledge-base repository. The instance belongs to the organisation.

**Express questions:** Which AI tools does policy allow on this repository (skip if answered in Permission)? Which IDE or CLI agent will the team use (decides the adapter)? What should the AI help with first (writing, reviewing, documenting, onboarding)? Which commands prove a change is good?

| Capability | Default | Why |
| --- | --- | --- |
| version-control | Adopted (existing) | Git, pull requests and CI are already there |
| skills | Adopt two or three | The tasks the team repeats |
| evaluations | Adopt: the existing tests and checks | The host's mechanism first |
| coordination | Adopt: the existing pull-request flow; verify branch protection enforces human review; reviewer agent only if the team wants it | Many writers |
| context-tiering | Adopt if the repository is large | Read only what the task needs |
| context-ops | Watch | When docs and summaries start drifting |
| roles | Watch | Until review volume shows a dedicated reviewer would help |
| connectors | Adopt read-only where needed (warehouse, CI status) | Least privilege |
| memory | Reject; watch only if the same correction recurs | The repository, pull requests and decision records already are the memory |
| workflows | Reject: the review gate is the pull-request flow and branch protection | Host mechanism first |
| routines, interfaces, hierarchy, capture, operations, enrichment, lifecycle, feedback-loop, usage-budget, model-routing, privacy-zones | Reject by default; watch only with a named observable | Add on evidence |
