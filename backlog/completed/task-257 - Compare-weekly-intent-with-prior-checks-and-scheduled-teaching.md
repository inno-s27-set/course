---
id: TASK-257
title: Compare weekly intent with prior checks and scheduled teaching
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T20:49:17Z'
updated_date: '2026-12-27T21:12:16Z'
labels:
  - curriculum
dependencies:
  - TASK-256
references:
  - design/helpers/course_coverage.py
documentation:
  - doc-15
modified_files:
  - design/assumptions/coverage.ncl
  - design/coverage.md
  - design/helpers/README.md
  - design/helpers/render/render_scope.py
  - design/helpers/render/weekly_intent.py
  - design/helpers/tests/test_weekly_intent.py
  - design/plans/plan/PLAN-01/README.md
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-05/README.md
  - design/plans/plan/PLAN-06/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-08/README.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/plan/PLAN-10/README.md
  - design/plans/plan/PLAN-11/README.md
ordinal: 167000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A reviewer needs to see what students must bring, what earlier checks could establish and where teaching diverges from weekly intent. TASK-192 owns the investigation of individual assessment paths.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Derive requirements and prior introductions, practice and checks from scheduled operations and prerequisites. Distinguish earlier weeks from preparation within the week and exclude self or later evidence.
- [x] #2 Weekly views compare expected outcomes with introductions, practice and checks by source in both directions. Each finding links to the relevant material.
- [x] #3 Preserve exact actions, indicator levels, scope, guidance, timing and planned versus authored evidence. Show unsupported demands and unknowns separately. Neither assumptions nor checks imply attainment.
- [x] #4 Regression tests cover removing practice while retaining a target, a harder check, guided versus independent work, a later quiz and incomplete mappings.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Reuse course evidence, prerequisite paths and partial ordering to compare exact weekly inputs and outcomes.
2. Add linked comparisons to every weekly plan and document interpretation.
3. Exercise schedule changes and incomplete evidence in tests, regenerate views and run drift checks and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The weekly renderer reuses course evidence, prerequisite paths and partial ordering. It keeps tied or incomparable first uses visible, separates planned and authored opportunities, and shows earlier checks without granting preparation credit. Exact actions and levels are compared against the plan independently of course targets. Incidental tools, undecided categories, broad checks and contextual assumptions stay visible. External project and exam expectations remain in the course report. Link verification found a stale Week 11 exam line range, replaced with the Lab 11 timing sheet heading.

Verified 11 weekly plans and 1,024 local link destinations including 59 fragments. Scope, instructor coverage and student revision drift checks pass. Seven focused regressions cover schedule mutations, prior checks, unknown order and action, guidance, scope and evidence streams. The first full suite exposed an exercise validation ordering regression. Restoring detailed schedule validation before resolving evidence fixed the failing test.

Final uv run pytest passed 362 tests and 428 subtests. The readiness drift check and git diff --check also passed. No relevant checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
All eleven weekly plans now compare assumptions and expected outcomes with linked teaching, practice and checks. First-use findings distinguish prior weeks, same-week preparation, unsupported demands and unknowns. Scope, guidance and evidence streams remain explicit. All 362 tests and 428 subtests passed, and regenerated views passed drift checks. Individual assessment investigations and retirement of weekly coverage records remain with TASK-192 and TASK-258.
<!-- SECTION:FINAL_SUMMARY:END -->
