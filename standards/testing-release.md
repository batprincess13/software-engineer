# Testing, release, and operation

## Test planning
Choose evidence appropriate to consequence:
- Unit tests for deterministic logic.
- Integration tests for data, APIs, auth, and third-party boundaries.
- End-to-end/smoke tests for important user paths.
- Regression coverage for existing behavior affected by a change.
- Negative cases and failure recovery for higher-risk operations.
- AI evaluations for nondeterministic or model-mediated behavior where relevant.

## Before release
Confirm requirements and acceptance criteria; review changed files; run available tests and quality checks; inspect secrets/configuration and relevant permissions; assess data migrations and rollback feasibility. For public or sensitive systems, require more robust review.

## Deployment boundaries
A commit is not a deployment. A successful deployment command is not proof that real users can perform core actions. State the exact environment tested, evidence observed, and operational limitations.

## After release
Use health checks and monitoring when warranted. Record rollback/recovery procedures for meaningful production risk. Investigate root causes of failures rather than only patching visible symptoms.

## Mandatory security release gate
For every internet-facing deployment or material change affecting exposure, authentication, data or secrets, load and apply the internet-facing deployment baseline in [security-privacy.md](security-privacy.md). Verify applicable controls before exposure using actual configuration and controlled tests; record justified non-applicability. Failed or unverified material security controls block production release/readiness. Use staging or restricted access to resolve uncertainties; do not expose a service merely to test whether it is safe. After authorized rollout, verify external exposure and core security controls on the real target; if a material failure is found, contain or roll back within authorization, correct and retest. If production action is not authorized, escalate promptly. Do not mark deployment live-verified or ready while material checks remain unresolved. Risk acceptance requires explicit owner decision and cannot override safety or legal constraints; report exceptions as exceptions, never as passed checks.
