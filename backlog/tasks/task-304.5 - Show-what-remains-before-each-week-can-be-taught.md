---
id: TASK-304.5
title: Show what remains before each week can be taught
status: To Do
assignee: []
created_date: '2026-12-30T12:49:08Z'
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
- [ ] #1 design/views/readiness.md preserves the planning, implementation, build, instructor review and rehearsal evidence from plans/review.md across all weeks. Show outstanding work first with links to the plan, brief, evidence and relevant procedures in design/checks.md.
- [ ] #2 Current, absent, stale or unavailable evidence stays distinguishable. Staff walkthroughs and student pilots retain their recorded scope. A complete record never grants release approval.
- [ ] #3 Tests compare results with the existing readiness calculation and cover an incomplete plan, unavailable build and a changed input revision that invalidates an earlier review. Keep review.ncl as the source for applicable human judgments.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
