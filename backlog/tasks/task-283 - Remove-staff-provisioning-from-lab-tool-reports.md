---
id: TASK-283
title: Remove staff provisioning from lab tool reports
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T11:28:01Z'
updated_date: '2026-12-29T11:45:09Z'
labels:
  - labs
  - nickel
dependencies: []
references:
  - design/helpers/render/render_tools.py
documentation:
  - doc-21
modified_files:
  - labs
  - labs/lab-01/lab/lab.ncl
  - labs/lab-02/lab/lab.ncl
  - labs/lab-03/lab/lab.ncl
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/render/render_readiness.py
  - design/helpers/render/render_tools.py
  - design/helpers/tests/test_readiness.py
  - design/helpers/tests/test_tools.py
  - design/labs/README.md
  - design/labs/lab.ncl
  - design/plans/review.md
ordinal: 160000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Staff provisioning duplicates operation inventories and is no longer a curriculum metric. Missing supply entries currently create readiness gaps even when student work is fully specified.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Labs 01–10, fixtures and shared contracts contain no staff-tools mapping or replacement provisioning inventory.
- [x] #2 Tool reports, readiness checks and evidence fingerprints no longer depend on staff supply or flag its absence.
- [x] #3 Tests and regenerated reports preserve operation-based tool roles, practice and assessment coverage, including incomplete drafts.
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
1. Remove the lab mapping, validation and supply iterator.
2. Derive tool coverage and readiness from teaching and assessment records, keeping incomplete drafts visible. Update tests and guidance.
3. Regenerate reports and verify coverage, drift and the full suite.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Removed the three activity inventories in labs commit 3baac22 and staged the required course pin. The tool report keeps positive operation and assessment evidence while marking practice and assumptions unknown for exercises without activities. Readiness still reports missing activities. Kept the weekly plan guard against retired fields and the fingerprint of authored lab sources.

Verified all 11 weekly rows against the previous report after excluding the retired column. Warnings, matrix and remaining evidence match exactly. Week 7 activity design is now complete. All 11 plans, wiki, design drift checks and lab pages for Labs 01–10 and the fixture passed. Full suite passed with 466 tests and 558 subtests. No relevant checks skipped. Unrelated pre-existing whitespace in backlog/TODO.md was left untouched.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Removed staff inventories, validation, report entries, readiness gaps and fingerprint input. Updated author guidance, tests and both generated reports. Preserved operation roles and assessment evidence, including partial draft coverage. All checks for the changed files passed. The labs commit 3baac22 is local and must be published before sharing the course pin.
<!-- SECTION:FINAL_SUMMARY:END -->
