---
id: TASK-249
title: Define shared operation and check contracts in Nickel
status: To Do
assignee: []
created_date: '2026-12-27T16:47:48Z'
updated_date: '2026-12-27T16:53:39Z'
labels:
  - design
  - assessment
dependencies: []
references:
  - design/contracts.ncl
documentation:
  - doc-14
ordinal: 159000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Checks currently mix free-text formats, ID maps and duplicate curriculum links. Give every owner a common way to express one valid solution and its acceptance criteria.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Contract fixtures validate the doc-14 formats, overall expected criteria, multiline prompts, private TA fields and stable ordered check and operation identities.
- [ ] #2 Activity and check operations accept registry-based knowledge records, competencies, requires and tools. Invalid references, duplicate resolved items, invalid or repeated actions and incomplete orders fail.
- [ ] #3 Fixtures cover standalone software requirements and exercise inheritance. Delete teaching-evidence across all course sources, contracts and fixtures without redistributing its contents. Course exports still evaluate.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
