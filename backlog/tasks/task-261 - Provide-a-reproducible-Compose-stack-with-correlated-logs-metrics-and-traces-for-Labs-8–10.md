---
id: TASK-261
title: >-
  Provide a reproducible Compose stack with correlated logs, metrics and traces
  for Labs 8–10
status: To Do
assignee: []
created_date: '2026-12-27T21:31:55Z'
labels:
  - curriculum
  - labs
dependencies: []
references:
  - labs/lab-10/compose.yaml
documentation:
  - doc-16
ordinal: 156000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The final investigation needs working telemetry on the teaching VM without requiring students to configure collection during assessment.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each snapshot starts and resets independently with frontend, proxy, API, persistent PostgreSQL and telemetry services. Document the tested collection route and VM resource use.
- [ ] #2 A smoke request links a browser-visible ID to structured logs and a trace with related spans across two services. Known traffic changes the expected metrics.
- [ ] #3 Checks detect missing propagation and duplicate events, exclude credentials and avoid per-request metric labels.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
