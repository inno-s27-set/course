---
id: TASK-229
title: Key authored lecture session slides by ID in Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T16:58:43Z'
updated_date: '2026-12-26T17:55:49Z'
labels: []
dependencies: []
references:
  - lectures/lecture-02/session.ncl
modified_files:
  - design/plans/review.md
  - design/contracts.ncl
  - design/helpers/README.md
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/plans/lecture_slides.json
  - lectures/lecture-01/session.ncl
  - lectures/lecture-02/session.ncl
  - lectures/lecture-03/session.ncl
  - lectures/lecture-04/session.ncl
  - lectures/lecture-05/session.ncl
  - lectures/lecture-06/session.ncl
  - lectures/lecture-08/session.ncl
  - lectures/lecture-09/session.ncl
  - lectures/lecture-10/session.ncl
ordinal: 152000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Most session files embed slide IDs in ordered arrays. Named definitions would make teaching metadata directly accessible. Lecture 07 already derives the sequence from keyed material and section lists.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Manually authored session slides use their existing IDs as field names without repeating them in definitions. Lecture 07 retains a single source for its derived sequence.
- [x] #2 Each explicit order list appears immediately above its corresponding record. Validation rejects duplicate, missing and unknown keys, with tests for each case.
- [x] #3 Regression tests preserve slide IDs, sequence, teaching coverage and BOPPPS metadata across all sessions.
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
1. Capture the ten original session exports.
2. Derive slide IDs from named fields and reuse contracts.ordered for nine authored sequences. Preserve Lecture 07.
3. Check named access, invalid orders and full slide metadata, document authoring, and run plan and renderer checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused the existing check ID derivation and ordered permutation contract. The nine literal slide-by-id records support direct Nickel access while not_exported keeps the renderer interface stable. Lecture 07 retains its section-derived order. A fixture captured before migration preserves all 57 slides. Full session exports matched across all ten lectures.

Validated 11 plans. All 229 tests and 227 subtests passed, including three invalid orders. Wiki, lab README and design renderer checks passed after regenerating the nine affected input revisions in the planning review. No relevant checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Keyed nine authored slide sequences by ID, documented named access and preserved Lecture 07. All ten exports matched the baseline. The regression fixture covers slide order, teaching and BOPPPS. No remaining implementation work.
<!-- SECTION:FINAL_SUMMARY:END -->
