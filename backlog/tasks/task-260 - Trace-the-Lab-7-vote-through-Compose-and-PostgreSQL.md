---
id: TASK-260
title: Trace the Lab 7 vote through Compose and PostgreSQL
status: To Do
assignee: []
created_date: '2026-12-27T21:31:54Z'
updated_date: '2026-12-27T21:36:44Z'
labels:
  - curriculum
  - labs
dependencies: []
references:
  - labs/lab-06/lab/lab.ncl
  - design/plans/plan/PLAN-07/plan.ncl
documentation:
  - doc-16
  - doc-3
ordinal: 155000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A correct total can hide a wrong choice. Students need to connect the running backend to its database and check what actually persisted.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Trace Compose service discovery from the backend to PostgreSQL and compare the stored choice, aggregation and response for the same poll.
- [ ] #2 Preserve the Week 7 replay cases and independent candidate inputs from TASK-116. Reconcile the plan, exercises, brief and reviews within the existing budget.
- [ ] #3 Students design a comparison that distinguishes wrong storage from wrong aggregation and explain what query timing measures.
- [ ] #4 The lab runs and resets from its own snapshot. Provide a baseline and change for regressions and all candidate patches up front for repair comparisons.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
