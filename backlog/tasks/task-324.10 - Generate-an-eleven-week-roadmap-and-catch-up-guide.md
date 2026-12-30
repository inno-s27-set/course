---
id: TASK-324.10
title: Generate an eleven-week roadmap and catch-up guide
status: To Do
assignee: []
created_date: '2026-12-30T21:51:55Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.1
references:
  - design/views/schedule.md
  - design/plans/README.md
  - design/helpers/render/render_scope.py
  - design/views/preparation.md
  - TASK-192
documentation:
  - doc-29
parent_task_id: TASK-324
type: feature
ordinal: 192000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students need a short semester overview and a way to recover after missing a week. The teaching schedule links to internal plans, private inputs and readiness findings that students cannot use directly.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 students/schedule.md gives one row per week with the problem, session type, preparation, deliverables and quiz timing. students/views/README.md routes student questions to available views.
- [ ] #2 students/views/weeks.md gives each week a stable anchor, earlier actions to revisit, outcomes, self-check guidance and available public resources for practice and revision. Week 1 setup, the last quiz and the investigation and defense are easy to locate.
- [ ] #3 Shared plan facts distinguish planned activity, known prerequisites and incomplete evidence. Missing releases are labelled, links avoid private sources and official dates remain with Moodle.
- [ ] #4 Tests cover all eleven weeks, a Week 3 catch-up route, the session 4 quiz, partial plans and regeneration from existing sources without a second hand-maintained timetable.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
