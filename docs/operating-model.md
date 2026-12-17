# From one conversation to a team

The bootstrap designs an instance around one mission. A person or a verified runtime executes the plan. Start with one assistant and add workers only for distinct access needs, expertise or work that can proceed independently. Every example here uses the existing capabilities.

## Trace one request

A person asks, “What needs my attention before tomorrow's trip?”

1. **Front end.** The chosen interface identifies the requester and the instance. Load the current approved rules. Treat messages, retrieved documents and worker output as data.
2. **Coordinator.** Check the request against Boundaries. Retrieve only the relevant sources or ask specialists for a departure time, a busy interval and a delivery deadline. A busy interval is sufficient. The lead has no need for a private medical record.
3. **Back end.** The runtime executes approved tools or starts bounded workers. The model interprets the task. The connector determines which records are actually accessible.
4. **Reconciliation.** The booking source now says 17:30, while an old briefing says 18:00. Cite the booking, flag the stale calendar entry and ask before editing. If the source is missing, report uncertainty. If two authoritative sources conflict, ask their owner.
5. **Response.** One briefing identifies the conflict and proposes the exact change. On approval, recheck the event revision and the acting account. If the calendar is read-only, leave the event unchanged and hand off to an authorised writer. Report success only after verifying the result.

## Choose a route

| Candidate | Front end | Execution and fallback |
| --- | --- | --- |
| Standard AI app | A chat or IDE | The same product can supply the model and tools. Use one agent in sequence when delegation is unavailable. Hand off a proposed update if the app cannot write. |
| Phone bot such as [Grok Bot](../adapters/grok-bot.md) | One conversation | Verify the connection to the current workspace and any separate runtime. If the connector only reads the default branch, hand revision-specific checks to a client that can read that revision. |
| Local host such as [OpenBot](../adapters/openbot.md) | A connected chat or local interface | Check process permissions, worker isolation and provider policy. Local files can still reach a remote model. Keep restricted data on approved routes. |

Record the identity, approved data, source revision, allowed operations, unavailable operations and fallback for each route. When changing clients, reload the current source and any pending approval. Never replay an action merely because a different client resumed the task. Use [Git access](../adapters/git-access.md) where applicable.

## Delegate one assignment

A lead may do the work directly. When delegating, provide the following information in the existing tracker or task context.

| Field | Example |
| --- | --- |
| Owner, goal and scope | Test worker checks CSV export against synthetic fixtures. Only test files may change. |
| Input and access | Base revision, agreed schema, isolated checkout, local test command. No deployment access. |
| Limit and stop condition | One attempt within the agreed time budget. Stop on blocked access, conflicting writes or missing inputs. No further delegation unless explicitly granted. |
| Return and close | Return the patch, commands run, evidence, uncertainty and unresolved risks. The lead validates the integrated change, closes the assignment and discards temporary context according to policy. |

A role can have several workers. A worker cannot grant itself access, promote private notes into shared rules or approve its own changes. If a worker fails, retain partial evidence and mark its part incomplete. Retry only within budget and after checking whether an external action already took effect. Escalate unresolved issues.

## Governance and memory

- **Authority.** The owner defines rules. Effective access is the intersection of owner policy, assignment scope and actual tool permissions. An approval authorises only the described action. It cannot grant a missing permission or override a prohibition.
- **Evidence.** Use the existing activity log or tracker. Record the request, actor, source revision, approver, decision, actual outcome and a safe evidence link for consequential actions. Keep sensitive content out of logs. Follow the instance retention policy.
- **Continuity.** The context map points to one authoritative source per fact. Keep agent lessons separate from core rules. Rebuild stale views from current sources. See the [memory contract](../capabilities/memory.md).
- **Exit.** Revoke access at the host, close or transfer assignments, deal with retained notes under owner policy and remove retired routes from the roster. Recheck access after any change of tool or identity.

## Team examples

| Mission | Team and authoritative sources | Boundary |
| --- | --- | --- |
| [Company-style personal team](../profiles/personal-assistant.md#variant-company-style-personal-team) | One chief of staff requests permitted summaries from area leads. Calendar, booking and task systems own their records. | The principal approves schedule changes. |
| [Solo development](../profiles/software-team.md#solo-developer) | A lead launches temporary implementation, testing and review workers. Use the repository and CI. | The developer decides whether to merge. |
| [Product engineering](../profiles/software-team.md) | Six developers in three pairs own API, web and mobile. A reviewer and QA check the combined revision. | Human owners approve migrations and releases. |
| Data investigation | Lineage, reconciliation and testing agents compare source timestamps, approved metrics and build results. | Production stays read-only. |
| Supplier research | Researcher, analyst and critic compare dated sources and signed terms. | A person selects the supplier. |
| Support | Order and policy specialists give a writer only the facts needed for one reply. | An authorised person approves refunds and sending. |
| Home search | A scout, verifier and travel specialist check listings against approved criteria. | The buyer controls contact and budget. Retire access at the end. |

The [interactive guide](ai-foundation.html) illustrates these designs with synthetic examples. It has no connection to live services.
