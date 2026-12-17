# Git access for agents

Choose a connection for each tool and task. The adapter tells the agent what to read. A connector or local checkout provides access. The credential authenticates the connection. The host decides which operations it permits.

## Choose a route

| Situation | First choice | Check before use |
| --- | --- | --- |
| Grok Bot or another remote bot | An approved native connector. If unavailable, a supported Git or API client with a scoped credential held by the product's secret store. | Can it read the intended revision, including the latest commit? Can it access branches, or only indexed default-branch content? |
| OpenBot or another agent on a machine with a clone | A dedicated local checkout and the host's credential manager for authorised remote operations. A connector is also possible. | Does its process actually see the checkout? Does it have the tools to test, fetch and push? |
| Chat, IDE or hosted agent with a connector | Use the existing authorised connection if it covers the task. | Reading files, editing files, running commands and creating pull requests are separate abilities. |
| No approved connection | Use an authorised local agent or hand off a reviewed patch. | A reader without fresh source access cannot verify the current revision. Block the task if required access is missing. |

These are routes to test, not claims about a product's installed features. A read-only connector can support planning. A connector with file writes but no runner needs CI or another trusted executor to test changes. Never request a token just because a client is remote.

## Example access plan

| Agent | Route | Allowed | Hand off |
| --- | --- | --- | --- |
| planner | Native connector | Read the backlog and approved code | Issue changes to the lead |
| dev-01 | Local checkout | Run tests, push a topic branch if authorised | Open a PR through the host integration or hand off the branch |
| dev-02 | Hosted connector | Edit a topic branch and draft a PR if supported | Test execution to CI |
| review-01 | Read-only connector | Inspect the exact diff and report findings | Formal approval to an independent authorised identity |

Record the verified route, repository, effective host identity, permitted operations, secret store name, owner and expiry or revocation plan. Never record the credential itself. An agent id, commit author or a second token from the same account does not establish independent review.

## Credential choices

- Prefer an approved integration with managed sign-in. For long-running GitHub automation, prefer a [GitHub App installation](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app) with selected repositories and minimal permissions where supported.
- For an individual connection that needs one, use a [fine-grained personal access token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) where supported and allowed. Set an expiry, select only the intended repository, start read-only and grant only required operations. Use a separate revocable credential per integration. Never share a personal token across the team.
- Keep secrets out of prompts, URLs, files, transcripts and logs. A trusted credential manager or connector supplies them directly to the client. If the tool can only accept secrets as chat text, choose another route.
- Repository access can expose the whole repository. An assigned path or branch is a work boundary. Require enforced controls or separate repositories for private data. Use [protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) and independent review for sensitive changes. If a hard limit cannot be enforced, restrict that connection to read-only or leave it disconnected.

## Verify and retire

Check the effective account, repository and revision against a known non-sensitive file. Inspect permissions, review rules and bypass rights. Test writes only on an approved disposable branch in a test repository when necessary. Never probe a protected branch by pushing to it. Mark unverified operations unavailable. On expiry or denial, pause affected work and tell the owner. Revoke at the host when retiring the connection.
