---
id: TASK-74
title: Drive TA workload simulations from teaching plans
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T06:39:57Z'
updated_date: '2026-12-21T06:42:08Z'
labels: []
dependencies: []
ordinal: 35000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The Debugging Gym exercise mixes historical demand and weekly schedules. Organize by study for reuse.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Derive checkpoint times and explain missing detail.
- [x] #2 Separate study inputs and reproduce historical results.
- [x] #3 Update guides, links and regression tests.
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
Move the study and freeze historical inputs. Use the existing plan loader and checkpoint references for current runs. Compare original output, test timing changes and check documentation.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Use first and last eligible activity completion times with study-specific offsets. Freeze Debugging Gym inputs to avoid changing historical results as plans evolve. All 35 tests, three renderer checks, study links and design whitespace passed. Historical stdout matched byte for byte. Verified --all and individual supported and unsupported plans. Repository-wide whitespace check flags unrelated syllabus.md:209.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moved the workload study out of pilots and added a shared plan-driven simulator with tested historical replay. Weeks 3, 4 and 7 support the hypothetical comparison. Eight plans lack the shared routine or timed checkpoints.
<!-- SECTION:FINAL_SUMMARY:END -->
