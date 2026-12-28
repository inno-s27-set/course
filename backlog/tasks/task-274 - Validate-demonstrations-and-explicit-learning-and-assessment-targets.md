---
id: TASK-274
title: Validate demonstrations and explicit learning and assessment targets
status: To Do
assignee: []
created_date: '2026-12-28T12:47:03Z'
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
ordinal: 169000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-271 assumes every explicit operation has a level target. This misses instructor demonstrations and makes necessary student steps look like practice. Keep existing sources loadable until TASK-272 completes the migration.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Nickel and Python select exactly three contracts from actor and context, enforce explicit requires and reject forbidden relationships and conflicting level references.
- [ ] #2 Tests distinguish explicit practises = [] from omitted learning targets, preserve prerequisite and tool evidence, and reject empty demonstration and assessment targets.
- [ ] #3 Coverage, prerequisite reports and the knowledge index distinguish instructor exposure from student performance. Tests cover observation, active prediction, supporting actions, knowledge-only cases and quiz solutions under the documented rules.
- [ ] #4 Existing course sources validate and report checks pass during the transition. Legacy input removal stays in TASK-272.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
