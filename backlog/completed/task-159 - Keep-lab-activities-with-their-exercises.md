---
id: TASK-159
title: Keep lab activities with their exercises
status: Done
assignee:
  - '@codex'
created_date: '2026-12-23T08:46:56Z'
updated_date: '2026-12-23T08:56:22Z'
labels: []
dependencies: []
ordinal: 116000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Authors currently maintain activity metadata separately from the exercises it describes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lab plans derive activities from exercise sources
- [x] #2 Existing schedules, reports and student instructions are preserved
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
Move detailed activities into the matching draft exercise specs, compose the existing report records from them, and check exports and generated pages. Keep scheduling references in the plans.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved six draft activities into exercise specs. The existing plan and investigation exports remain byte-identical, preserving prerequisites, timing and reporting IDs. The public fixture now schedules orientation within EX-01. Updated author guidance and generated briefs and review hashes. Validated all 11 plans and six report checks in an isolated copy because production checks reject uncommitted lab sources. Of 110 tests, one skipped for missing Git metadata and one wording assertion failed. Updated that assertion and reran all five brief tests successfully. All nine lab tests passed separately in the real checkout including private README checks.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Labs 03 and 04 now import activities from exercise specs at labs commit 0694756. Schedules accept exercise allocations and draft groups. Student pages and teaching data are unchanged. All 110 tests and six weekly report checks passed against the staged pin.
<!-- SECTION:FINAL_SUMMARY:END -->
