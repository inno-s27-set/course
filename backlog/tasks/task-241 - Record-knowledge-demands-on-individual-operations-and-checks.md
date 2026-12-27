---
id: TASK-241
title: Record knowledge demands on individual operations and checks
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T10:21:29Z'
updated_date: '2026-12-27T11:26:25Z'
labels:
  - curriculum
dependencies:
  - TASK-240
references:
  - design/contracts.ncl
  - design/curriculum/coverage.ncl
  - design/helpers/course_coverage.py
  - design/helpers/plans.py
  - design/helpers/README.md
documentation:
  - doc-12
  - doc-9
modified_files:
  - design/contracts.ncl
  - design/curriculum/knowledge-contract.ncl
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/plans.py
  - design/helpers/render/render_coverage.py
  - design/helpers/tests/test_knowledge.py
  - design/helpers/fixtures/knowledge-demands.ncl
ordinal: 164000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
An operation may require a concept, practise a different principle and supply the command. A checkpoint can sample only one part with more help. Item IDs alone cannot distinguish recall from a prediction made with a supplied rule. Preserve the direct references established by TASK-239.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lecture and lab operations can specify the performance for each required, introduced and practised concept or principle. One operation can give different items different roles and performances.
- [x] #2 Each check can identify only the knowledge actions it samples alongside its exact competency levels, guidance, evidence and limits. A knowledge-only prompt can explicitly assess no indicator levels.
- [x] #3 Existing coverage reviews retain the meaning of procedure, changed case, support and unknown information. Legacy references remain traceable without an inferred performance or double counting.
- [x] #4 Validation and regression examples cover mixed roles, multiple actions, a partial check, a supplied procedure and a guided changed case. Existing tool and competency mappings still resolve.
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
1. Share the knowledge action vocabulary and add optional per-item annotations to existing operation and check links.
2. Validate annotations against direct links and preserve actions and case context on a single scheduled event, separate from preparation judgments.
3. Document authoring and test lecture, lab, check and legacy review paths. Run helper tests and renderer checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Knowledge keys must match direct concept or principle links. Keeping all actions on one event preserves counts, ordering and legacy unknowns. Separate case and support fields avoid inferring independence or reinterpreting preparation performance. The storage fixture exercises mixed roles, partial checks, supplied commands, exact levels and checkpoint order.

Full pytest run passed 244 tests and 260 subtests. The expanded knowledge module passed separately with 7 tests and 18 subtests. All 11 plans, 15 design renderer drift checks, wiki, lab README checks and git diff --check passed. No generated changes or skipped checks.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Operations and checks now annotate linked concepts and principles with distinct knowledge actions. Coverage shows the actions and case context without duplicating references. Tests and drift checks passed. TASK-242 covers expectation comparisons and TASK-243 covers weekly pilots.
<!-- SECTION:FINAL_SUMMARY:END -->
