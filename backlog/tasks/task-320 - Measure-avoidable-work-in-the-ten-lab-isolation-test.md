---
id: TASK-320
title: Measure avoidable work in the ten-lab isolation test
status: To Do
assignee: []
created_date: '2026-12-30T19:20:31Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_labs.py
documentation:
  - doc-28
  - doc-27
type: spike
ordinal: 207000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The private instructions test took 7.39 s of the 23.74 s lab group. TASK-312 already shares the initial Lab 7 render.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Quantify setup, evaluation and remaining generation costs per lab without double counting.
- [ ] #2 Identify repeated inputs and distinguish them from work needed to check each lab without siblings.
- [ ] #3 Record a measured recommendation in doc-28 that retains all ten isolated checks, including evidence if no change is warranted.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
