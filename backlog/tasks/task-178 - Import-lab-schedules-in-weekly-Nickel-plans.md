---
id: TASK-178
title: Import lab schedules in weekly Nickel plans
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T20:07:19Z'
updated_date: '2026-12-24T20:16:10Z'
labels: []
dependencies: []
ordinal: 106000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Weekly plans need direct access to lab data alongside lecture sessions.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Weeks 1–10 export the matching lab and use it for exercise resolution.
- [x] #2 Public checks and the week 11 defense still work.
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
Import the schedules, reuse the exported records in Python and lecture 7, and verify public checks and generated reviews against the pinned labs.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Nickel resolves imports eagerly. Public checks use an empty fallback schedule only when labs are absent. Full validation still checks the pin and exercise budgets. Used a temporary checkout at 712b808 because the working labs checkout is ahead. All 125 discovered tests passed, plus the new public problem discovery case in a separate run. Wiki, lab README and all nine design drift checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Weeks 1–10 import lab records directly. Python and lecture 7 reuse those records. Week 11 retains its defense schedule. Refreshed the ten input revisions in the readiness review.
<!-- SECTION:FINAL_SUMMARY:END -->
