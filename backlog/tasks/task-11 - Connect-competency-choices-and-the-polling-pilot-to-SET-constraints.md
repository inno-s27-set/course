---
id: TASK-11
title: Connect competency choices and the polling pilot to SET constraints
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T07:20:40Z'
updated_date: '2026-12-20T07:25:07Z'
labels: []
dependencies: []
ordinal: 11000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Give staff one place to review target skills and a separate project home for the polling pilot.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Course decisions explain competency targets using stable constraint links.
- [x] #2 The polling repository documents the pilot and a testable student analyzability proposal linked to SET.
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
Consolidate existing independent targets in a course decision, connect C002 to them, adapt Gym QR-005 to a changed vote and verify links and checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
C003 captures shared targets while leaving independent lab coding open. Local lecture-polls commit f00d61f adapts Gym QR-005 to a normal vote change so pilot participants need no seeded defect. Both renderer checks, six tests, Markdown lint, 102 local links and whitespace passed. No runnable app or student trial yet.

Published f00d61f to https://github.com/inno-s27-set/lecture-polls with user approval. Verified PUBLIC visibility, main and both files through GitHub. Added links in C002 and checked lint and whitespace.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Connected competency decisions to SET constraints and published the Lecture Polls specification and proposed QR-001. The course constraint anchors await publication in the course repository.
<!-- SECTION:FINAL_SUMMARY:END -->
