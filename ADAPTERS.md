# Loading Software Engineer

## Manual activation

Give your assistant the public repository's [entry point](SKILL.md) and an explicit request to use SW_eng for a task. If the assistant cannot fetch GitHub files, use a local checkout or provide the relevant files directly. Use a configured `//sw` or standalone `sw` command only where your environment supports that routing.

## Source retrieval contract

1. Use the supplied local checkout or the public GitHub repository `batprincess13/software-engineer`. Use the requested authorized ref, then an approved release ref if one is available, then development `main`.
2. For GitHub, resolve that ref once to a commit SHA. For a local checkout, identify the checked-out revision and any local changes. Read root `SKILL.md`, `OPERATING_MANUAL.md`, and `USER_INTERFACE.md` in full before substantive SW_eng work. Resolve applicable reference paths relative to the source that names them and use the same revision. Keep the source revision on resume unless the task requires reassessment.
3. Record the revision and files read. If retrieval fails, try another supported route for the same revision. For a persistent controller access failure, identify the missing path and ref and stop short of claiming skill execution. For a missing applicable reference, follow the [Operating Manual](OPERATING_MANUAL.md) to identify the dependent work. Do not silently fall back to cached instructions or a different version.

## Platform support

Manual loading requires a client that can read the supplied files. Native shortcuts and installation depend on the platform and require separate testing.

## Releases

Create a version tag after the documented acceptance checks and release approval. Pin adapters to the approved tag or commit until a newer version is approved.
