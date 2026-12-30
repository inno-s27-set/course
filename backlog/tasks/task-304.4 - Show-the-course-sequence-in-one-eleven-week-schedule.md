---
id: TASK-304.4
title: Show the course sequence in one eleven-week schedule
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:49:07Z'
updated_date: '2026-12-30T13:40:58Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.3
references:
  - design/plans/README.md
  - design/curriculum/scope.md
  - design/curriculum/weeks.md
  - design/helpers/render/render_scope.py
  - design/helpers/tests/plans/test_views.py
documentation:
  - doc-25
  - doc-13
  - doc-18
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/helpers/README.md
  - design/helpers/render/render_scope.py
  - design/helpers/tests/plans/test_views.py
  - design/plans/README.md
  - design/views/schedule.md
parent_task_id: TASK-304
type: enhancement
ordinal: 185000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The plan register serves editors while the proposed sequence is repeated in several curriculum documents. Instructors need one overview of what happens in each session, how it connects to later work and where to find the detailed plan.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Generated design/views/schedule.md gives one linked row per week with the motivating problem, lecture, lab or defense, intended outcomes, checks and explicit week dependencies. Keep draft and incomplete records visible.
- [x] #2 The schedule derives order and content from the plans and their imports, with links to weekly activities, briefs and evidence. It distinguishes Lab 0 preparation from scheduled sessions and includes Week 11 without inventing a lecture.
- [x] #3 Tests verify order, counts and dependency links against all eleven plans. Editing one scheduled fixture changes the schedule and the matching week without a second narrative edit.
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
1. Generate the schedule in render_scope from the same resolved plans as the weekly pages, including dependencies and draft gaps.
2. Link it from instructor and author guides and regenerate outputs.
3. Compare all eleven rows to plans, exercise an incomplete draft and a changed session, and run drift checks and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reuse the resolved plan order, session headings and direct requires links. Show the lecture question or observed problem, opening focus and first outcome to keep the table readable. Weekly pages retain full detail. Unmapped lab checks remain explicit. Validated 11 plans, all 84 schedule links and anchors, render_scope.py --check, git diff --check and all 7 tests in test_views.py, including a changed lecture and incomplete draft. Skipped unrelated renderers and the full suite because shared inputs did not change.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated and linked the eleven-week schedule from the same inputs as the weekly plans. Lab 0 appears as preparation and Week 11 as a defense. All focused checks passed. Draft gaps remain visible for instructors.
<!-- SECTION:FINAL_SUMMARY:END -->
