---
id: TASK-284
title: Derive lab identities and introduce each lab to students
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T11:28:03Z'
updated_date: '2026-12-29T12:00:27Z'
labels:
  - labs
  - nickel
dependencies: []
references:
  - design/labs/lab.ncl
documentation:
  - doc-21
modified_files:
  - design/curriculum/knowledge.ncl
  - design/helpers/README.md
  - design/helpers/fixtures/lab-07/README.md
  - design/helpers/fixtures/lab-07/TA.md
  - design/helpers/fixtures/lab-07/lab/lab.ncl
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render/render_lab_readmes.py
  - design/helpers/tests/exercise_sources.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_labs.py
  - design/helpers/tests/test_operation_checks.py
  - design/helpers/tests/test_registry.py
  - design/labs/README.md
  - design/labs/lab.ncl
  - design/labs/lifecycle.md
  - design/labs/schedule.ncl
  - design/plans/review.md
  - labs
ordinal: 161000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Authors repeat lab numbers in IDs and headings. The purpose line often repeats the exercise list without explaining why the work matters. Use Lab 03 in doc-21 as the example.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All ten labs derive identity from their directory without authored IDs and retain stable scoped references in schedules, standalone validation and pinned checkouts.
- [x] #2 Both root views show Lab NN and a shared intro that establishes context without revealing the solution. Authored overview titles and purposes are retired.
- [x] #3 Explicit EX-NN imports use unquoted keys. Generated pages preserve exercise order, setup, evidence, closing instructions, draft warnings and TA privacy.
- [x] #4 Tests cover invalid lab identities, stable references, page regeneration and release boundaries. Authoring examples reflect the new fields.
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
1. Derive the lab scope from the source directory before Nickel qualifies exercises, and verify weekly and standalone loading.
2. Migrate the fixture and ten private schedules to shared introductions, preserve guidance, regenerate both views and update authoring docs.
3. Test invalid inputs, stable references, regeneration and release privacy. Verify the labs pin, course renderers and test suite.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Separated the closed authoring contract from schedule.ncl so an authored ID cannot override the directory, even when the supplied ID matches. Standalone and weekly exports pass the lab directory identity into the same Nickel function. The direct Nickel knowledge review uses the matching plan week, which the weekly loader verifies. Kept checkout-relative import paths because resolving symlinks caused Nickel to apply distinct contracts to the same registry values. Regenerated the fixture and all ten root page pairs. The local labs commit is c45d434.

Validated all 11 plans and ran the entire pytest suite in groups, with 469 tests and 565 subtests passing. Wiki, all design renderer drift checks, ten private lab checks and the public fixture passed. Compared both root views in every lab with the previous pin. All content following each introduction was byte-identical. The readiness report changed only in the ten input hashes. Formatting and scoped whitespace checks passed. The existing backlog/TODO.md edit is unrelated and has trailing whitespace. No relevant checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Labs 01–10 now derive IDs and headings from lab-NN and share a student-facing introduction across both views. Updated the authoring guides, fixture, schedule validation, release tests and generated reviews. The staged course pin points to local labs commit c45d434. It has not been pushed. All 469 tests and all generated-page checks passed.
<!-- SECTION:FINAL_SUMMARY:END -->
