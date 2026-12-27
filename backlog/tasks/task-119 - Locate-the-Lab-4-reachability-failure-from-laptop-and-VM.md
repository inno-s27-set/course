---
id: TASK-119
title: Locate the Lab 4 reachability failure from laptop and VM
status: To Do
assignee: []
created_date: '2026-12-21T15:36:52Z'
updated_date: '2026-12-27T21:36:43Z'
labels:
  - curriculum
dependencies:
  - TASK-115
references:
  - design/plans/plan/PLAN-04/plan.ncl
  - labs/lab-04/lab/lab.ncl
documentation:
  - doc-3
  - doc-16
ordinal: 80000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The existing EX-002 plan needs the same implementation detail as the pilots. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Preserve the on-VM success and laptop failure and isolate the failed hop.
- [ ] #2 Verify the declared route and a fresh external request with a matching event.
- [ ] #3 Keep running identity unknown when the identifier is absent.
- [ ] #4 The Week 4 plan, scheduled exercises, instructor brief and generated reviews reconcile time, decisions, tools, support, evidence and software needs with explicit unresolved gaps.
- [ ] #5 Students compare port publication, probes and access logs using a supplied procedure and explain the limits of missing events.
- [ ] #6 The lab runs and resets from its own snapshot. Provide a baseline and change for regressions and all candidate patches up front for repair comparisons.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
