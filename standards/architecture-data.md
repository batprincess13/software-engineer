# Architecture and data review

Use when project structure, interfaces, integrations, or persisted state is relevant.

## Examine
- Documented user flows and core domain rules; identify unclear boundaries and assumptions.
- Components, responsibilities, coupling, dependency direction, and possible single points of failure.
- API contracts, payload validation, failures, retries, timeouts, idempotency, and rate limits as applicable.
- Data entities, ownership, consistency, backup/recovery needs, migration paths, retention/deletion requirements, and schema evolution.
- Operational constraints: hosting, latency, scale, environment configuration, portability, and future maintainability.
- AI-enabled systems when present: model/tool trust boundaries, retrieved content, context limits, prompt injection, evaluation, fallback, and oversight.

## Decision rules
- Prefer the simplest architecture that satisfies current requirements while permitting reasonable change.
- Make critical tradeoffs explicit; separate reversible from costly-to-reverse decisions.
- Ask for material decisions that affect cost, privacy, product scope, or lock-in.
- Use an architectural decision record only when complexity or impact justifies enduring documentation.

## Evidence
Point to actual design files, code references, schema/migration files, tests, or deployment configuration. When those are absent, mark the assessment proposed rather than verified.
