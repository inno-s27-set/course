---
id: TASK-191.4
title: Audit Week 1 prerequisites and preparation for application setup
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T09:02:18Z'
updated_date: '2026-12-25T09:32:25Z'
labels:
  - curriculum
dependencies:
  - TASK-191.2
references:
  - design/plans/plan/PLAN-01/plan.ncl
documentation:
  - doc-9
modified_files:
  - design/curriculum/reviews/PLAN-01.ncl
parent_task_id: TASK-191
ordinal: 123000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The Week 1 plan may omit knowledge students need to follow explanations or make decisions about application setup. Review the actual material alongside the schedule using doc-9.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lecture and assigned reading passages, lab instructions, starter code, commands and checks have source-linked findings or explicit availability gaps
- [x] #2 Relevant Software Project expectations and planned or authored assessments are traced to demands, including any quiz at session start
- [x] #3 Nickel mappings capture contextual and indirect requirements, uncatalogued items, entry claims, support and review boundaries separately from planned teaching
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
1. Compare Week 1 schedule with authored materials, SWP evidence and assessment timing.
2. Map sourced demands, support, dependencies and review limits in PLAN-01.ncl.
3. Load the course and verify the Week 1 records against doc-9.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Draft prompts lack scheduled operations, so within-exercise order remains unknown. Background claims confer no Python credit. Later quiz blueprints stay in review notes to preserve session timing. course_coverage.load_course() passed with 34 events and 9 boundaries. Verified source paths, three exercises, indirect and unresolved demands and absence of Week 1 cycles. Unrelated suites skipped. No generated outputs affected.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Mapped Week 1 setup, tally, review and readiness demands with SWP and assessment evidence. Course load and focused assertions passed. Missing implementation, command guides and assigned passages limit preparation judgments.
<!-- SECTION:FINAL_SUMMARY:END -->
