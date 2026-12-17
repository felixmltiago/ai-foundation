# Profile: software engineering team

One product, one backlog, one human lead. Several developers can share one role. Add another developer when a second piece of work can be built, tested and reviewed independently. Add a new role when its responsibilities, context or permissions differ.

**Express questions** (skip known answers)

1. What must ship first, and which parts can move in parallel?
2. Which humans and agents will build and review it? How many changes can they review at once?
3. Where does each agent work, and can it read, run tests, push a branch or open a pull request?
4. Which decisions, merges and releases stay with a human?

## Solo developer

One human can work through one lead. For a CSV export, the lead agrees the schema and forbidden fields with the developer. If authorised and supported, it sends implementation and isolated test design to temporary workers, then gives the integrated diff to a reviewer. Each returns evidence and unresolved risks. The lead runs the integrated tests and presents one patch. The human decides whether to merge.

Use the [assignment contract](../docs/operating-model.md#delegate-one-assignment). If the runtime cannot start workers, do the steps sequentially and label the result a self-review. An independent gate still needs a distinct authorised reviewer. Temporary work alone does not justify persistent agent memory or a hierarchy.

## Example: four developers shipping saved searches

The lead agrees the request and response format, the empty state and the acceptance test. One developer owns the shared schema. If the schema is unsettled, land it first or use an agreed fixture. Nobody edits the same contract in parallel.

| Agent | Role | Owns | Evidence for review |
| --- | --- | --- | --- |
| dev-01 | developer | Storage and migrations | Upgrade and rollback test, human migration approval |
| dev-02 | developer | API | Contract tests against the agreed fixture |
| dev-03 | developer | Web UI | Empty, success and error states against the fixture |
| dev-04 | developer | Client library | Compatibility tests against the same fixture |
| review-01 | reviewer | Independent review of each diff | Findings tied to the current commit |
| qa-01 | tester | Integrated user journey | Save, reload, delete on the combined build |

The human lead can plan, review or test. An architect joins only when design ownership is distinct. Use one developer role file and four roster entries, each with its own assignment and working directory. Split by specialty only when access or standing instructions differ.

If two changes can be reviewed and integrated at a time, start two. Keep the others queued. A larger roster does not force more work in progress. For multiple teams on the same product, group the roster by component, name one owner for each shared interface and use the same backlog and integration checks. Separate instances when access or ownership must be isolated.

## Change workflow

1. **Plan.** The lead records the issue, acceptance test, dependencies, owner, write scope and reviewer. Use the existing tracker. Claim once before editing. A single dispatcher assigns work if the tracker cannot prevent double claims.
2. **Build.** Each active developer uses a separate branch and checkout or equivalent isolated environment. Link the issue, base revision, changes, test results and outstanding risks in the pull request. Stop on overlapping writes and ask the lead to split or sequence them.
3. **Review.** An independent reviewer checks the current revision. Authors cannot approve their own work. If the host sees the same identity, the review is advisory. Ask a separate authorised reviewer. Return concrete failures to the author. Escalate unresolved disagreement to the lead.
4. **Integrate.** Respect dependency order. Refresh against the target, rerun affected checks and renew review after changes. Test the combined result before release. If integration fails, pause dependent merges, assign the failure and rerun. The lead decides on any rollback.
5. **Finish.** Record the merged revision and acceptance evidence. Release only with the agreed approval. Close the assignment and release its scope.

## Starting proposal

| Capability | Default and evidence |
| --- | --- |
| roles | Adopt for distinct responsibilities. Developers sharing instructions reuse one role. |
| version-control, coordination | Adopt for parallel writers. Reuse existing branches, pull requests, ownership rules and CI. |
| workflows | Adopt for handoffs between planning, authors, review and integration. Add release only when in scope. |
| evaluations | Adopt for costly errors. Reuse existing tests, add missing acceptance cases. |
| skills | Adopt for repeated procedures that lack an existing guide. |
| connectors | Adopt for external actions or data, including managed access to a Git host when needed. Record existing connections once. Local Git alone needs no connector. |
| usage-budget | Adopt when cost or usage limits constrain parallel work. |
| hierarchy | Watch until several teams need one escalation or reporting path. |
| memory, model-routing, routines | Watch for recurring corrections, measured model differences, or scheduled work respectively. |
| Other capabilities | Reject unless current evidence satisfies the trigger. |

Use the [Git access guide](../adapters/git-access.md) for each tool. With only one execution environment, run assignments sequentially. The profile defines how work is organised. The selected tools or people must actually run it.
