---
id: TASK-300
title: Group weekly knowledge targets by action and use exact levels
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T09:56:33Z'
updated_date: '2026-12-30T11:35:26Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-299
references:
  - design/plans/plan.ncl
  - design/contracts.ncl
  - design/plans/plan
  - design/helpers/tests/test_weekly_intent.py
  - design/helpers/render/render_scope.py
  - design/curriculum/knowledge.ncl
  - design/helpers/README.md
documentation:
  - doc-24
modified_files:
  - design/contracts.ncl
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/render/weekly_intent.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_weekly_intent.py
  - design/operations.md
  - design/plans/plan/PLAN-01/plan.ncl
  - design/plans/plan/PLAN-02/plan.ncl
  - design/plans/plan/PLAN-03/plan.ncl
  - design/plans/plan/PLAN-04/plan.ncl
  - design/plans/plan/PLAN-05/plan.ncl
  - design/plans/plan/PLAN-07/plan.ncl
  - design/plans/plan/PLAN-08/plan.ncl
  - design/plans/plan/PLAN-09/plan.ncl
  - design/plans/plan/PLAN-10/plan.ncl
  - design/plans/review.md
ordinal: 177000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Weekly assumptions and outcomes describe what staff accept on entry and expect at the end of the week. Their current item records and competencies field differ from the operation syntax in doc-24. Authors should be able to compare intent with scheduled practice and checks without deriving expectations from the schedule.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every weekly inputs.assumed and outcomes.expected declaration and its fixtures use knowledge.<action> for concept and principle lists and levels for exact competency levels. The weekly contract rejects the former knowledge array and competencies field.
- [x] #2 Tests distinguish an omitted category from explicit knowledge = {} or levels = []. The same item can have different actions or appear in both assumptions and outcomes. Duplicate pairs and invalid references fail.
- [x] #3 Weekly intent and evidence reviews retain each authored expectation, background claim, scope, tool choice and dependency. Removing a scheduled opportunity still exposes a gap without changing intent. Course-wide decisions and high-level competency references keep their own formats.
- [x] #4 All eleven plans validate, the weekly authoring examples match the new syntax and regenerated reviews show no unexplained change in assumptions, targets or evidence.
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
1. Reuse action groups with weekly uniqueness and exact levels.
2. Migrate plan data, review logic, tests and authoring guidance.
3. Compare targets and regenerate reviews, validate plans and run tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Shared the action-name contract with operations while keeping per-action uniqueness in weekly intent. Reviews read levels and retain the existing competencies label. Compared all eleven plan sources with HEAD after normalizing the syntax and found no other changes. All eleven plans validated. Focused tests passed (26 tests and 30 subtests), as did lab README checks.

All renderers and drift checks in design/AGENTS.md passed, including wiki and lab checks. Verified generated differences consist solely of plan line numbers in tools.md and nine input hashes in review.md. Full pytest passed with 534 tests and 724 subtests. git diff --check passed. No checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated nine weekly plans, their contract, examples, fixtures and review logic to action groups and exact levels. All eleven plans validate and regenerated reviews preserve assumptions, targets and evidence. Full tests and drift checks passed. Legacy operation annotations remain in scope for TASK-303.
<!-- SECTION:FINAL_SUMMARY:END -->
