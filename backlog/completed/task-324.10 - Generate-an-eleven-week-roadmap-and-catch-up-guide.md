---
id: TASK-324.10
title: Generate an eleven-week roadmap and catch-up guide
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:51:55Z'
updated_date: '2026-12-30T22:27:09Z'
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
modified_files:
  - students/README.md
  - students/faq.md
  - students/views/README.md
  - students/schedule.md
  - students/views/weeks.md
  - design/helpers/render/student_weeks.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests/plans/test_student_weeks.py
  - design/AGENTS.md
  - design/helpers/README.md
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
- [x] #1 students/schedule.md gives one row per week with the problem, session type, preparation, deliverables and quiz timing. students/views/README.md routes student questions to available views.
- [x] #2 students/views/weeks.md gives each week a stable anchor, earlier actions to revisit, outcomes, self-check guidance and available public resources for practice and revision. Week 1 setup, the last quiz and the investigation and defense are easy to locate.
- [x] #3 Shared plan facts distinguish planned activity, known prerequisites and incomplete evidence. Missing releases are labelled, links avoid private sources and official dates remain with Moodle.
- [x] #4 Tests cover all eleven weeks, a Week 3 catch-up route, the session 4 quiz, partial plans and regeneration from existing sources without a second hand-maintained timetable.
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
1. Reuse the schedule problem selection, declared dependencies, first learning outcome, exercise titles and public wiki terms in the existing scope renderer.
2. Generate the roadmap and weekly guide, add handbook and FAQ routes and explain missing releases and partial plans.
3. Check generation, publication boundaries, a Week 3 lookup and all weekly routes.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused the scope renderer and shared problem selection to avoid a second timetable. Earlier goals come from direct prerequisites. Public case observations, exercise titles and wiki terms support self-checks without publishing private quiz prompts or staff links. Missing lab releases point to the instructor and official dates stay with Moodle. Checked 11 rows, the Week 3 route into session 4, source changes, partial plans and publication limits in 12 passing focused tests. All 600 student links, ESLint, Prettier and scoped whitespace passed. Skipped the full suite and live Moodle or release checks.

Regenerated the public pages and confirmed render_scope.py --check passes without changing instructor output.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated the eleven-week roadmap and catch-up guide, linked from the handbook, views index and FAQ. Verified regeneration, all weekly routes, partial data and private-content exclusions. Direct release URLs are unavailable, so the guide explains where to obtain each lab.
<!-- SECTION:FINAL_SUMMARY:END -->
