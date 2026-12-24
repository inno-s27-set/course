---
id: TASK-164
title: Synchronize full wiki snapshots across private labs
status: To Do
assignee: []
created_date: '2026-12-24T11:51:47Z'
updated_date: '2026-12-24T12:44:45Z'
labels:
  - wiki
dependencies: []
documentation:
  - doc-2
ordinal: 92000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Every private lab needs a complete local reference. Manual copying risks divergent fixes. Use wiki/ from a reviewed course commit so a refresh can be reproduced after later edits.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 One documented command refreshes all private lab wiki directories from the pinned student content and records the source revision. A mismatched checkout cannot silently supply content.
- [ ] #2 A read-only check identifies missing, stale and locally modified copies by lab. Refresh protects unexpected edits and leaves unrelated lab files untouched.
- [ ] #3 Tests cover additions, corrections, removals and a second run with no diff across multiple labs.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
