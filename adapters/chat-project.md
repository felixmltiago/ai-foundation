# Adapter: chat project (Claude, ChatGPT or similar)

Connect the instance repository to the project, then paste:

```
This project is an AI-native repository. The repository is the source of truth;
your own memory is a cache. Start every conversation by reading AGENTS.md at the
repository root and follow it: mission, context map (read only what the request
needs), boundaries (alone / ask first / never), ways of working.
If the platform cannot write to the repository, end with the exact file changes
for an owner to apply.
```

## Local folder or vault instead of a repository

A chat project needs to read the workspace. With a local folder or vault, use a desktop app that can read and write local folders (where the product offers it). If it cannot, choose one of: a CLI or IDE agent on the same machine; a synced cloud-drive folder the product can connect to (classify data first); or the fallback above (the agent ends with file changes the owner applies), which weakens capture.
