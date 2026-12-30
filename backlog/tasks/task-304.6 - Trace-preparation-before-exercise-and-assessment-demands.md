---
id: TASK-304.6
title: Trace preparation before exercise and assessment demands
status: To Do
assignee: []
created_date: '2026-12-30T12:49:53Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.1
references:
  - design/coverage.md
  - design/curriculum/prerequisites.md
  - design/curriculum/reviews/README.md
  - design/helpers/course_coverage.py
  - design/helpers/render/render_coverage.py
  - design/helpers/render/render_prerequisites.py
  - design/helpers/tests/test_prerequisites.py
  - TASK-192
documentation:
  - doc-25
  - doc-9
  - doc-13
  - doc-24
parent_task_id: TASK-304
type: enhancement
ordinal: 187000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The preparation report and exercise prerequisite table answer related questions with different review boundaries. Instructors need to see where earlier teaching may be insufficient for a particular step, including later demands on a familiar item. TASK-192 owns the manual evidence review.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 design/views/preparation.md combines the actionable results of coverage.md and curriculum/prerequisites.md. Separate the first introduction from suitable earlier preparation, and distinguish verified gaps, assumptions on entry, introduction-only warnings and incomplete evidence.
- [ ] #2 Each finding identifies its trigger, week, direct or indirect requirements and source. Keep later demands, unresolved endpoints, cycles, earlier and later opportunities, unknown order and the distinction between authored and planned evidence inspectable.
- [ ] #3 Tests cover exercise entry versus within-activity order, independent exercises in the same lab, reading deadlines, matching decision and performance, support and a partially reviewed item. A missing mapping alone never becomes a confirmed gap.
- [ ] #4 Reconcile demand and exercise results with the existing analyses on the same inputs. Preserve the student revision guide’s public scope and link unresolved assessment preparation to the existing review.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
