---
id: TASK-191.5
title: Audit Week 2 prerequisites and preparation for merged poll results
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T09:02:19Z'
updated_date: '2026-12-25T09:34:52Z'
labels:
  - curriculum
dependencies:
  - TASK-191.2
references:
  - design/plans/plan/PLAN-02/plan.ncl
documentation:
  - doc-9
modified_files:
  - design/curriculum/reviews/PLAN-02.ncl
parent_task_id: TASK-191
ordinal: 124000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The Week 2 plan may omit knowledge students need to follow explanations or make decisions about merged poll results. Review the actual material alongside the schedule using doc-9.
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
1. Trace the opening quiz to Week 1 and compare Week 2 plans with lecture, lab, assessment and SWP sources.
2. Map revision, link, review, CI and staging demands and evidence limits in PLAN-02.ncl.
3. Verify source locators, quiz order and indirect paths with course_coverage.load_course().
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Placed all five Week 1 blueprint demands at quiz_start. Kept proposed VM commands separate from draft prompts without scheduled operations. No individual entry credit inferred from setup. course_coverage.load_course() passed with 34 events, 9 boundaries and 36 demand paths. Verified sources, line ranges, exercise headings and checks, quiz chronology, indirect deployment requirement and no Week 2 cycles. Unrelated suites skipped. No generated outputs affected.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Mapped the Week 2 opening quiz, review, CI and staging demands, SWP expectations and assessment transfer. Course load and focused checks passed. Missing runnable starter, lecture walkthrough, assigned passages and actual quiz items limit preparation judgments.
<!-- SECTION:FINAL_SUMMARY:END -->
