---
id: TASK-304.15
title: Route instructors from course questions to the right findings
status: To Do
assignee: []
created_date: '2026-12-30T12:51:05Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.4
  - TASK-304.5
  - TASK-304.8
  - TASK-304.9
  - TASK-304.10
  - TASK-304.14
references:
  - README.md
  - design/README.md
  - design/plans/README.md
  - design/checks.md
  - design/model.md
  - design/revision.md
documentation:
  - doc-25
parent_task_id: TASK-304
type: docs
ordinal: 196000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The design index currently presents many similarly named reports. Someone preparing a session or reviewing a change should be able to identify the important findings and open the right week or review from Markdown, even if they never download the explorer.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 design/views/README.md opens with current actionable findings, grouped by confirmed gaps, questions for review and incomplete evidence. Each summary cites its scope, reason and next place to inspect. Counts reconcile with the detailed reports and linked findings are not counted as distinct problems twice.
- [ ] #2 Each course-wide report in doc-25 has a clear question and a working Markdown route. The index explains how to download and open the offline explorer, how to follow external source links and which questions require human judgment.
- [ ] #3 README.md, design/README.md and the curriculum and plan indexes distinguish educational intent, weekly delivery, cross-course review, assessment policy and student revision. Maintain direct paths to the editing guide and validation questions.
- [ ] #4 Verify navigation on a Markdown reader without JavaScript for preparing Week 3, reviewing a Week 4 check, finding unresolved readiness and checking staff capacity. An incomplete week still has a useful route.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
