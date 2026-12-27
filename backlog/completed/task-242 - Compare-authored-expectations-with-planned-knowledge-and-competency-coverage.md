---
id: TASK-242
title: Compare authored expectations with planned knowledge and competency coverage
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T10:21:30Z'
updated_date: '2026-12-27T11:48:46Z'
labels:
  - curriculum
dependencies:
  - TASK-241
references:
  - design/helpers/render/progression.py
  - design/helpers/render/render_scope.py
  - design/helpers/course_coverage.py
  - design/curriculum/progression.md
  - design/revision.md
documentation:
  - doc-12
  - doc-9
  - doc-10
modified_files:
  - design/README.md
  - design/curriculum/progression.md
  - design/helpers/README.md
  - design/helpers/render/progression.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests/test_progression.py
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-07/README.md
ordinal: 165000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors need to see both an intended outcome that lost its practice and an exercise that demands more than they intended. The current weekly outcome view groups only indicator practice. A single maximum level would hide differences such as predicting from a supplied rule while unaided recall remains untested.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The review includes expected targets with no mapped use and mapped items with undecided or excluded expectations. It reuses competency indicator expectations and links each occurrence to its source, week, role, performance and available support.
- [x] #2 Weekly summaries include knowledge practised by students. Requirements, introductions and checks remain independently visible and cannot generate practice credit.
- [x] #3 Advisory findings distinguish missing matches, additional practice, assessment beyond expectations, unmet preparation and unresolved evidence. Different performances can produce both a missing match and an additional demand.
- [x] #4 Regression cases cover removing practice, adding a harder check, applying a supplied rule without recall, partial checks and incomplete mappings. No report silently changes a target, infers attainment or changes grading.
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
1. Join authored knowledge decisions and existing indicator expectations to scheduled evidence by exact action or level.
2. Render linked occurrences, advisory findings and weekly student practice while preserving preparation semantics.
3. Exercise mismatches and incomplete mappings, regenerate views and verify tests and drift.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Compared the union of authored decisions and direct schedule mappings by exact action. Kept proficiency targets and minima in competency records. A higher level or a different action can trigger an extra demand while the original match stays missing. Reused the schedule partial order for direct preparation flags and left indirect paths and review boundaries to the preparation report. Weekly pages label unspecified knowledge actions unknown. No course targets or grading rules changed.

Verified 152 direct occurrences and 10, 4 and 8 weekly knowledge practice rows in Weeks 3, 4 and 7 respectively. All 253 tests and 268 subtests passed, including nine progression tests. All 11 plans, wiki, renderer drift, lab README and whitespace checks passed. No relevant checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added a linked comparison of authored knowledge and indicator expectations with scheduled evidence and weekly student practice. Advisory findings preserve simultaneous missing and additional demands and distinguish unresolved preparation. The pilot decisions and annotations remain open for TASK-243.
<!-- SECTION:FINAL_SUMMARY:END -->
