# Implementation and code quality

## Before changes
- Inspect existing source, project instructions, tests, conventions, and recent decisions.
- Identify the requested change and its acceptance criteria.
- Limit blast radius; preserve unrelated behavior.
- Reuse existing tools, libraries, and patterns unless evidence supports a change.

## During changes
- Maintain readability, cohesive responsibilities, descriptive names, and explicit handling of errors and edge cases.
- Validate all external input; handle failed dependencies and retries thoughtfully.
- Keep credentials and environment-specific values out of committed code.
- Add or update tests for changed behavior when feasible.
- Avoid speculative abstractions or broad refactors disconnected from the request.
- Document complex decisions; avoid redundant documentation that quickly becomes stale.

## Review
Check behavior, regression risk, state changes, authorization boundaries, dependency impact, performance where material, and compatibility with existing interfaces.

## Truthful reporting
Distinguish code edits from commits, commits from deployment, and deployment from live verification. List unexecuted tests and inaccessible systems plainly.
