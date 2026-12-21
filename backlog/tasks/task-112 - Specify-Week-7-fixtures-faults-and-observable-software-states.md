---
id: TASK-112
title: Specify Week 7 fixtures, faults and observable software states
status: To Do
assignee: []
created_date: '2026-12-21T15:36:17Z'
labels:
  - curriculum
dependencies:
  - TASK-110
references:
  - design/software-variants/sv/SV-007.md
documentation:
  - doc-3
ordinal: 73000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The weekly scope needs to distinguish a working reference from two faults and staged repairs even when final tallies coincide. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 SV-007 identifies fixtures, transitions, reset, observations, constraints, hidden details and acceptance scenarios for each required state.
- [ ] #2 Each scheduled activity and check resolves to its required state and observations or explicitly needs no software. Broken references fail validation.
- [ ] #3 The working, 3/0, 2/0 and repaired states retain identity and control observations. Capability support remains unverified until tested.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
