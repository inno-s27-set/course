---
id: TASK-317
title: Reduce repeated registry exports in isolated registry tests
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T19:20:28Z'
updated_date: '2026-12-30T19:31:49Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_registry.py
documentation:
  - doc-28
  - doc-27
modified_files:
  - design/helpers/tests/test_registry.py
  - >-
    backlog/docs/doc-28 -
    Pytest-bottlenecks-after-fixture-reuse-and-instructor-view-changes.md
type: enhancement
ordinal: 204000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Registry tests took 16.41 s despite shared template generation in TASK-306. Each test exports from a fresh path, which can prevent reuse.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Show fewer Nickel evaluations for unchanged registry inputs on the same test selection and record paired timings in doc-28.
- [x] #2 Local edits to registry inputs and imports still affect validation, and subsequent checkouts start clean.
- [x] #3 Registry tests pass individually for edit and isolation cases and together as a module.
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
1. Count Nickel calls and time the current registry module in fresh processes.
2. Recreate a fresh checkout at a stable class path so the existing export cache can verify inputs. Add edit and isolation coverage.
3. Repeat the same selection, verify affected cases alone and together, and record the comparison in doc-28.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Recreate the writable course at a stable class path so existing export fingerprints handle edits and imports. This avoids a second cache and leaves production code untouched. Each method needs exclusive access to its class checkout, as in the exercise fixture.

Three fresh runs per version passed the same 14 tests and nine subtests. With the regression, 15 tests and nine subtests passed together. Nine cases passed separately covering isolation, wiki title, non-course tool, competency key and index, stale registry, duplicate key, operation index and indicator references. Scoped git diff --check passed. Full serial verification is scheduled after TASK-318.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Stable paths cut registry module Nickel calls from 198 to 135 and median wall time from 16.236 to 11.619 s. Doc-28 records paired measurements. A regression verifies that registry edits, imported values and cleanup remain visible across checkouts.
<!-- SECTION:FINAL_SUMMARY:END -->
