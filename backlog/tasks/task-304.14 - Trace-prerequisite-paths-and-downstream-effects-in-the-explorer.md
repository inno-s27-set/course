---
id: TASK-304.14
title: Trace prerequisite paths and downstream effects in the explorer
status: To Do
assignee: []
created_date: '2026-12-30T12:50:38Z'
labels:
  - design
  - curriculum
  - instructor-views
  - explorer
dependencies:
  - TASK-304.8
  - TASK-304.13
references:
  - design/curriculum/prerequisites.ncl
  - design/helpers/course_coverage.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_prerequisites.py
  - design/assessment/competency-evidence.md
  - design/model.md
documentation:
  - doc-25
  - doc-9
  - doc-24
parent_task_id: TASK-304
type: feature
ordinal: 195000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A teacher considering moving or removing an activity needs to see later uses. A reviewer starting from an assessment needs the reverse path to earlier opportunities. Use the same cited relationships and judgments as the Markdown reports so the browser does not invent preparation or readiness claims.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 From an exercise, check or performance, an instructor can follow direct and indirect requirements back to earlier matching events, later teaching and relevant entry assumptions. Show source, timing, supplied help, guidance and the reason each step counts or remains unresolved.
- [ ] #2 From an activity or learning item, an instructor can inspect later dependent operations, exercises and checks, including other mapped opportunities. Separate explicit sequencing links from learning requirements and label possible effects of a move as candidates for review.
- [ ] #3 Assessment detail shows publishable target, level, sampling, individual or group evidence and limitations consistent with assessment.md. Unreviewed paths, cycles and unavailable evidence are visible and traversal always terminates.
- [ ] #4 Offline tests cover a check with more than one target, an indirect prerequisite, a cycle, uncertain ordering and an alternative earlier opportunity. Match findings to the Markdown views and confirm both directions of navigation.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
