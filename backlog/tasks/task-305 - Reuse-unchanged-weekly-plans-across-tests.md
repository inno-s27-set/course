---
id: TASK-305
title: Reuse unchanged weekly plans across tests
status: To Do
assignee: []
created_date: '2026-12-30T14:06:51Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/plans/support.py
  - design/helpers/plans.py
documentation:
  - doc-26
type: enhancement
ordinal: 199000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Weekly plan tests took 210 seconds. Fresh paths can trigger repeated Nickel evaluation of all 11 weeks even when tests read identical inputs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Read-only cases perform fewer Nickel evaluations and the plan group has a lower median runtime using the doc-26 comparison.
- [ ] #2 Source edits and mutations of returned plans stay isolated in individual and combined test runs.
- [ ] #3 The full root suite passes with coverage preserved and before and after timings recorded.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
