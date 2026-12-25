---
id: TASK-191.15
title: Generate the instructor coverage table and gap report
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T09:02:31Z'
updated_date: '2026-12-25T10:03:39Z'
labels:
  - curriculum
dependencies:
  - TASK-191.3
references:
  - design/README.md
documentation:
  - doc-9
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/helpers/README.md
  - design/helpers/render_coverage.py
  - design/coverage.md
parent_task_id: TASK-191
ordinal: 134000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors need a single view of timing and preparation across weeks.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 design/coverage.md includes lifecycle and location tables, summary counts and linked findings with paths
- [x] #2 All catalogue items and contextual tool uses show the applicable milestones and both judgements, including unknown and unused items
- [x] #3 The design index and regeneration guide link the report and its sources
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
1. Render doc-9 definitions, catalogue milestones and per-path judgements from course_coverage.
2. Link the report and inputs from the index and regeneration instructions.
3. Generate and verify completeness, links, drift and analysis tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused course_coverage judgements and partial ordering. Separate planned and authored rows preserve unknowns and tied earliest candidates. Per-item details retain later demands and edge reasons. Verified 250 rows, all 587 paths and 231 distinct report links including anchors. All 10 test_course_coverage tests, Markdown formatting, renderer --check and git diff --check passed. Skipped unrelated renderers and full course suite because no shared inputs changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated the linked instructor report and documented regeneration. All 69 catalogue items and 56 uncatalogued targets are represented. Drift and analysis checks passed. Two planned introductions lack mapped uses and 586 demand paths remain unknown pending evidence review.
<!-- SECTION:FINAL_SUMMARY:END -->
