---
id: TASK-324.13
title: Show weekly time commitments and exercise estimates
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:52:00Z'
updated_date: '2026-12-30T22:44:13Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.10
references:
  - design/views/workload.md
  - design/helpers/render/render_workload.py
  - design/constraints/con/course-workload.md
  - design/plans/README.md
documentation:
  - doc-29
modified_files:
  - design/helpers/render/render_workload.py
  - design/helpers/tests/test_workload_view.py
  - design/helpers/README.md
  - students/views/README.md
  - students/views/workload.md
parent_task_id: TASK-324
type: feature
ordinal: 195000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The workload review mixes learner budgets with TA capacity. Students need to plan their week and pace exercises without treating an estimate as a deadline.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 students/views/workload.md separates scheduled sessions, exercise estimates where available, shared lab routines and independent preparation for every week with links back to the roadmap.
- [x] #2 Week 1 preparation, quiz revision and the investigation and defense are counted in the correct periods. Unknowns, estimates and actual time limits are explicitly distinguished.
- [x] #3 Tests reconcile totals with shared workload inputs without double counting and exclude TA queues, staffing scenarios and other instructor-only detail.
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
1. Reuse session, routine, task and independent budgets in the workload renderer. 2. Add weekly student estimates, revision links and confirmed limits to the handbook. 3. Check all weeks, partial plans, staff exclusions and regeneration.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Use the shared course budget and student exercise titles. Count routine time and the last quiz inside the lab, and leave the defense slot length unconfirmed because the group reservation and staff pilot do not establish it.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated a weekly student time guide with linked revision, setup, exercise estimates and assessment limits. Nine workload tests passed, covering totals, links, staff exclusions and incomplete schedules. Regenerated both workload pages and ran --check and scoped whitespace checks. Only targeted tests ran. Exercise times remain estimates and students need Moodle for assigned defense slots.
<!-- SECTION:FINAL_SUMMARY:END -->
