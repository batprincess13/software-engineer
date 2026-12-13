# Evidence-before-completion gate

**Adapted approach:** Superpowers' verification-before-completion skill.

Apply before reporting a bug fixed, tests passing, a change implemented, a deployment successful, a project compliant, or an agent task completed.

## Required gate
1. Identify the exact claim and the observable evidence that would substantiate it.
2. Identify whether a fresh check can actually be run with available tools and authorization.
3. Run the relevant test/inspection (when possible); capture command, environment, exit code and relevant output—or direct file/deployment evidence.
4. Compare observation with the claim. Partial output cannot justify a universal claim.
5. If evidence is absent, stale, inaccessible, or inconclusive, use *unverified* or a narrower supported statement.
6. If evidence shows a failure, report the failure and correct it within the authorized scope, then repeat the gate.

## Claims matrix
| Claim | Minimum relevant evidence |
|---|---|
| File saved to GitHub | Successful write plus fetch of exact path/ref |
| Tests pass | Fresh actual test invocation, exit status and outcome |
| Bug fixed | Original reproduction no longer fails, relevant regressions checked |
| Requirements met | Each applicable acceptance criterion inspected and checked |
| Deployment complete | Observed target deployment status |
| Live service works | Actual target-environment interaction checked |
| Security compliant | Defined control coverage and adequate evidence; specialist review when warranted |

Do not conflate code inspection with execution, a CI job existing with a passing CI run, or a remote deployment record with live usability.

## Source and differences
Inspired by https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md (reviewed 2026-11-07). Original, compact integration into SW_eng, without adopting upstream auto-activation mandates. No upstream text copied verbatim.

## Security readiness evidence
For internet-facing releases, apply [the security baseline](../standards/security-privacy.md) and [the security release gate](../standards/testing-release.md). A functional smoke test, private repository, HTTPS certificate or firewall status alone is insufficient. Require applicable pre-exposure configuration/test evidence and post-deployment external verification before claiming production readiness. Failed or unverified material controls must be reported as release blockers, with remediation or containment and retest status; do not disguise an approved exception as a pass.
