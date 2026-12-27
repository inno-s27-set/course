---
id: TASK-231
title: Enable Nickel go-to-definition for activity references
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T17:18:00Z'
updated_date: '2026-12-26T17:24:12Z'
labels: []
dependencies: []
modified_files:
  - design/contracts.ncl
  - design/helpers/README.md
  - design/curriculum/tools.md
  - design/plans/review.md
  - labs
  - lectures
ordinal: 154000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Authors need Ctrl+click from weekly plans to the named source fields introduced in TASK-227.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 NLS resolves lab and lecture activity references to their definitions.
- [x] #2 Existing ordered exports and validation are preserved.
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
Probe NLS on weekly references, preserve literal fields through contracts, then verify source locations and exported values.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
NLS returned no definition through the original mapping calls. Applying activity-definitions as a contract keeps literal fields visible and reuses the existing identity mapping. Lecture 07 enriches prompts through a contract for the same reason. Verified all 13 activity references with textDocument/definition and two nested operation references. All 69 compared exports matched. Lab README checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Ctrl+click resolves all 13 weekly activity references and both sampled nested operations in NLS. Updated author guidance, lecture source links and review hashes. All 69 compared exports matched. All 11 plans, wiki, renderer drift and lab README checks passed, plus 225 tests and 211 subtests. Navigation was exercised through the language server directly.
<!-- SECTION:FINAL_SUMMARY:END -->
