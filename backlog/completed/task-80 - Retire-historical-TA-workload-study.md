---
id: TASK-80
title: Retire historical TA workload study
status: Done
assignee: []
created_date: '2026-12-21T08:47:43Z'
updated_date: '2026-12-21T08:48:14Z'
labels: []
dependencies:
  - TASK-79
modified_files:
  - design/README.md
  - design/checks.md
  - design/curriculum/weeks.md
  - design/handoff.md
  - design/helpers/README.md
  - design/helpers/simulate_workload.py
  - design/helpers/test_workload.py
  - design/studies/ta-workload/README.md
ordinal: 41000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-79 removed Debugging Gym references from design and renamed the historical workload study to historical/week-7.md/.toml. The current TA workload study in studies/ta-workload/scenarios.toml already supersedes it: simulate_workload.py --plan PLAN-007 and --all drive the same Late rush and Six earlier checks scenarios from teaching plans, reproducing the historical Week 7 results. Retiring the historical study removes the duplicate fixed-input replay path and its --historical simulator mode.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 design/studies/ta-workload/historical/ is removed and no --historical mode or historical() function remains in simulate_workload.py
- [x] #2 No links to historical/week-7 remain under design/ and local links in changed files resolve
- [x] #3 Current study still works: simulate_workload.py --plan PLAN-007 reproduces Late rush 8/9 due and 1/14 leave, Six earlier checks 9/9 due and 8/14 leave
- [x] #4 design/helpers/test_workload.py passes without the historical scenario test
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
1. Delete design/studies/ta-workload/historical/ and remove historical() and --historical from simulate_workload.py
2. Remove test_historical_scenarios from test_workload.py
3. Repoint or remove historical references in studies README, design README, checks.md, curriculum/weeks.md, handoff.md, and helpers README to the current plan-driven study
4. Verify with grep, --plan PLAN-007/--all, test_workload.py, renderer checks, and local-link check
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Deleted design/studies/ta-workload/historical/ (week-7.md/.toml from TASK-79 rename), removed historical() and --historical from simulate_workload.py, and removed test_historical_scenarios from test_workload.py. Repointed studies/README, design/README, checks.md, curriculum/weeks.md, handoff.md, and helpers/README to the current plan-driven study (scenarios.toml, --plan/--all). Verified: grep under design/ finds no historical/week-7, --historical, or historical() references; --plan PLAN-007 reproduces Late rush due 8/9 leave 1/14 and Six earlier checks due 9/9 leave 8/14; --all runs; local links in changed files resolve; renderer --check passes; test_workload (3), test_plans (17), test_competencies (8), test_tools (6) pass. TASK-79 AC #4 (preserve historical study) is superseded by this task.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Retired the historical TA workload study: deleted design/studies/ta-workload/historical/, removed simulate_workload.py --historical/historical() and its regression test, and repointed all design references to the current plan-driven study in scenarios.toml (--plan/--all). Verified PLAN-007 output reproduces the former historical Late rush/Six earlier checks results, design-wide grep is clean, local links resolve, renderer checks pass, and test_workload/test_plans/test_competencies/test_tools pass. Limitation: TASK-79/80 backlog records mention the retired paths historically; changes remain uncommitted alongside TASK-79.
<!-- SECTION:FINAL_SUMMARY:END -->
