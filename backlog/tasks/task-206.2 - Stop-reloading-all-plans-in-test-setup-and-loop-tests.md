---
id: TASK-206.2
title: Stop reloading all plans in test setup and loop tests
status: To Do
assignee: []
created_date: '2026-12-25T21:12:23Z'
labels: []
dependencies: []
references:
  - design/helpers/test_plans.py
  - design/helpers/test_tools.py
  - design/helpers/test_briefs.py
parent_task_id: TASK-206
priority: medium
type: enhancement
ordinal: 154000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
PlanTests.setUp in design/helpers/test_plans.py:47 calls len(load_plans(temp_root)) for every one of the 38 tests only to compute next_week, and unittest folds setUp into the reported call duration (~1.7s per test before the body starts). Loop tests multiply this: test_invalid_teaching_links reloads all plans for each of 11 subtests (16-24s), test_session_budgets and test_tools.py test_invalid_references reload per case, and BriefTests/ToolTests/ReviewTests/ReadinessTests setUp each load plans per test. This is independent of helper-level caching: temp copies have fresh paths per test, so eliminating the calls matters even if caching lands.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 PlanTests.setUp derives next_week without evaluating Nickel
- [ ] #2 Loop tests (invalid teaching links, session budgets, invalid tool references) load plans once per test and copy before mutating per case
- [ ] #3 All existing assertions pass unchanged
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
