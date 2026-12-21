---
id: TASK-73
title: Tie each teaching plan ID to its week
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T06:32:08Z'
updated_date: '2026-12-21T06:33:47Z'
labels: []
dependencies: []
modified_files:
  - design/AGENTS.md
  - design/curriculum/scope.md
  - design/curriculum/topic-coverage.md
  - design/glossary.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/relationships.md
  - design/helpers/render_competencies.py
  - design/helpers/render_scope.py
  - design/helpers/render_tools.py
  - design/helpers/test_plans.py
  - design/helpers/test_tools.py
  - design/model.md
  - design/plans/PLAN-001/README.md
  - design/plans/PLAN-002/README.md
  - design/plans/PLAN-003/README.md
  - design/plans/PLAN-004/README.md
  - design/plans/PLAN-005/README.md
  - design/plans/PLAN-006/README.md
  - design/plans/PLAN-007/README.md
  - design/plans/PLAN-008/README.md
  - design/plans/PLAN-009/README.md
  - design/plans/PLAN-010/README.md
  - design/plans/PLAN-011/README.md
  - design/plans/README.md
  - design/plans/schedule.toml
ordinal: 34000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Supersede TASK-72's independent ordering so editors move content between fixed weekly plans.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Plan numbers determine weeks without a reorderable schedule.
- [x] #2 Guidance and tests reflect fixed weeks and generated reviews stay current.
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
Discover consecutive weekly plan directories, remove the order file, update guidance and tests, then regenerate and verify reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The loader validates consecutive IDs from PLAN-001 to catch missing weeks. All reviews use the validated week. Existing content and prerequisite keys remain unchanged.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Removed the independent order file and documented how to move content between fixed weekly plans. All 31 helper tests, three renderer drift checks and git diff --check for design passed. All 11 current weeks retain their content. New plans must use the next week number.
<!-- SECTION:FINAL_SUMMARY:END -->
