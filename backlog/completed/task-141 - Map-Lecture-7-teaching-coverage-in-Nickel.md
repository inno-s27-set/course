---
id: TASK-141
title: Map Lecture 7 teaching coverage in Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T21:07:55Z'
updated_date: '2026-12-22T21:13:22Z'
labels: []
dependencies: []
ordinal: 98000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Make the reasoning, tool demonstrations and tradeoffs in the lecture visible to instructors and course reviewers.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The deck follows the six teaching steps and includes a concrete tradeoff.
- [x] #2 Nickel records coverage per activity and the generated outputs agree.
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
Use existing teaching roles for reusable concepts and principles. Link lecture stages, connections and tradeoffs to slides in Nickel, then rebuild and check the deck and course reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Slide coverage is authoritative. Nickel merges repeated roles within each activity, retains each slide level and derives demonstrated tools. The existing model permits one role per item per activity. The additional 40 mapped minutes were already scheduled.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Reordered Lecture 7 around prediction before SQL and added a storage tradeoff. Built and checked 18 slides and six instructor pages. All six drift checks and 77 tests passed, including the new aggregation regression. Live database rehearsal was outside this metadata change.
<!-- SECTION:FINAL_SUMMARY:END -->
