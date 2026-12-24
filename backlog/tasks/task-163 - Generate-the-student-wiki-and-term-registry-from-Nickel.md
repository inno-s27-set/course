---
id: TASK-163
title: Generate the student wiki and term registry from Nickel
status: To Do
assignee: []
created_date: '2026-12-24T11:51:46Z'
labels:
  - wiki
dependencies: []
documentation:
  - doc-2
ordinal: 91000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students search by name or symptom while authors need stable references. Establish a public wiki build that supports both without a course checkout.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each existing wiki term has a unique stable ID, key, kind, title and definition. Duplicate identities and unknown term references fail validation.
- [ ] #2 A repeatable build produces Markdown and a Nickel registry. Tests cover a title change, aliases and examples of concepts, principles and tools.
- [ ] #3 Existing public paths and headings, symptom lookup and relative links still work. The complete student distribution includes guides and assets and excludes private material.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
