# Profile: software engineering team

For building or maintaining one software product with a team of AI agents and a human lead: the team owns one problem (the product), works in one repository, and ships through pull requests.

**Express questions:** What is the product and what must ship first? Which roles should exist from day one (architect, developer, reviewer, tester, release)? What may agents merge on their own, and what always needs the human lead?

| Capability | Default | Why |
| --- | --- | --- |
| roles | Adopt the roles named (usually architect, developer, reviewer, tester) | Different context and permissions per job |
| version-control | Adopt (or existing) | Every change is a reviewed commit |
| coordination | Adopt: pull requests; agents may approve within the limits the lead sets; branch protection enforces them | Several agent writers |
| workflows | Adopt: change (issue → branch → review → merge) and release | Handoffs between roles with gates |
| evaluations | Adopt: the test suite and CI as cases | Shipping broken code is costly |
| skills | Adopt the procedures every change follows (write tests first, review checklist) | Consistency across agents |
| memory (agent) | Watch: adopt when a role repeats the same mistake | Pull requests and decision records already hold most of it |
| model-routing | Watch: adopt when evaluations show one model writes better code and another reviews better | Requires evaluations |
| routines | Watch: nightly dependency or security checks | Only on evidence |
| hierarchy | Watch: adopt when more than about five roles need one voice to the lead | Usually the lead talks to roles directly |
| usage-budget | Watch | Several agents can burn limits quickly |
| capture, operations, enrichment, privacy-zones, lifecycle, interfaces, feedback-loop, context-ops, context-tiering, connectors | Reject by default; watch only with a named observable | Add on evidence |

The human lead owns Boundaries: what agents never merge alone (for example security, data migrations, releases).
