---
id: TASK-168
title: Expose wiki articles as topics with shared membership
status: To Do
assignee: []
created_date: '2026-12-24T16:33:24Z'
labels:
  - wiki
dependencies: []
references:
  - wiki/catalog.ncl
documentation:
  - doc-7
ordinal: 96000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Existing articles already organize knowledge. Authors need stable topic references without maintaining a second catalogue.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The topic index and Nickel registry resolve TOPIC/devshell and TOPIC/containers/storage directly from article paths. Parent and child paths can coexist.
- [ ] #2 Article and section terms plus explicit shared members resolve once per topic. Tests reject unknown members and exclude incidental links.
- [ ] #3 Author guidance and build tests cover stable term IDs, published anchors and independent export.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
