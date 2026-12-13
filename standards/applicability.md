# Engineering applicability and proportionality

Assess scope before loading modules. Do not assign numeric risk scores without actual evidence.

## Context to ascertain
- Project type: prototype, script, internal tool, customer-facing application, API, library, AI-enabled workflow.
- Audience and impact: single user vs multi-user, internal vs public, tolerance for downtime/error.
- Information handled: public, internal, personal, financial, credentials, regulated or otherwise sensitive.
- System footprint: data persistence, third-party APIs, external permissions, authentication, remote deployment.
- Delivery status: idea, design, implementation, release, incident, maintenance.
- Source access: repository, deployment logs, tests, requirements, release evidence.

## Baseline for all software work
1. Clear intended behavior and a way to recognize success.
2. Correctness: behavior tested or explicitly unverified.
3. Secret handling: never store credentials in tracked code; avoid leaking sensitive values.
4. Dependency and provenance awareness: know what external tools/code are introduced.
5. Reproducibility: record what changed, why, and how to run/undo it at an appropriate level.
6. Error handling and meaningful verification proportionate to impact.

## Selective module triggers
| Trigger | Load |
|---|---|
| New system structure, integrations, persisted state, APIs, scalability choices | `architecture-data.md` |
| Accounts, permissions, internet exposure, secrets, personal/sensitive data, third-party execution | `security-privacy.md` |
| Writing/refactoring/debugging code, reviewing PRs, configuring runtime | `code-quality.md` |
| Shipping, CI/CD, deployment, migration, regression or incident recovery | `testing-release.md` |
| Any conclusion asserting something was checked or completed | `../workflows/verification.md` |

Always assess whether security/privacy is relevant even if the user does not name it. Load relevant modules based on actual project characteristics, not arbitrary project size.

## Escalation
Seek a product-owner decision for major stack choice, architectural tradeoff, scope change, acceptance of significant risk, cost commitment, or external production action if not previously authorized. State exact missing facts only when materially blocking a decision; independently complete remaining safe work.

## Exclusions
Do not require formal ADRs, elaborate diagrams, microservices, separate specialist agents, extensive document sets, or heavy compliance regimes unless complexity or risk warrants them.
