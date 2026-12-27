---
id: TASK-118
title: Trace the Lab 2 merge through CI to the serving revision
status: To Do
assignee: []
created_date: '2026-12-21T15:36:51Z'
updated_date: '2026-12-27T21:36:42Z'
labels:
  - curriculum
dependencies:
  - TASK-115
references:
  - design/plans/plan/PLAN-02/plan.ncl
  - labs/lab-02/lab/lab.ncl
documentation:
  - doc-3
  - doc-16
ordinal: 79000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A merged correction may leave the old code running. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Trace two poll links through the merge, deployment and external response.
- [ ] #2 Contrast a stale deployment with the corrected revision using both links.
- [ ] #3 Separate repository evidence from running build identity.
- [ ] #4 The Week 2 plan, scheduled exercises, instructor brief and generated reviews reconcile time, decisions, tools, support, evidence and software needs with explicit unresolved gaps.
- [ ] #5 Worked commands compare the supplied change with CI logs and the live revision without assuming deployment succeeded.
- [ ] #6 The lab runs and resets from its own snapshot. Provide a baseline and change for regressions and all candidate patches up front for repair comparisons.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
