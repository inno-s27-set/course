---
id: TASK-333
title: Expose entity-type on teaching and assessment definitions
status: To Do
assignee: []
created_date: '2026-12-31T15:54:21Z'
labels:
  - nickel
dependencies: []
references:
  - design/contracts.ncl
documentation:
  - doc-31
  - doc-30
ordinal: 168000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lab schedules assign identities after authoring, and local lecture IDs give little indication of the record type. Consumers need a consistent discriminator across both stages and across the two kinds of assessment.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Lab, exercise (including draft), lecture, slide, lab and lecture activity, operation, quiz and check contracts supply the doc-31 types wherever these definitions are independently identified.
- [ ] #2 Tests cover omitted and conflicting tags, local and scheduled IDs, and quiz and checkpoint checks retaining their existing kind.
- [ ] #3 Representative full exports differ only by entity-type. Property groups and embedded problems remain untagged, and student and instructor views retain their existing content.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
