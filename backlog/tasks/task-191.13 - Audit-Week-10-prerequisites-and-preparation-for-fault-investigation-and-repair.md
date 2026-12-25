---
id: TASK-191.13
title: Audit Week 10 prerequisites and preparation for fault investigation and repair
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T09:02:29Z'
updated_date: '2026-12-25T09:57:12Z'
labels:
  - curriculum
dependencies:
  - TASK-191.2
references:
  - design/plans/plan/PLAN-10/plan.ncl
documentation:
  - doc-9
modified_files:
  - design/curriculum/reviews/PLAN-10.ncl
parent_task_id: TASK-191
ordinal: 132000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The Week 10 plan may omit knowledge students need to follow explanations or make decisions about fault investigation and repair. Review the actual material alongside the schedule using doc-9.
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
1. Inspect Week 10 schedule, starter, workshop prompts, exam rules, quiz and SWP reporting evidence.
2. Map independent diagnosis, repair and submission demands with precise availability limits in PLAN-10.ncl.
3. Verify source locators, chronology and indirect paths with course_coverage.load_course() and focused starter checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Counted EX-01 and the opening quiz once. Separated supplied procedures from independent reasoning and prototype from assigned variants. course_coverage.load_course() passed with 27 events, 19 boundaries and 34 Week 10 demand paths. Checked 49 source references, five quiz demands, 15+165 minute budget, workshop prompts and indirect paths without cycles. Two backend unit tests passed. Fault and both repairs applied without fuzz in temporary copies and produced distinct tally behavior. No live stack, submission rehearsal or unrelated suites run. No generated files affected.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Audited Week 10 investigation, patch comparison, verification, submission and SWP reporting. Loader, source, unit and isolated patch checks passed. Final assigned variants, timing within drafts and receipt workflow remain unverified.
<!-- SECTION:FINAL_SUMMARY:END -->
