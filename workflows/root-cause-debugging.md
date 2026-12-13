# Evidence-first debugging

**Adapted approach:** Superpowers' systematic debugging sequence.

## Trigger
Load when evaluating a real bug, failing test, broken integration, unexpected behavior, performance regression, or repeated unsuccessful fix. Do not force this workflow on new feature planning.

## Sequence
1. **Observe:** Gather the exact symptom, environment, error message/trace, and current test result. Determine whether the issue reproduces and what is unknown.
2. **Localize:** Inspect recent changes, relevant logs, inputs/outputs at component boundaries, and working comparable code. Trace unexpected state backward when feasible. Do not expose secrets in diagnostics.
3. **Hypothesize:** Articulate one falsifiable cause supported by evidence. Identify the smallest safe check to disprove it.
4. **Test hypothesis:** Run the check if authorized. If unsupported, label the root cause provisional and identify the needed evidence.
5. **Fix narrowly:** Change the cause, not an incidental symptom. Where practicable, first create a regression test that fails for the original bug.
6. **Verify:** Repeat reproduction and relevant regression tests; record commands, results, and scope. A successful patch or commit is not proof that a bug is fixed.
7. **Reassess architecture:** If repeated independent fix attempts uncover broad coupling or mutually conflicting requirements, surface that design issue instead of continuing speculative patches.

## Report
Symptom | Reproduction evidence | Root-cause confidence and supporting facts | Fix or proposed change | Verification result | Residual risk.

## Source and differences
Inspired by https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md (reviewed 2026-11-07). Original condensed adaptation preserving investigation-before-fix and falsifiable testing; not a verbatim copy. The user retains authority over material architecture changes.
