---
id: TASK-181
title: Require the pinned labs checkout for weekly plan validation
status: Done
assignee: []
created_date: '2026-12-24T21:24:57Z'
updated_date: '2026-12-24T21:25:15Z'
labels: []
dependencies: []
references:
  - design/helpers/plans.py
  - design/course-decisions/cdr/CDR-010.md
modified_files:
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/render_prerequisites.py
  - design/helpers/test_exercises.py
  - design/helpers/test_labs.py
  - design/helpers/test_plans.py
  - design/labs/README.md
  - design/labs/lifecycle.md
  - design/plans/plan.ncl
  - design/course-decisions/cdr/CDR-010.md
ordinal: 109000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Weekly validation could exit successfully after skipping every plan when labs was absent. Instructors have access to the pinned repository and need reliable validation before generating reports.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Validation and weekly reports fail for a missing or empty labs checkout and succeed with the correct pin.
- [x] #2 Drafts can omit a lab schedule, but an empty record cannot stand in for a missing lab.
- [x] #3 CDR-010 and instructor guidance explain the checkout requirement while preserving independent student access.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The shared plan loader now rejects missing or empty labs directories so validation and report generation agree. Drafts may omit a schedule while instructors develop the week. Published labs remain independent. All 11 plans validated and 120 design tests passed with system Python. The nine registry tests required PyYAML and passed separately in nix develop. Nickel rejected an empty lab record. The prerequisite report and git diff checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Required the pinned labs checkout for weekly validation and reports, removed the empty lab placeholder and clarified instructor and student access in CDR-010 and the guides. All 11 plans and 129 tests passed across two environments. Assessment checks remain in weekly plans.
<!-- SECTION:FINAL_SUMMARY:END -->
