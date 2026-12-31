---
id: TASK-332
title: Retire Lab 0 and make preparation optional in Lab 1
status: Done
assignee:
  - '@codex'
created_date: '2026-12-31T15:34:34Z'
updated_date: '2026-12-31T15:44:35Z'
labels: []
dependencies: []
ordinal: 167000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students can start setup during Lab 1. A separate lab label suggests an extra assignment.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lab 1 gives optional setup advice and a recovery path.
- [x] #2 Course guidance and generated views use the existing Week 1 budget without a separate lab.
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
Add optional preparation to Lab 1, align the handbook and staff guidance, then regenerate pages and test.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept the public checklist available before release and included a short self-contained version in Lab 1. Regenerated course views using a temporary checkout at the existing labs pin because the course rejects modified lab sources. Checked the edited lab separately.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Retired the separate setup label and made early checks optional within the existing Week 1 allowance. All 21 focused tests passed, as did Lab 1, constraint and decision drift checks and git diff --check. Full suite not run. Publish the pinned labs commit f064a10 before publishing the course commit.
<!-- SECTION:FINAL_SUMMARY:END -->
