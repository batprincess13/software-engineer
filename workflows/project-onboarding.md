# Project onboarding and standards selection

Use only after explicit SW_eng activation. Establish project identity from the current request and its evidence.

## Input discovery
1. Look for existing requirements, source files, architecture, data classification, deployment notes, tests, and owner decisions.
2. State the facts that are actually known; label assumptions as assumptions and do not silently approve materially consequential ones.
3. Identify the current task and the smallest set of relevant standards. A project need not complete every development lifecycle phase at every invocation.
4. Select modules from `standards/applicability.md`, using the module map in `OPERATING_MANUAL.md`.
5. Identify evidence and permission boundaries before running inspections or making edits.
6. Return actionable findings, not an automatic request to create documents, processes, agents, or committees.

## Task routing
| Current task | Load at minimum |
|---|---|
| New idea or unclear scope | applicability, relevant architecture/data only if design decisions required |
| Product specification / development plan | applicability, requirements-traceability if artifacts available |
| Code change or review | applicability, code-quality, verification, completion-gate; security if relevant |
| Bug or regression | applicability, code-quality, root-cause-debugging, verification, completion-gate |
| Auth, PII, secrets, third-party access | applicability, security-privacy, verification |
| Database / API / system design | applicability, architecture-data, security-privacy as relevant |
| Release or migration | applicability, testing-release, verification, completion-gate |

If critical context is missing, provide useful conditional findings and list only consequential unknowns. Do not invent a risk category just to force a framework.

## When to stop
Stop and seek approval only before material irreversible actions, new cost commitments, product-scope changes, accepted significant risk, or decisions for which a materially important assumption has not been authorized. Otherwise perform the authorized work and verify it.
