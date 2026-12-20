---
id: TASK-42
title: Generate topic coverage by week from teaching activities and outcomes
status: To Do
assignee: []
created_date: '2026-12-20T22:18:37Z'
labels: []
dependencies:
  - TASK-41
references:
  - design/helpers/render_scope.py
  - design/weeks/schedule.toml
ordinal: 42000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors need to see where individual parts of a topic recur. A manual week list would duplicate plans and drift when problems move.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A generated review links pilot entities to topics, weeks and supporting activities, outcomes or checks, distinguishing exposure, practice and assessment.
- [ ] #2 Distinguish incomplete mappings from confirmed gaps. A topic link alone contributes no coverage.
- [ ] #3 Tests cover shared entities, activities spanning topics, repeated use across weeks and schedule changes. Shared activities count once in time totals.
- [ ] #4 Document regeneration and verify generated outputs with drift checks.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
