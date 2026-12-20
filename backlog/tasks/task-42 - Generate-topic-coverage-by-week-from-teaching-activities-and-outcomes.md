---
id: TASK-42
title: Generate topic coverage by week from teaching activities and outcomes
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T22:18:37Z'
updated_date: '2026-12-20T22:38:02Z'
labels: []
dependencies:
  - TASK-41
references:
  - design/helpers/render_scope.py
  - design/weeks/schedule.toml
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/helpers/README.md
  - design/helpers/render_scope.py
  - design/helpers/test_weeks.py
  - design/curriculum/topic-coverage.md
ordinal: 42000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors need to see where individual parts of a topic recur. A manual week list would duplicate plans and drift when problems move.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A generated review links pilot entities to topics, weeks and supporting activities, outcomes or checks, distinguishing exposure, practice and assessment.
- [x] #2 Distinguish incomplete mappings from confirmed gaps. A topic link alone contributes no coverage.
- [x] #3 Tests cover shared entities, activities spanning topics, repeated use across weeks and schedule changes. Shared activities count once in time totals.
- [x] #4 Document regeneration and verify generated outputs with drift checks.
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
1. Share the weekly teaching roles with a generated curriculum review grouped by topic, member and scheduled week. Keep unmapped topic membership separate from evidence.
2. Use explicit per-week reviewed_items to distinguish confirmed gaps from unknown roles. Count each linked teaching activity once.
3. Test overlap, recurrence, reorder and missing evidence. Document, regenerate and run the design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The scope renderer shares teaching rows with the weekly guide. Grouping by catalogue ID preserves shared items across topics. Time comes directly from activities with explicit exposure or practice so joins cannot multiply minutes. Optional reviewed_items confirms completeness per item and week. No existing plan was assumed complete.

All 26 design tests and three renderer drift checks passed. Verified 44 generated links including anchors. In a temporary design copy, --check rejected a deliberately stale topic review. No required checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated and documented topic coverage by scheduled week with separate exposure, practice, assessment and context links. Tests cover overlap, recurrence, schedule changes and confirmed gaps. Only Week 3 currently supplies granular links, totaling 100 activity minutes. Other weeks remain unknown.
<!-- SECTION:FINAL_SUMMARY:END -->
