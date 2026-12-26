---
id: TASK-208
title: Use Nickel for remaining course data inputs
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T06:50:47Z'
updated_date: '2026-12-26T06:53:58Z'
labels: []
dependencies: []
ordinal: 157000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Readiness and workload still read TOML and quiz rendering points at a removed file.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Course data readers and instructions use Nickel
- [x] #2 Verify workload results and generated reports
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
1. Convert workload and readiness inputs and use the shared competency loader for quizzes. 2. Update guides and regenerate readiness. 3. Compare simulator output and run tests and drift checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused the existing Nickel export and competency loaders. No tracked weekly evidence files needed conversion. Preserved the unrelated student runner example and historical records. A temporary review.ncl produced the expected evidence link and stale verdict.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated workload scenarios and optional readiness evidence to Nickel, corrected quiz competency loading, updated author guidance and regenerated the review. All-plan simulation output was byte-identical. Readiness and quiz drift checks passed, as did 162 tests and 137 subtests. Quiz changes are local to the assessment submodule.
<!-- SECTION:FINAL_SUMMARY:END -->
