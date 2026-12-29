---
id: TASK-286
title: Centralize routine estimates and compare them with student timings
status: To Do
assignee: []
created_date: '2026-12-29T11:28:06Z'
labels:
  - labs
  - nickel
dependencies: []
references:
  - design/helpers/plans.py
documentation:
  - doc-21
ordinal: 163000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Repeated 80-minute allocations hide the individual estimates. TASK-93 needs comparable planned and observed times when students try the labs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 One shared definition supplies the four estimates in doc-21. Labs 02–09 include it by default and Labs 01 and 10 explicitly opt out without authored routine-minutes.
- [ ] #2 All ten labs retain independent session budgets and exercise estimates. Validation rejects over- and under-allocation and TA timing reflects the applicable routine.
- [ ] #3 A documented sample comparison for TASK-93 matches observations by revision and exercise ID or routine activity, preserves estimates and distinguishes incomplete attempts and delays. No live trial is required for this task.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
