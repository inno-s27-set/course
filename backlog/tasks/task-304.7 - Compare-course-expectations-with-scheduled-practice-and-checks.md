---
id: TASK-304.7
title: Compare course expectations with scheduled practice and checks
status: To Do
assignee: []
created_date: '2026-12-30T12:49:55Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.1
  - TASK-304.2
references:
  - design/curriculum/expectations.md
  - design/curriculum/knowledge.ncl
  - design/curriculum/progression.md
  - design/curriculum/reviews/knowledge-pilot.md
  - design/helpers/render/progression.py
  - design/helpers/tests/test_progression.py
  - TASK-221
documentation:
  - doc-25
  - doc-10
  - doc-12
  - doc-24
parent_task_id: TASK-304
type: enhancement
ordinal: 188000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A broad item match can hide whether the student practises the required action at the intended level and with the intended support. Show where the teaching sequence supports each target and where instructors need to review it. Keep judgments about proficiency thresholds with TASK-221.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 design/views/progression.md compares intended knowledge actions and exact indicator levels with their first and subsequent teaching, guided or independent practice and checks. Summaries lead to detailed weekly evidence and keep pending, excluded, proposed and agreed decisions distinct.
- [ ] #2 Separate missing and additional practice, checks beyond expectations, unresolved mappings and missing checks. Preserve the difference between a missing direct match and a confirmed preparation gap. A planned check confers no attainment or grading change.
- [ ] #3 Tests distinguish the Week 4 loopback recognition target from explanation practice and application requirements. Compare representative Week 3 and 7 cases and all direct occurrence totals with the existing progression analysis, including incomplete weeks.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
