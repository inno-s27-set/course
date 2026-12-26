---
id: TASK-206.2
title: Stop reloading all plans in test setup and loop tests
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T21:12:23Z'
updated_date: '2026-12-25T21:26:32Z'
labels: []
dependencies: []
references:
  - design/helpers/test_plans.py
  - design/helpers/test_tools.py
  - design/helpers/test_briefs.py
modified_files:
  - design/helpers/test_plans.py
  - design/helpers/test_tools.py
  - design/helpers/test_briefs.py
  - design/helpers/test_competencies.py
  - design/helpers/test_readiness.py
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
- [x] #1 PlanTests.setUp derives next_week without evaluating Nickel
- [x] #2 Loop tests (invalid teaching links, session budgets, invalid tool references) load plans once per test and copy before mutating per case
- [x] #3 All existing assertions pass unchanged
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Read test_plans.py/test_tools.py/test_briefs.py setUp and loop tests; derive next_week without Nickel (count PLAN folders on disk / static fixture)
2. Loop tests load plans once per test and deepcopy before mutating per subtest/case
3. Check BriefTests/ToolTests/ReviewTests/ReadinessTests setUp reloads; eliminate redundant loads without changing assertions
4. Verify all assertions unchanged (diff review), run affected test files, record timing
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
PlanTests.setUp now derives next_week by counting PLAN-* folders in the copied records tree instead of len(load_plans(self.root)) (no Nickel in setUp for any of the 38 tests); equivalent on the pristine copy where load_plans enumerates exactly PLAN-01..11.
Loop tests load once and deepcopy per case: test_plans test_invalid_teaching_links (11 subtests, each overwrites one field and expects an error), test_session_budgets (reuses draft() load, deepcopy per lecture/lab kind), test_tools test_invalid_references (deepcopy(self.pilot) per tools case), plus the analogous test_competencies test_invalid_pilot_mappings loop where cases 1-3 mutate activities[0] cumulatively if reused.
BriefTests/ReviewTests/ToolTests/ReadinessTests setUps moved their default-root load_plans()/load_competencies() to setUpClass with deepcopy in setUp, preserving within-test aliasing (plan is plans[count], profiles is data[pilot], quiz recomputed from the copied pilot) and per-test isolation; Readiness requirements computed once from the pristine plan before the per-copy implementation/lab_pin/environment mutations. PlanTests body loads and draft() left alone: the per-test temp copytree is needed by file-writing tests.
Evidence: affected five files 101.04s/75 passed before, 75.26s after (sub-agent); coordinator re-run 75 passed, 47 subtests, 76.07s, and git diff contains no assert/assertRaises lines. test_plans --durations=10: slowest <=2.82s, neither loop test appears.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Test setUps and loop tests no longer reload all plans per test/case: PlanTests.setUp counts PLAN-* folders for next_week with no Nickel evaluation, invalid-teaching-links/session-budgets/invalid-references loops load once and deepcopy per case, and Brief/Review/Tool/Readiness setUps load once per class and deepcopy per test. No assertion lines changed. Affected files: 75 passed, 101.04s -> ~75s.
<!-- SECTION:FINAL_SUMMARY:END -->
