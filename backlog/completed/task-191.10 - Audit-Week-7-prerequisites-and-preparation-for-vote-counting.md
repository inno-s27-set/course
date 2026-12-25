---
id: TASK-191.10
title: Audit Week 7 prerequisites and preparation for vote counting
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T09:02:25Z'
updated_date: '2026-12-25T09:48:46Z'
labels:
  - curriculum
dependencies:
  - TASK-191.2
references:
  - design/plans/plan/PLAN-07/plan.ncl
documentation:
  - doc-9
modified_files:
  - design/curriculum/reviews/PLAN-07.ncl
parent_task_id: TASK-191
ordinal: 129000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The Week 7 plan may omit knowledge students need to follow explanations or make decisions about vote counting. Review the actual material alongside the schedule using doc-9.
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
1. Inspect authored lecture SQL, starter implementation, exercise commands, quizzes, grading checks and SWP sources.
2. Map evidence to ordered operations and distinguish working app, replay, candidates and grading in PLAN-07.ncl.
3. Verify locators, timing and dependency paths with course_coverage.load_course() and focused fixture checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Separated first attempts from later hints, working API from local replay, and function checks from proposed grading. course_coverage.load_course() passed with 16 contextual operations, 19 boundaries and 142 Week 7 demand paths. Verified 66 source references, five opening demands, nine named checks, handler order and indirect paths without cycles. Lecture SQL passed in SQLite. Both patch sequences applied and reversed in a temporary copy. Isolated tally checks used fixture inputs. PostgreSQL, deployed API and unrelated suites were not run. No generated files affected.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Mapped Week 7 vote counting, source evidence, assessments and SWP transfer. Loader, source and focused fixture checks passed. Earlier unaided route matching, independent input choice and reading deadlines remain uncertain. Local replay does not verify deployment.
<!-- SECTION:FINAL_SUMMARY:END -->
