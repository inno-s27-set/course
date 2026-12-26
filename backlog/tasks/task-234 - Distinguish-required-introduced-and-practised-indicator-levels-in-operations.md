---
id: TASK-234
title: Distinguish required, introduced and practised indicator levels in operations
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T18:11:32Z'
updated_date: '2026-12-26T18:34:58Z'
labels:
  - curriculum
dependencies:
  - TASK-232
references:
  - design/contracts.ncl
  - design/helpers/plans.py
documentation:
  - doc-11
modified_files:
  - design/contracts.ncl
  - design/curriculum/coverage.ncl
  - design/helpers/plans.py
  - design/helpers/labs.py
  - design/helpers/course_coverage.py
  - design/helpers/render/render_scope.py
  - design/helpers/render/render_coverage.py
  - design/helpers/render/render_prerequisites.py
  - design/helpers/fixtures/operation-levels.ncl
  - design/helpers/tests/test_operation_levels.py
  - design/helpers/README.md
  - design/model.md
  - design/coverage.md
  - design/curriculum/prerequisites.md
ordinal: 157000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
An operation may supply a decision needed for later independent practice. A competency name alone obscures the preparation students actually receive.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Operation requirements, introductions and practice accept named level references alongside existing concept and principle references. Tool links remain valid.
- [x] #2 A worked activity and tests distinguish guided practice from a later independent requirement without inferring proficiency from the activity outcome.
- [x] #3 Preparation reviews preserve the role and level of each reference and flag unresolved proficiency rather than assuming a default.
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
1. Extend operation references and validate named levels against the existing registry.
2. Preserve exact levels and guidance in reviews and label unresolved competency links.
3. Document and test a worked lab activity, regenerate affected views and run checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Operation lists export stable level IDs. Lab validation and weekly review contracts check catalogue membership. Review histories use exact IDs so a broader competency or a different level cannot supply missing evidence. Guidance stays separate from proficiency, including when an independent operation requires the same level previously practised with help. Existing competency-only links remain visible as unresolved. The worked activity is a public test fixture so the pinned labs and lectures stay unchanged.

Validated all 11 plans, wiki, generated design views, record pages and lab README drift checks including the fixture. Full pytest run passed 234 tests and 238 subtests. The focused rerun passed all four operation-level tests, including two added after full-suite collection. git diff --check passed. No relevant checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added named indicator levels to operation requirements, introductions and practice while preserving tool and legacy links. Regenerated coverage and prerequisite reviews to flag unresolved proficiency. A worked query activity and tests verify exact-level matching and independent requirements without inference from outcomes. Existing broad references still require author judgement to assign a level.
<!-- SECTION:FINAL_SUMMARY:END -->
