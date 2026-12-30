---
id: TASK-304.4
title: Show the course sequence in one eleven-week schedule
status: To Do
assignee: []
created_date: '2026-12-30T12:49:07Z'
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
- [ ] #1 Generated design/views/schedule.md gives one linked row per week with the motivating problem, lecture, lab or defense, intended outcomes, checks and explicit week dependencies. Keep draft and incomplete records visible.
- [ ] #2 The schedule derives order and content from the plans and their imports, with links to weekly activities, briefs and evidence. It distinguishes Lab 0 preparation from scheduled sessions and includes Week 11 without inventing a lecture.
- [ ] #3 Tests verify order, counts and dependency links against all eleven plans. Editing one scheduled fixture changes the schedule and the matching week without a second narrative edit.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
