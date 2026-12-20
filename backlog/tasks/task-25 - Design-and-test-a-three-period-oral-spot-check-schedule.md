---
id: TASK-25
title: Design and test a three-period oral spot-check schedule
status: To Do
assignee: []
created_date: '2026-12-20T16:00:04Z'
labels: []
dependencies: []
references:
  - design/assessment/assessment.md
  - design/pilots/week7/week7-workload.md
  - design/pilots/week7/simulate_week7.py
documentation:
  - doc-1
ordinal: 25000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
One TA supports 25 students who may need help at the same time. Moving debugger practice into labs frees defense time, but the busiest lab may combine first-time debugger setup with 13 scheduled visits. Estimate feasibility before changing passing rules.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The preferred pilot assigns one visit per student for investigation in labs 2–4, debugger use in 5–6 and evaluation in 7–9. Each period distributes 25 visits evenly.
- [ ] #2 A timed example per period pairs a published prompt with a live action, explanation, one follow-up and TA guidance. Guided participation counts without points or a proficiency threshold.
- [ ] #3 The proposed roster, queue, offline records, Moodle export, make-ups and early departure rules handle three periods. Only due or overdue checks affect departure. Show how an unserved timely request is handled.
- [ ] #4 A reproducible workload comparison covers 3 + 2 + 3, 3 + 3 + 2 and two checks with sampled debugger use. Include setup, technical questions, transitions, guided retries, overdue visits and departure rushes.
- [ ] #5 Report TA minutes, help and check waits, missed visits and departure reviews by scenario. Specify what to measure in a live pilot and when to reduce the load. Label simulated results separately.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
