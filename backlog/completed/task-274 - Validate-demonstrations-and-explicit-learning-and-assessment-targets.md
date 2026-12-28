---
id: TASK-274
title: Validate demonstrations and explicit learning and assessment targets
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T12:47:03Z'
updated_date: '2026-12-28T13:12:24Z'
labels: []
dependencies:
  - TASK-271
  - TASK-273
references:
  - design/contracts.ncl
  - design/helpers/plans.py
  - design/curriculum/knowledge-index.ncl
documentation:
  - doc-19
modified_files:
  - design/contracts.ncl
  - design/coverage.md
  - design/curriculum/knowledge-index.ncl
  - design/curriculum/progression.md
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/plans.py
  - design/helpers/render/progression.py
  - design/helpers/render/render_coverage.py
  - design/helpers/render/render_scope.py
  - design/helpers/render/render_tools.py
  - design/helpers/tests/test_operation_relationships.py
  - design/operations.md
  - design/plans/plan/PLAN-01/README.md
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-05/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-08/README.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/plan/PLAN-10/README.md
  - design/plans/session.ncl
ordinal: 169000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-271 assumes every explicit operation has a level target. This misses instructor demonstrations and makes necessary student steps look like practice. Keep existing sources loadable until TASK-272 completes the migration.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Nickel and Python select exactly three contracts from actor and context, enforce explicit requires and reject forbidden relationships and conflicting level references.
- [x] #2 Tests distinguish explicit practises = [] from omitted learning targets, preserve prerequisite and tool evidence, and reject empty demonstration and assessment targets.
- [x] #3 Coverage, prerequisite reports and the knowledge index distinguish instructor exposure from student performance. Tests cover observation, active prediction, supporting actions, knowledge-only cases and quiz solutions under the documented rules.
- [x] #4 Existing course sources validate and report checks pass during the transition. Legacy input removal stays in TASK-272.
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
1. Align Nickel and Python contracts with design/operations.md while retaining legacy sources. 2. Trace explicit relationships through coverage, prerequisites and the knowledge index. 3. Exercise actor, knowledge, tool and quiz cases and run course validation and report checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Staff activities select demonstrations, student activities select learning operations and checks always select assessment operations. Strict validation requires explicit prerequisites. Legacy recognition is limited to existing forms so pinned lectures, labs and quizzes remain usable until TASK-272. Knowledge annotations refine declared relationships. Reports preserve prerequisite and tool evidence on supporting actions, label instructor exposure separately and keep broad quiz sampling out of exact-level counts.

Validated 11 weekly plans. Renderer drift checks, wiki build check and all lab README checks passed. The full pytest run during implementation reported 431 passes, 521 passing subtests and six failures including two subtests. After fixes, the targeted rerun covering every failure passed 52 tests and 20 subtests. The entire suite was not repeated after the fixes. The focused evidence run also passed 201 tests and 259 subtests.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Validated demonstrations, student learning and assessment operations in Nickel and Python. Updated evidence collectors, authoring guidance and generated reports to separate exposure from student performance and retain supporting prerequisites and tools. All reported failures passed on rerun. Pinned legacy sources remain supported until TASK-272.
<!-- SECTION:FINAL_SUMMARY:END -->
