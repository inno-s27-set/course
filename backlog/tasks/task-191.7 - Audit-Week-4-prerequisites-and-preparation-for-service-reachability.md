---
id: TASK-191.7
title: Audit Week 4 prerequisites and preparation for service reachability
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T09:02:21Z'
updated_date: '2026-12-25T09:39:58Z'
labels:
  - curriculum
dependencies:
  - TASK-191.2
references:
  - design/plans/plan/PLAN-04/plan.ncl
documentation:
  - doc-9
modified_files:
  - design/curriculum/reviews/PLAN-04.ncl
parent_task_id: TASK-191
ordinal: 126000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The Week 4 plan may omit knowledge students need to follow explanations or make decisions about service reachability. Review the actual material alongside the schedule using doc-9.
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
1. Check quiz timing, lecture and networking passages, lab operations, SWP release requirements and assessments.
2. Map contextual reachability and build evidence in PLAN-04.ncl, separating planned probes from available materials.
3. Load the course and verify source locators, ordering, checks and indirect paths.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Separated direct client probes from SSH viewer access and checkout from running identity. No reading deadline or entry proficiency assumed. course_coverage.load_course() passed with 12 contextual operations, 14 boundaries and 91 demand paths. Verified 48 source references, five opening quiz demands, three exercises, two practical checks, indirect paths and absence of Week 4 cycles. Unrelated suites skipped. No generated outputs affected.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Audited Week 4 service reachability, release verification and assessment preparation. Loader and focused checks passed. Missing API, events and build ID prevent live verification. Reading completion remains unknown.
<!-- SECTION:FINAL_SUMMARY:END -->
