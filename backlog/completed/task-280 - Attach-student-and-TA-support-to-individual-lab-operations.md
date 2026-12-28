---
id: TASK-280
title: Attach student and TA support to individual lab operations
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T21:15:26Z'
updated_date: '2026-12-28T21:25:59Z'
labels:
  - labs
  - nickel
dependencies: []
references:
  - design/labs/exercise.ncl
documentation:
  - doc-20
modified_files:
  - design/contracts.ncl
  - design/labs/exercise.ncl
  - design/labs/draft.ncl
  - design/helpers/plans.py
  - design/curriculum/knowledge-index.ncl
  - design/helpers/tests/test_labs.py
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
  - design/labs/README.md
  - design/registry.ncl
  - design/curriculum/tools.md
  - design/curriculum/progression.md
  - design/plans/review.md
ordinal: 175000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Activity support is too coarse to place advice before a particular attempt and recovery help after it. Authors need to keep private solution steps separate from student instructions.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lab operations accept independently optional student and instructor entries for guidance and troubleshooting. Existing operations without them remain valid.
- [x] #2 Student instructions can be matched to the relevant operation in order without duplicating prose or exposing private solution steps.
- [x] #3 Checkpoint questions support optional private follow-ups alongside answers, hints and evidence limits.
- [x] #4 Authoring examples and contract tests cover omitted fields, mixed audiences, invalid references and multiple operations in one activity.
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
1. Extend lab activity operations and checkpoint questions with optional audience support and follow-ups.
2. Validate optional student-section references against unique headings in exercise order for drafts and full exercises.
3. Document examples, test standalone and scheduled contracts and privacy, then run design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Linked operations by the existing unique section headings. This avoids a second copy of student prose or new mandatory IDs. Heading renames must update links. The contract checks an ordered subset so unrelated sections and private solution steps can stay unlinked. The knowledge index now takes guidance classifications from teaching roles and checks, keeping private support records out of reports. Page rendering remains in TASK-281.

Tests passed for labs and prerequisites (28), knowledge (8), and the weekly brief regression (1). The full 463-test run started before the knowledge index fix and was interrupted after 19 tests. Its only failure passed on targeted rerun. Regeneration also refreshed registry layout, progression row order, lecture source links and checkout-specific readiness information.

Validated all 11 plans, regenerated the design reports and passed wiki, design renderer and README drift checks for all ten private labs and the public fixture. git diff HEAD --check passed for design.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added optional guidance and troubleshooting by audience, ordered student-section links and private follow-up questions. Documented and tested mixed audiences, skipped steps, invalid links, drafts and release privacy. Targeted tests and drift checks passed. The full suite was interrupted and the earlier failure passed on rerun. TASK-281 owns rendering the new fields.
<!-- SECTION:FINAL_SUMMARY:END -->
