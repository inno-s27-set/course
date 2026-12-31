---
id: TASK-330
title: Carry topic and example records into weekly reading links
status: Done
assignee:
  - '@codex'
created_date: '2026-12-31T14:17:34Z'
updated_date: '2026-12-31T15:16:04Z'
labels:
  - nickel
dependencies:
  - TASK-325
references:
  - design/plans/plan.ncl
documentation:
  - doc-30
modified_files:
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/plans.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/test_weekly_evidence.py
  - design/plans/plan.ncl
  - wiki/contracts.ncl
ordinal: 165000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The optional readings array requires strings and render_scope.py looks up each referenced wiki entry again. Preserve the information needed for a link without exporting a whole article.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Plans accept canonical topic and worked example records and reject unknown targets and other kinds.
- [x] #2 Tests cover absent readings, nested topic paths and example links with unchanged titles, order and destinations. Public exports contain no embedded articles or private fields.
- [x] #3 The readings example in design/helpers/README.md uses records.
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
1. Validate reading records against canonical topic and example bindings and export only ID, title and page. Preserve the assignment join by ID.
2. Render weekly links from the projected fields, update the authoring example and cover absent, invalid and nested readings.
3. Verify weekly pages, plan exports and both explorer snapshots against their baselines.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Resolve topics and worked examples against the registry and expose only id, title and page. The weekly renderer uses these links directly. Reading evidence joins assignments by ID, so readings remain separate from teaching credit. Fixed a recursive binding by giving the exported wiki helpers distinct names.

All 651 pytest tests and 756 subtests passed. A non-failing UnexpectedEof diagnostic in the parallel run did not recur across 46 wiki, reading and evidence tests run serially. All 21 plan and lab exports and both explorer datasets matched the originals. Scope, wiki, lab readme and explorer drift checks, five offline browser tests, Svelte checks, Nickel formatting, ESLint and Prettier passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Weekly plans accept validated topic and example records and render ordered links without exporting article bodies or private fields. Tests cover absent, nested, duplicate, wrong-kind and unknown readings. Existing weekly pages and explorer datasets stayed unchanged. No follow-up required.
<!-- SECTION:FINAL_SUMMARY:END -->
