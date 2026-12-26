---
id: TASK-215
title: Make course pain points self-contained
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T08:58:03Z'
updated_date: '2026-12-26T08:58:24Z'
labels: []
dependencies: []
type: docs
ordinal: 164000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The course catalogue is the maintained account of earlier difficulties. Readers should be able to assess the evidence without locating a separate snapshot of planning notes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All 16 records and the index stand alone without external entry numbers or planning-note citations.
- [x] #2 The catalogue preserves evidence limits, reported status and stable PP links.
- [x] #3 The design model, Nickel contract and renderer agree, and the generated pages pass regeneration and link checks.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Removed snapshot locations from the contract and renderer so regeneration keeps the catalogue independent. Shared limits appear in the index and specific uncertainties stay with each impact. All 16 pages still have reported status. The renderer check and all five pain point tests passed, including incoming links. The full repository suite was outside this focused check.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Updated the course model, catalogue and all 16 generated records to stand alone. The records preserve uncertainties about timing, prevalence and effects. Regeneration and link tests passed. No follow-up is required.
<!-- SECTION:FINAL_SUMMARY:END -->
