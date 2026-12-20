---
id: TASK-23
title: Select ISO 25010 quality scenarios and automated checks for Lecture Polls
status: To Do
assignee: []
created_date: '2026-12-20T09:41:13Z'
updated_date: '2026-12-20T16:16:53Z'
labels: []
dependencies:
  - TASK-21
references:
  - design/topics/quality.md
  - design/topics/testing.md
  - https://www.iso.org/standard/78176.html
  - >-
    https://github.com/inno-s27-set/lecture-polls/blob/main/backlog/tasks/task-1%20-%20Document-ISO-25010-quality-requirements-and-checks-for-Lecture-Polls.md
documentation:
  - doc-1
ordinal: 23000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The lab budget limits hands-on coverage. Instructors need a justified selection of measurable product properties and examples of where automation falls short.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 All nine ISO/IEC 25010:2023 characteristics have a proposed practical, conceptual or deferred status with rationale and time estimates.
- [ ] #2 Each practical choice has a staff-supplied scenario, initial state, metric, threshold, adaptable check, expected evidence and limitation. Illustrative thresholds are identified.
- [ ] #3 Examples cover action count versus actual usability and a load check that could miss lost votes. The scope addresses unit, integration, browser, load, regression and security checks.
- [ ] #4 A worked coverage example distinguishes line and branch coverage and shows a requirement missed even with all branches exercised.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
