---
id: TASK-324.4
title: Explain pair work, practical checks and permitted help
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:51:02Z'
updated_date: '2026-12-30T22:08:57Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.1
references:
  - design/delivery/collaboration.md
  - design/delivery/independent-work.md
  - design/assessment/assessment.md
  - design/delivery/lab-lifecycle.md
documentation:
  - doc-29
modified_files:
  - students/labs.md
  - students/independent-work.md
  - students/README.md
  - students/faq.md
  - design/delivery/collaboration.md
  - design/delivery/independent-work.md
  - design/assessment/assessment.md
parent_task_id: TASK-324
type: docs
ordinal: 186000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students switch between paired work in separate forks and individual demonstrations. They need to know whose work to show, how to get a review and what help is allowed in each setting.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 students/labs.md covers public fork safety, author and reviewer roles, partner absence, approval after edits, requesting a practical check, attendance and early departure with links to confirmed rules.
- [x] #2 students/independent-work.md distinguishes partner and TA help, references, supplied repairs, AI use and individual decisions in practice, checks, quizzes, investigation and defense.
- [x] #3 Student routines have one maintained home linked from the handbook and relevant FAQ entries. Staff walkthroughs, calibration and trials remain in design and lab-specific commands stay in released labs.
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
1. Move recurring fork, review and assistance instructions to the two student guides, preserving staff anchors and examples.
2. Connect check and attendance guidance to confirmed policy and update handbook and FAQ routes.
3. Trace common scenarios and check links, formatting and whitespace.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved student routines into the handbook and retained staff anchors for pinned and generated consumers. Traced replacement reviews, report-only changes, queue requests, guided checks and early departure against policy. Compared permitted help across all five activities. ESLint, Prettier, scoped whitespace and all 104 handbook and delivery links passed. Both new assessment links resolve. One existing staff-only Toolkit report link depends on the external checkout and resolves locally. No generated files changed. Live SET site and GitHub workflows were not tested.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added linked lab and independent-work guides and updated the FAQ, staff procedures and assessment links. Verified local routes, policy scenarios and formatting. Service behavior remains outside this documentation review.
<!-- SECTION:FINAL_SUMMARY:END -->
