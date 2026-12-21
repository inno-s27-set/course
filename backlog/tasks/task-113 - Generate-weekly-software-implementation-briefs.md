---
id: TASK-113
title: Generate weekly software implementation briefs
status: To Do
assignee: []
created_date: '2026-12-21T15:36:18Z'
labels:
  - curriculum
dependencies:
  - TASK-112
references:
  - design/software-variants/README.md
documentation:
  - doc-3
ordinal: 74000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Product authors need a reproducible handoff that explains what each version must enable and which teaching requirement justifies it. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A deterministic generator produces an instructor brief per week with source links, explicit gaps and a drift check.
- [ ] #2 Only scheduled lab exercises contribute exercise capabilities. Demonstrations, standalone tasks and checks contribute their own explicit needs.
- [ ] #3 Week 7 covers every state and acceptance scenario. Tests reject orphan references and prevent feature inheritance or unsupported readiness claims.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
