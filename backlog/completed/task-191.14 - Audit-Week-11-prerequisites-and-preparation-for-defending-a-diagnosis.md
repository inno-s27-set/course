---
id: TASK-191.14
title: Audit Week 11 prerequisites and preparation for defending a diagnosis
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T09:02:30Z'
updated_date: '2026-12-25T09:59:22Z'
labels:
  - curriculum
dependencies:
  - TASK-191.2
references:
  - design/plans/plan/PLAN-11/plan.ncl
documentation:
  - doc-9
modified_files:
  - design/curriculum/reviews/PLAN-11.ncl
parent_task_id: TASK-191
ordinal: 133000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The Week 11 plan may omit knowledge students need to follow explanations or make decisions about defending a diagnosis. Review the actual material alongside the schedule using doc-9.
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
1. Inspect the Week 11 defense schedule, grading prompts, frozen Week 10 replay materials and SWP handover sources.
2. Map independent changed-case demands, conditional participation and review limits in PLAN-11.ncl.
3. Verify sources, timing, indirect paths and slot arithmetic with course_coverage.load_course().
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Used a common defense deadline because no activity IDs exist. Preserved phase instructions, early-pass exemption and hint limits. No mandatory tool or reading deadline inferred. course_coverage.load_course() passed with 9 events, 16 boundaries and 12 demand paths. Checked 27 source references, seven independent checks, Week 10 order, no quiz or lecture, indirect paths without cycles and 25 × 6 + 30 = 180 minutes. No live defense rehearsal or unrelated suites run. No generated outputs affected.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Audited Week 11 replay, oral predictions, independent checks, next-step reasoning and SWP technical handover. Loader and focused validations passed. Frozen workspace restoration and actual slot capacity remain unverified.
<!-- SECTION:FINAL_SUMMARY:END -->
