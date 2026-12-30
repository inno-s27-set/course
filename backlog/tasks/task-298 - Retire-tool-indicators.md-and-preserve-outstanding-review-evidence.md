---
id: TASK-298
title: Retire tool-indicators.md and preserve outstanding review evidence
status: To Do
assignee: []
created_date: '2026-12-29T22:28:48Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-297
references:
  - design/curriculum/tool-indicators.md
  - design/curriculum/tools.md
  - design/README.md
  - TASK-192
  - TASK-221
  - TASK-291
  - TASK-292
documentation:
  - doc-23
  - doc-22
ordinal: 175000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The catalogue and derived reports should be the maintained sources for tool use. The migration review still holds decisions, untested practice ideas and historical evidence used by TASK-192 and TASK-221. Removing it prematurely would lose the reasons for several gaps.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Account for all 60 historical pairs from d131741, including the 15 without justified levels. Preserve the comparison at an accessible pinned revision or in Backlog, clearly distinguished from live coverage.
- [ ] #2 The four deferred procedures, seven pending indicator judgments and proposed practice variants each have a current disposition, rationale and retrievable evidence. Preserve unresolved items and untested timing assumptions without implying adoption or changing grading.
- [ ] #3 TASK-192 and TASK-221 point to the surviving preparation and individual evidence sources. Update active guidance and indexes, then remove design/curriculum/tool-indicators.md. The retired tool-procedures.md pilot stays retired.
- [ ] #4 Verify current links and anchors, generated reports and tests. No live guidance, renderer or test depends on the retired files. Historical references remain intelligible.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
