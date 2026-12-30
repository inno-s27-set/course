---
id: TASK-304.6
title: Trace preparation before exercise and assessment demands
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:49:53Z'
updated_date: '2026-12-30T17:53:53Z'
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
modified_files:
  - design/helpers/README.md
  - design/helpers/render/render_coverage.py
  - design/helpers/render/render_prerequisites.py
  - design/helpers/render/render_preparation.py
  - design/helpers/tests/test_preparation.py
  - design/views/preparation.md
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
- [x] #1 design/views/preparation.md combines the actionable results of coverage.md and curriculum/prerequisites.md. Separate the first introduction from suitable earlier preparation, and distinguish verified gaps, assumptions on entry, introduction-only warnings and incomplete evidence.
- [x] #2 Each finding identifies its trigger, week, direct or indirect requirements and source. Keep later demands, unresolved endpoints, cycles, earlier and later opportunities, unknown order and the distinction between authored and planned evidence inspectable.
- [x] #3 Tests cover exercise entry versus within-activity order, independent exercises in the same lab, reading deadlines, matching decision and performance, support and a partially reviewed item. A missing mapping alone never becomes a confirmed gap.
- [x] #4 Reconcile demand and exercise results with the existing analyses on the same inputs. Preserve the student revision guide’s public scope and link unresolved assessment preparation to the existing review.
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
1. Use one CourseEvidence snapshot for preparation paths and the exercise trace. Keep the two review boundaries distinct.
2. Generate a weekly demand review with linked evidence, exercise findings, introduction warnings, entry assumptions and a link to TASK-192. Keep the older reports and revision guide available.
3. Reconcile rendered findings with both analyses, check ordering and evidence boundaries, regenerate and verify drift.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused CourseEvidence.preparation and the exercise trace on the same resolved plans. Kept their judgments separate because an earlier introduction does not establish a suitable decision or performance. Numbered source links retain earlier, later and unordered opportunities without repeating their descriptions for every demand. Kept the existing reports through migration and left student revision and quiz disclosure boundaries unchanged.

All 47 tests and 4 subtests passed across test_preparation, test_course_coverage, test_prerequisites, test_weekly_evidence and test_quiz_questions. Reconciled all 363 demand paths and 29 exercise results, checked linked files and internal anchors, and passed --check for preparation, coverage, prerequisites and revision. No targeted checks skipped. The full repository suite was outside this focused run.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added a weekly preparation review with separate exercise boundaries, entry assumptions, introduction-only warnings and linked demand evidence. All 29 exercise findings and 363 demand paths reconcile with the existing analyses. No verified exercise gaps were found. Of the demand paths, 361 remain unknown and 2 have supporting evidence. TASK-192 retains the manual assessment review.
<!-- SECTION:FINAL_SUMMARY:END -->
