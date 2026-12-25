---
id: TASK-191.11
title: Audit Week 8 prerequisites and preparation for CI and test adequacy
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T09:02:26Z'
updated_date: '2026-12-25T09:51:22Z'
labels:
  - curriculum
dependencies:
  - TASK-191.2
references:
  - design/plans/plan/PLAN-08/plan.ncl
documentation:
  - doc-9
modified_files:
  - design/curriculum/reviews/PLAN-08.ncl
parent_task_id: TASK-191
ordinal: 130000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The Week 8 plan may omit knowledge students need to follow explanations or make decisions about CI and test adequacy. Review the actual material alongside the schedule using doc-9.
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
1. Compare Week 8 drafts and testing passages with the opening quiz, pilot and SWP release evidence.
2. Map CI scope, oracle and repair decisions in PLAN-08.ncl with source and availability boundaries.
3. Verify source references, timing and indirect demands using course_coverage.load_course().
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Separated proposed independent prediction from prescribed switch directions. Draft exercises lack scheduled operations. No reading deadline or diagnostic credit inferred. course_coverage.load_course() passed with 29 events, 18 boundaries and 39 demand paths. Checked 50 source references, quiz order, four exercises, indirect CI and oracle paths and absence of cycles. Independently verified all three repair table rows. Runnable workflow and tests absent. Unrelated suites skipped. No generated outputs affected.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Audited Week 8 CI claims, test adequacy, repair comparison, assessments and SWP release evidence. Loader, source and table checks passed. Missing runnable materials and uncertain reading timing limit preparation judgments.
<!-- SECTION:FINAL_SUMMARY:END -->
