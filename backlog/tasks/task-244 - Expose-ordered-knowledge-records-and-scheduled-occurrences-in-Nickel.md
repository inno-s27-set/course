---
id: TASK-244
title: Expose ordered knowledge records and scheduled occurrences in Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T13:08:28Z'
updated_date: '2026-12-27T13:14:13Z'
labels: []
dependencies: []
modified_files:
  - design/curriculum/knowledge.ncl
  - design/curriculum/knowledge-index.ncl
  - design/curriculum/progression.md
  - design/helpers/README.md
  - design/helpers/render/progression.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests/test_knowledge.py
  - design/helpers/tests/test_progression.py
  - design/model.md
ordinal: 154000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Course authors need direct lookup of expectations alongside scheduled demands without parsing a report.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Export order and by-id with authored decisions first and remaining terms in first-use order
- [x] #2 Derive linked occurrences from scheduled sources and verify report parity and duplicate validation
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
Collect scheduled knowledge in Nickel, index validated decisions and uses in agreed order, consume in progression and test against the schedule.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Retained a validated decision array to catch duplicates. Nickel indexes all scheduled knowledge uses. Python still computes preparation order and the tests compare both traversals. Add a plan import for each new week. Verified Nickel export, report drift and unchanged findings, Markdown lint, Prettier, whitespace and the full suite. No relevant checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Exported order and by-id for 14 terms and 75 uses across 11 weeks. Only summary row order changed. All 257 tests and 324 subtests passed. Weekly imports remain explicit.
<!-- SECTION:FINAL_SUMMARY:END -->
