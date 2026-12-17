# Adapter: chat project (Claude, ChatGPT or similar)

A standard AI app may handle both conversation and execution. If it cannot launch workers, run the steps in sequence. Check which current sources it can reach before connecting the workspace. Use this pointer:

```
Read the current AGENTS.md at the workspace root. Follow its mission, context
map, boundaries and ways of working. Read only the authorised sources needed
for this request. Recheck current facts there. Your own memory is a cache.
If the platform cannot write to the repository, end with the exact file changes
for an owner to apply.
```

## Local folder or vault instead of a repository

A chat project needs to read the workspace. With a local folder or vault, use a desktop app that can read and write local folders (where the product offers it). If it cannot, choose one of: a CLI or IDE agent on the same machine; a synced cloud-drive folder the product can connect to (classify data first); or the fallback above (the agent ends with file changes the owner applies), which weakens capture.
