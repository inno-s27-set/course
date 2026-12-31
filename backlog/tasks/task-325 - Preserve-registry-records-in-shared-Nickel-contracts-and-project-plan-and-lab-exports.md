---
id: TASK-325
title: >-
  Preserve registry records in shared Nickel contracts and project plan and lab
  exports
status: Done
assignee:
  - '@codex'
created_date: '2026-12-31T14:17:15Z'
updated_date: '2026-12-31T14:40:43Z'
labels:
  - nickel
dependencies: []
references:
  - design/catalog-contracts.ncl
documentation:
  - doc-30
modified_files:
  - design/catalog-contracts.ncl
  - design/competencies/competency.ncl
  - design/contracts.ncl
  - design/helpers/README.md
  - design/helpers/export.ncl
  - design/helpers/plans.py
  - design/helpers/tests/test_assumption_records.py
  - design/helpers/tests/test_constraint_records.py
  - design/helpers/tests/test_decision_records.py
  - design/helpers/tests/test_pain_point_records.py
  - design/helpers/tests/test_reference_exports.py
  - design/helpers/tests/test_registry.py
  - design/helpers/tests/test_risk_records.py
  - design/helpers/tests/test_tos_records.py
ordinal: 160000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Reference currently strips metadata during validation. CourseTool then searches for the same tool again. Plans and labs already author records and their consumers expect compact exports.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Shared item, tool and level relationships retain canonical records through validation and reject invalid kinds, unknown IDs and duplicates by identity where uniqueness is required.
- [x] #2 Competency tools retain metadata and enforce canonical course membership even with a forged flag. Registry regeneration works with a stale ID index.
- [x] #3 Tests compare plan and lab exports and coverage against existing results. The helpers guide documents the working contract and export boundary.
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
1. Retain validated records, check relationship kinds and IDs, and enforce uniqueness by ID. Verify competency tool membership against wiki definitions independently of the generated index.
2. Project only validated relationships before JSON export and keep authored definitions intact.
3. Compare plan, lab and coverage results with the baseline, extend regression tests and update the helpers guide.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Resolve course references by key and full ID, and compare duplicates by identity. Competency tools resolve against the wiki directly so stale generated indexes cannot grant membership or prevent regeneration. The Nickel export helper recognizes a reserved enum on explicitly marked relationships and stops before expanding the target. This retains definitions and metadata for validation. Isolated catalogue fixtures import the shared contract with its registry dependencies.

Compared all loaded plans, lab schedules and scheduled coverage events byte for byte with the pre-change baseline. Registry and scope drift checks, project ESLint and Prettier, Nickel formatting and git diff --check passed. Targeted pytest covered 251 tests and 173 subtests. The initial 250 passing tests were followed by a successful rerun of all eight reference export tests after correcting a recursive test binding. The standalone markdownlint defaults do not match the project rules. Full browser and unrelated renderer suites were not run.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Validated references retain canonical metadata through Nickel evaluation. Plan, lab, coverage and competency consumers still receive compact IDs. Added regression tests for spoofed metadata and membership, invalid identities, duplicate aliases and unchanged export boundaries. No generated output changed. Other relationship families remain with their individual migration tasks.
<!-- SECTION:FINAL_SUMMARY:END -->
