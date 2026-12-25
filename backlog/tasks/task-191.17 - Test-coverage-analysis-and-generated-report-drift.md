---
id: TASK-191.17
title: Test coverage analysis and generated report drift
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T09:02:34Z'
updated_date: '2026-12-25T10:09:45Z'
labels:
  - curriculum
dependencies:
  - TASK-191.15
  - TASK-191.16
references:
  - design/checks.md
documentation:
  - doc-9
modified_files:
  - design/AGENTS.md
  - design/checks.md
  - design/helpers/README.md
  - design/helpers/render_coverage.py
  - design/helpers/render_revision.py
  - design/helpers/test_course_coverage.py
parent_task_id: TASK-191
ordinal: 136000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Incomplete mappings and ambiguous order can produce misleading results.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Fixtures exercise transitive paths, cycles, differing uses of one tool, entry evidence, reading and lab timing, uncertain order and incomplete reviews
- [x] #2 Both outputs have repeatable drift checks and documented validation commands
- [x] #3 Curriculum findings remain advisory and separate from structural failures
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
1. Extend existing analysis fixtures to distinguish supplied and independent curl uses and verify advisory findings.
2. Exercise both renderer check modes on current, stale and missing temporary reports.
3. Document and run unit tests and both real drift checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Extended existing path, cycle, entry, timing, uncertain order and partial review fixtures with two curl operations. Callable CLI entry points exercise both renderers against temporary files with a stub formatter to avoid modifying shared pages. A curriculum error permits checking, stale and absent pages fail without writes, and invalid operation references raise ValueError. All 12 tests passed. Both real --check runs passed with full formatting, as did git diff --check. Unrelated suites skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added operation-specific regression coverage, tested both report checks and documented validation and regeneration. All 12 tests and both real drift checks passed. Generated pages are current. Curriculum findings remain advisory for TASK-191.18.
<!-- SECTION:FINAL_SUMMARY:END -->
