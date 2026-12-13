# Upstream adaptation log

## Scope of this iteration
The repository contains original reimplementations of selected operational patterns, **not copied source files** or installed upstream tools.

| Origin | Exact inspected source | Adapted file | Mechanism brought over | Material difference |
|---|---|---|---|---|
| GitHub Spec Kit | `github/spec-kit/templates/commands/analyze.md` blob `7de2d28f0da797998e5e30d6323b7316a74e60ff`, reviewed 2026-11-07 | `workflows/requirements-traceability.md` | Read-only specification/plan/task consistency checks, coverage gaps, rule conflicts | No prescribed directory layout or CLI scripts |
| Superpowers | `obra/superpowers/skills/systematic-debugging/SKILL.md` blob `62fc752aaef59a8bbed5d305f4cadc60f8ae07ed`, reviewed 2026-11-07 | `workflows/root-cause-debugging.md` | Reproduce, localize, hypothesize, test, fix, verify | Condensed and gated by relevance |
| Superpowers | `obra/superpowers/skills/verification-before-completion/SKILL.md` blob `7d45333cc4a49c57a80df6c1fe2fa777a207afbc`, reviewed 2026-11-07 | `workflows/completion-gate.md` | Evidence-based final claims | Applied only on explicit SW_eng activation |

Source URLs:
- https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md
- https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md
- https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md

## Not imported
Repository Standards, BMad and Awesome Copilot were evaluated as references but none of their files were copied or adapted in this iteration. Their addition requires a demonstrated functional gap, not automatic framework accumulation.

## Provenance limits
The inspected GitHub source file blob SHAs are recorded above. The display URLs reference moving `main` branches; commit-pinned release provenance remains to be completed. Before importing verbatim material or distributing this package, inspect the exact applicable upstream licenses and preserve required notices. The currently authored files are original wording.

## Remaining validation
Run structural tests and scenario evaluations. Test source loading and activation separately for each platform. Use actual behavior to assess scenario outcomes.
