# Evidence-based verification

Do not use "verified", "implemented", "deployed", or "compliant" without corresponding observation.

## Evidence levels
- **Not assessed**: No relevant inspection undertaken.
- **Proposed**: A recommended standard or design; no implementation confirmed.
- **Document inspected**: Supporting specification or file read; implementation unconfirmed.
- **Code inspected**: Relevant source/configuration examined; behavior not necessarily executed.
- **Tested**: Named test or command run with observed result, scope, and environment.
- **Deployed**: Authorized release action observed; not necessarily usable.
- **Live verified**: Actual target-environment behavior checked with recorded result.

## Control outcome
Mark each applicable requirement: **Pass**, **Fail**, **Unverified**, or **Not applicable** (with rationale). A failed check remains failed until retested. Missing access is **Unverified**, never **Pass**.

## Work method
1. Define the requirement/expected observable result.
2. Identify best available evidence or executable check.
3. Inspect/run it if authorized and supported.
4. Record the observed result, source/path/command, checked revision and environment, and limitations. Use fresh evidence when any material input or checked behavior changes.
5. Correct authorized issues and repeat verification; otherwise flag blockers.
6. Summarize critical gaps and required owner decisions.

For a handoff or interrupted task, use the existing project record or task notes when available and authorized. Capture the objective, protected decisions, checked revisions, completed actions, outstanding checks, and next executable step. Confirm the record against the current workspace and target environment before reusing evidence.

## Mandatory distinctions
- Planning vs doing.
- Writing vs saving.
- Editing vs committing.
- Committing vs deploying.
- Deployment vs live verification.
- AI-generated assertion vs observed evidence.

Do not fabricate commands, results, logs, dates, repository state, or test coverage.
