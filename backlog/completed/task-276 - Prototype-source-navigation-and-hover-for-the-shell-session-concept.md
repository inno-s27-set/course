---
id: TASK-276
title: Prototype source navigation and hover for the shell-session concept
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T18:27:06Z'
updated_date: '2026-12-28T18:52:01Z'
labels: []
dependencies: []
modified_files:
  - design/helpers/render/render_registry.py
  - design/helpers/tests/test_registry.py
  - design/helpers/tests/test_navigation.py
  - design/helpers/README.md
  - design/registry.ncl
  - wiki/shell.ncl
  - wiki/contracts.ncl
ordinal: 171000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
In Lab 1 exercise 1, Nickel shows Dyn and opens the generated registry for shell-session.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Verify hover and definition through nls at the unchanged exercise reference
- [x] #2 Confirm the prototype preserves exported concept values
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
Test whole-topic merging for complete concept groups, add source metadata for shell-session, and compare nls responses and Nickel exports.

Remove the duplicate entry summary and test field documentation on the shared authored term contract.

Exercise hover and definition with nls against the Lab 1 source in a repeatable regression test. Compare all course terms with the wiki and rerun focused checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Whole-topic merges preserve field locations. Keep aliases on mixed topics to exclude non-course entries. A local Concept contract and doc supply hover metadata. Tested with nls 1.16.0, registry generation check, Nickel exports and registry tests (15 passed plus 6 subtests). Full suite skipped for this prototype.

Replaced the local concept summary and kind check with TermSource, shared with the full term contract before ID and key enrichment. Verified authored field hovers and reference hovers in nls. Registry and wiki tests passed (36 tests, 45 subtests), registry check passed and both exports are unchanged.

Added a live nls regression test and documented how to run it. The test skips if nls or the labs checkout is missing. Checked all three groups against course-term filtering. Both complete registry exports match HEAD. Registry generation check and focused pytest run passed (35 tests and 48 subtests). Full suite skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Verified with nls 1.16.0 that Lab 1 exercise 1 shows TermSource and jumps to the shell-session declaration in wiki/shell.ncl. Added regression coverage and author instructions. Both registry exports match HEAD. Only shell-session opts into the source contract and mixed groups retain explicit aliases.
<!-- SECTION:FINAL_SUMMARY:END -->
