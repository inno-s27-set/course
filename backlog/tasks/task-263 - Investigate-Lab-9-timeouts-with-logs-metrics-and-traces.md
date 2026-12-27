---
id: TASK-263
title: Investigate Lab 9 timeouts with logs, metrics and traces
status: To Do
assignee: []
created_date: '2026-12-27T21:32:06Z'
updated_date: '2026-12-27T21:36:46Z'
labels:
  - curriculum
  - labs
dependencies:
  - TASK-115
  - TASK-261
references:
  - labs/lab-09/lab/lab.ncl
  - design/plans/plan/PLAN-09/plan.ncl
documentation:
  - doc-16
  - doc-3
  - doc-4
ordinal: 158000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students need practice choosing evidence when dashboard latency omits client failures. Give questions and a workload while leaving queries and experiments to students.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A repeatable workload records dispatches, completions and timeouts for baseline, supplied fault and two candidates under two load conditions.
- [ ] #2 Students adjust a span, relate a slow trace to logs and reconcile dashboard metrics with the client denominator.
- [ ] #3 Instructor replay distinguishes the repairs using latency and correctness and records timing within the session budget.
- [ ] #4 Define the workload, timing boundary and expected service behavior.
- [ ] #5 Correlate a fresh request and distinguish repeated events from distinct failed attempts.
- [ ] #6 Include failures in the verdict and retain the raw observations.
- [ ] #7 The Week 9 plan, scheduled exercises, instructor brief and generated reviews reconcile time, decisions, tools, support, evidence and software needs with explicit unresolved gaps.
- [ ] #8 Guiding questions leave queries, filters and experiment design to students. A slow trace crosses a service boundary and links to the corresponding logs.
- [ ] #9 The lab runs and resets from its own snapshot. Provide a baseline and change for regressions and all candidate patches up front for repair comparisons.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Incorporates the teaching brief and validation criteria from TASK-123.
<!-- SECTION:NOTES:END -->
