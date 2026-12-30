---
id: TASK-304.5
title: Show what remains before each week can be taught
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:49:08Z'
updated_date: '2026-12-30T13:53:27Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.3
references:
  - design/plans/review.md
  - design/checks.md
  - design/helpers/render/render_readiness.py
  - design/helpers/tests/test_readiness.py
  - design/plans/plan/PLAN-07/brief.md
  - TASK-116
  - TASK-126
documentation:
  - doc-25
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/helpers/README.md
  - design/helpers/render/render_readiness.py
  - design/helpers/tests/test_readiness.py
  - design/views/readiness.md
parent_task_id: TASK-304
type: enhancement
ordinal: 186000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A fully authored plan can still lack a working build, review or timed rehearsal. Instructors need to see which evidence is missing and where to verify it, while keeping the existing human review and release decisions intact.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 design/views/readiness.md preserves the planning, implementation, build, instructor review and rehearsal evidence from plans/review.md across all weeks. Show outstanding work first with links to the plan, brief, evidence and relevant procedures in design/checks.md.
- [x] #2 Current, absent, stale or unavailable evidence stays distinguishable. Staff walkthroughs and student pilots retain their recorded scope. A complete record never grants release approval.
- [x] #3 Tests compare results with the existing readiness calculation and cover an incomplete plan, unavailable build and a changed input revision that invalidates an earlier review. Keep review.ncl as the source for applicable human judgments.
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
1. Extract the existing weekly calculation and reuse it for the legacy review and the new readiness view.
2. Lead with outstanding work and link weekly evidence, human records and scoped validation procedures. Update navigation and generation guidance.
3. Compare all weeks and exercise missing inputs, unavailable builds and changed revisions. Regenerate and check both outputs, links and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Both pages now use one pass over the plans and share the detailed findings. The original report remains unchanged for migration checks. The new table puts outstanding weeks first and separates build pins, instructor judgments and timed runs. Student and exam pilot procedures stay in checks.md. No pilot result or release decision is inferred. Verified all 129 links and anchors, both generated outputs with --check, and the original review against Git. The 12 readiness tests passed, including a temporary Nickel record and an edited plan.

Full uv run pytest passed with 549 tests and 734 subtests. No tests skipped. Scoped git diff --check passed. The unrelated pre-existing backlog/TODO.md whitespace warning was left alone.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the weekly readiness view and updated instructor navigation and generation guidance. Verified parity across 11 weeks, stale reviews after input changes, incomplete plans and unavailable builds. The full test suite and renderer checks passed. No live review records are present, so human judgments and walkthroughs remain unknown. The original report stays available pending migration.
<!-- SECTION:FINAL_SUMMARY:END -->
