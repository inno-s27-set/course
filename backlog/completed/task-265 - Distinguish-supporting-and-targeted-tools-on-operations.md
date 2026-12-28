---
id: TASK-265
title: Distinguish supporting and targeted tools on operations
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T22:37:24Z'
updated_date: '2026-12-27T22:49:46Z'
labels:
  - curriculum
  - design
dependencies: []
references:
  - design/contracts.ncl
  - design/helpers/course_coverage.py
documentation:
  - doc-17
modified_files:
  - design/contracts.ncl
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render/render_readiness.py
  - design/helpers/render/render_scope.py
  - design/helpers/render/render_tools.py
  - design/helpers/tests/test_operation_checks.py
  - design/helpers/tests/test_operation_coverage.py
ordinal: 160000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Flat operation lists cannot tell a Docker availability probe from intentional Nix practice. Give authors one classification that preserves tool inventories and lets coverage follow the teaching or check context.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Nickel and helper validation accept tools.supporting and tools.targeted on activity and check operations and reject unknown, repeated or overlapping tool references.
- [x] #2 Consumers can enumerate the union without changing unrelated tool lists. Existing course and assessment inputs remain readable during migration without duplicate credit.
- [x] #3 Tests cover staff demonstrations, assumptions, guided and independent practice and checks. Supporting tools never earn practice or assessment credit.
- [x] #4 Derived events retain operation identity, guidance and available tool-specific scope, performance, support and source. Authoring guidance explains both roles.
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
1. Extend shared operation contracts and Python validation with role lists and optional per-tool evidence. Preserve legacy arrays.
2. Update inventory, event and report readers. Keep distinct operation evidence and avoid duplicate legacy credit.
3. Document authoring, test both input formats and run course checks. Leave content migrations to 266 and 267.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept operation tool roles separate from weekly intent, staff supply and lab stacks. Classified operations use direct references with optional details tied to a listed tool. Flat arrays retain their original behavior. Complete check targets supersede legacy tested-tools. Partial declarations retain legacy coverage except for explicitly supporting tools. Matching weekly procedure claims are counted once, preserving different scopes and timing.

New tests exercise exported activity, checkpoint and quiz operations, error cases, tool inventories, repeated targets, guidance, per-tool metadata and weekly claim matching. The first render exposed catalogue variable shadowing in render_tools. Fixed it and regenerated the tool report. Focused validation passed 120 tests and 6 subtests. Lab README checks and Markdown formatting passed.

The full run started before the renderer fix and before adding 18 tests. It passed 357 tests and 508 subtests. All eight failures passed in a fresh pytest --lf run. The focused run included all 18 new tests. Wiki, plan validation, renderers and drift checks passed after the fix. No generated changes or skipped course checks. Git whitespace checks passed on task changes. An unrelated pre-existing whitespace issue remains in backlog/TODO.md.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Activity and check operations now distinguish supporting use from targeted tool learning and assessment. Inventory readers combine both lists. Coverage preserves operation-specific evidence and deduplicates legacy credit. Regression tests and report checks passed across the focused run and failure rerun. Tasks 266 and 267 own content migration and retirement of legacy fields.
<!-- SECTION:FINAL_SUMMARY:END -->
