---
id: TASK-313
title: Avoid re-evaluating unchanged weeks in edited plan checkouts
status: To Do
assignee: []
created_date: '2026-12-30T16:25:59Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/plans/support.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/plans/test_validation.py
  - design/helpers/tests/plans/test_activities.py
documentation:
  - doc-27
  - doc-26
type: enhancement
ordinal: 207000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
After TASK-310, doc-26 counted 72 matching plan outputs across paths. Tests that change a single source can still evaluate all eleven published weeks. Matching output alone cannot establish safe reuse.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 At least one edited-checkout scenario evaluates fewer unchanged weeks and matches a fresh full load for both valid and invalid inputs.
- [ ] #2 Changed weeks and affected dependencies receive fresh evaluation, cross-week validation still runs and production cache isolation is preserved.
- [ ] #3 Record before and after evaluator counts, timings, isolation checks and serial suite results in doc-27.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
