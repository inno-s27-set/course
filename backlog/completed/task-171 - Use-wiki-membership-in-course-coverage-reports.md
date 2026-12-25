---
id: TASK-171
title: Use wiki membership in course coverage reports
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T16:33:36Z'
updated_date: '2026-12-24T16:57:24Z'
labels:
  - wiki
dependencies:
  - TASK-170
references:
  - design/helpers/render_scope.py
documentation:
  - doc-7
modified_files:
  - design/AGENTS.md
  - design/curriculum/topic-coverage.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/relationships.md
  - design/helpers/render_registry.py
  - design/helpers/render_scope.py
  - design/helpers/test_plans.py
  - design/helpers/test_registry.py
  - design/model.md
  - design/plans/plan.ncl
  - design/registry.ncl
  - design/topics/README.md
ordinal: 99000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The course currently reads Members lists from design guides. Moving these lists into the wiki must preserve the meaning of the teaching evidence.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Course authors can reference wiki topics and examples through the design registry. Invalid references fail validation.
- [x] #2 Coverage uses Nickel membership without reading design topic Markdown. Existing shared members remain traceable and intentional mapping differences are documented.
- [x] #3 Before and after reports and regression tests show that membership and example links alone add no teaching minutes, practice or assessment.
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
1. Export wiki topic and worked example identities from the Nickel catalogue and validate optional plan readings. Render readings separately from teaching links.
2. Group coverage by wiki topic and filter membership to course terms. Document the old and new mappings.
3. Compare weekly evidence with the previous report, test invalid references and shared members, and regenerate and check design outputs.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The registry uses the wiki catalogue paths for all topics and worked examples. Optional weekly readings accept only known topic and example IDs. Scope links them separately from teaching and checks. Coverage uses the Nickel membership of course terms, leaving instructor notes and guide retirement to the migration tasks. The helpers guide explains the design-to-wiki grouping changes.

Compared the report at 454e2f6 with regenerated topic coverage as multisets. All 84 rows (81 distinct) matched exactly, including both published port groups, sources, practice and assessment. Week 3/4/7 minutes remained 170/100/190. Wiki, registry, scope and plan checks passed. The initial plan run passed 33 of 34 tests. Fixed the networking test to find wiki links instead of former guide headings, then reran that test and both new reading tests successfully. All nine registry tests passed. Used a temporary copy with the pinned labs revision because the shared checkout is ahead. Rechecked readiness in a local clone with Git metadata for the lab pin.

All other design helper test suites and the remaining drift checks passed, including all lab README checks and the lab-07 fixture. git diff --check -- design passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Exposed wiki readings and replaced guide parsing with Nickel membership. Independent review matched all 84 rows and weekly totals. Design checks passed with pinned labs. The shared checkout is ahead of the pin and trips the existing guard.
<!-- SECTION:FINAL_SUMMARY:END -->
