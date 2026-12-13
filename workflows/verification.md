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

## Project record and handoff

For a change that affects product behavior, architecture, data, integrations, or operation, check what another engineer would need to understand, verify, or repair the affected area. Update stale or missing information in the project's existing README, architecture notes, runbook, or issue as appropriate and authorized. If no durable record exists, add the smallest useful entry to the project documentation. For a small change, linked commits, tests, or an issue can provide the record when they answer the relevant questions.

- **Where to look.** Link to relevant components, entry points, configuration names, or schema changes. Explain responsibilities or dependencies that are easy to miss from the code alone.
- **Why it works this way.** Capture the user-facing rule or design choice and the reason for material tradeoffs. Link to the change and any approved decision when available.
- **How to verify or recover.** Record repeatable checks, observed results, revision and environment, and relevant troubleshooting or rollback steps. Reference the project's existing setup or operational instructions when available.
- **Where to resume.** For an interrupted task or handoff, record the objective, protected decisions, checked revisions, completed actions, outstanding checks, and next executable step. Confirm the record against the current workspace and target environment before reusing evidence.

Keep records proportional and reference source files, tests, and history directly. Exclude credentials and sensitive data. Before reporting completion, verify that the applicable pointers resolve and the notes reflect what was changed and tested. If access prevents updating the record, state what is missing and where it belongs.

## Mandatory distinctions
- Planning vs doing.
- Writing vs saving.
- Editing vs committing.
- Committing vs deploying.
- Deployment vs live verification.
- AI-generated assertion vs observed evidence.

Do not fabricate commands, results, logs, dates, repository state, or test coverage.
