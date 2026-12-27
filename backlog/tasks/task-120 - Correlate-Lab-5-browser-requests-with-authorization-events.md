---
id: TASK-120
title: Correlate Lab 5 browser requests with authorization events
status: To Do
assignee: []
created_date: '2026-12-21T15:36:53Z'
updated_date: '2026-12-27T21:36:43Z'
labels:
  - curriculum
dependencies:
  - TASK-115
references:
  - design/plans/plan/PLAN-05/plan.ncl
  - labs/lab-05/lab/lab.ncl
documentation:
  - doc-3
  - doc-16
ordinal: 81000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A rejected close request can have different causes. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Prepare owner, non-owner and missing-session cases against the same poll.
- [ ] #2 Compare the contract, response and resulting poll state after each request.
- [ ] #3 Change the request and ask students to justify the distinction without supplying the diagnosis.
- [ ] #4 The Week 5 plan, scheduled exercises, instructor brief and generated reviews reconcile time, decisions, tools, support, evidence and software needs with explicit unresolved gaps.
- [ ] #5 Given competing causes, students choose evidence and match browser requests to sanitized server events by request ID.
- [ ] #6 The lab runs and resets from its own snapshot. Provide a baseline and change for regressions and all candidate patches up front for repair comparisons.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
