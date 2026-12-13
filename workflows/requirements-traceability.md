# Requirements-to-implementation traceability

**Adapted approach:** GitHub Spec Kit's non-destructive cross-artifact consistency analysis. This is an original, simplified workflow for projects that may not use Spec Kit's directory conventions.

## When to apply
Use for projects with a specification and implementation plan, multiple requirements, material system complexity, or a risk of features being silently omitted. For a one-off script, a short acceptance checklist may be enough.

## Evidence input
Read available requirements/specification, acceptance criteria, approved project rules, architecture/plan, implementation tasks, and source/tests as relevant. If a required artifact doesn't exist, note missing evidence rather than manufacturing one.

## Cross-artifact verification
1. Build an inventory of concrete requirements and observable acceptance criteria. Preserve existing IDs; otherwise assign local review keys without editing source.
2. Map each requirement to an implementation task or code area, and—where available—to a test or verification method.
3. Detect orphan requirements (no implementation), orphan tasks (no clear requirement), contradictory plans, duplicated features, vague adjectives without measurable criteria, missing failure cases, and unapproved scope additions.
4. Inspect alignment with project-level rules or constitution if present; conflicts with mandatory owner-approved constraints are blocking findings.
5. Report findings by severity: blocking, high, medium, low. Each finding states the requirement, evidence location, consequence, and proposed remediation.
6. Keep assessment read-only unless the user has authorized edits. Never rewrite product requirements or dilute mandatory principles to pass a check.

## Output
Provide a compact coverage table `requirement | implementation evidence | test evidence | status | gap/action`. Missing test evidence is *unverified*, not passed. Report how many requirements were mapped, unmapped, and inaccessible without inventing counts.

## Source and differences
Inspired by https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md (reviewed 2026-11-07). Unlike Spec Kit's command, this workflow does not require `spec.md`, `plan.md`, and `tasks.md` in prescribed directories and does not invoke Spec Kit scripts. No upstream text copied verbatim.
