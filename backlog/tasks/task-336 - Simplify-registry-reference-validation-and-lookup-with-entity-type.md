---
id: TASK-336
title: Simplify registry reference validation and lookup with entity-type
status: Done
assignee:
  - '@codex'
created_date: '2026-12-31T15:54:30Z'
updated_date: '2026-12-31T16:23:33Z'
labels:
  - nickel
dependencies:
  - TASK-334
references:
  - design/catalog-contracts.ncl
documentation:
  - doc-31
  - doc-30
modified_files:
  - design/catalog-contracts.ncl
  - design/contracts.ncl
  - design/helpers/README.md
  - design/helpers/tests/test_reference_exports.py
  - design/helpers/tests/test_registry.py
ordinal: 171000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Reference guesses competency and level from absent kind or present performance. Canonical defaults missing kind to competency. Explicit types allow both paths to classify records consistently while retaining independent identity checks.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Reference and Canonical use entity-type for dispatch on typed records. Missing kind, performance presence and ID prefixes no longer serve as substitutes for a type. ID parsing remains where needed for validation and lookup.
- [x] #2 Negative tests reject missing or incompatible types on references, mismatched domain kinds, forged keys, unknown IDs and duplicate aliases where uniqueness is required. Canonical membership checks remain effective.
- [x] #3 Reference export tests and registry checks pass. Plan and lab coverage, teaching maps and compact ID edges remain equivalent to the baseline.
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
1. Save evaluated plan, lab, lecture and registry exports for a baseline.
2. Dispatch Reference and Canonical on the explicit entity type and retain ID grammar, kind, key and registry membership checks.
3. Test missing and forged reference metadata, duplicates and canonical lookup. Compare compact exports and run focused coverage and registry checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Both contracts dispatch on the explicit entity type. The reference predicate checks the ID grammar, wiki term key and domain kind before lookup. Only levels need a nested lookup by competency, indicator and rank. Membership in the generated index and agreement with the canonical ID remain independent checks.

All 35 pre-task plan, lab, lecture, registry and curriculum exports matched byte for byte, including teaching maps and compact ID edges. The coordinator also verified all 21 plans and labs against the pre-series baseline after excluding the new tags. Reference and registry tests passed (42 tests, 17 subtests), including duplicate aliases, forged metadata and stale indexes. Coverage and lecture tests passed (31 tests, 48 subtests). No focused checks were skipped. The coordinator is running the full series checks.

The full run passed 679 tests and 764 subtests. The new reference and registry cases were also run separately after collection. Both explorer exports matched the pre-series baseline byte for byte. Browser, Svelte, explorer build, wiki, plan, lab and renderer checks passed except the pre-existing Week 1 input revision in design/views/readiness.md. All eleven computed revisions match those from 131184b.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Reference validation and canonical lookup now select records by entity-type. Added negative tests for missing or incompatible tags, forged keys, unexpected kinds and inconsistent registry membership. All focused tests passed and evaluated exports stayed unchanged.
<!-- SECTION:FINAL_SUMMARY:END -->
