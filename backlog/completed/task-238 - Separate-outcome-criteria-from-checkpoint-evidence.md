---
id: TASK-238
title: Separate outcome criteria from checkpoint evidence
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T21:44:30Z'
updated_date: '2026-12-26T21:49:36Z'
labels: []
dependencies: []
ordinal: 161000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Week 7 repeats the same observations in the outcome and check, obscuring how authors judge success.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Nickel contracts and author guidance explain the fields and enforce supported guidance values
- [x] #2 Week 7 distinguishes the standard from observations and regenerated reviews pass checks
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
Document outcome and check contracts, align guidance validation with coverage, refine the Week 7 example and regenerate and test reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Documented fields in design/contracts.ncl and shared guidance validation with coverage. Preserved explicit check evidence because different questions can sample the same criterion. The pinned Lab 07 already specifies concrete observations. Updated the outcome and report headings. All 11 plans and generated views validated.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Separated Week 7 success criteria from checkpoint observations, documented the Nickel schema and aligned guidance validation. All 243 tests and 266 subtests passed, along with plan validation, generated reviews, wiki and lab README checks. No lab pin change required.
<!-- SECTION:FINAL_SUMMARY:END -->
