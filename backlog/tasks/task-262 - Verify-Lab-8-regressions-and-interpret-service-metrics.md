---
id: TASK-262
title: Verify Lab 8 regressions and interpret service metrics
status: To Do
assignee: []
created_date: '2026-12-27T21:32:05Z'
updated_date: '2026-12-27T21:36:45Z'
labels:
  - curriculum
  - labs
dependencies:
  - TASK-115
  - TASK-261
references:
  - labs/lab-08/lab/lab.ncl
  - design/plans/plan/PLAN-08/plan.ncl
documentation:
  - doc-16
  - doc-3
  - doc-4
ordinal: 157000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A green workflow and healthy aggregate counts can both hide wrong per-choice results. Students need a known workload before interpreting staging telemetry.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Students verify the deployed revision and contrast total-only and per-choice checks on the supplied change and candidates.
- [ ] #2 A repeatable workload lets students interpret a counter, gauge and latency histogram and verify a small metric change.
- [ ] #3 The exercise fits the Lab 8 budget and records expected observations for instructor replay.
- [ ] #4 Pair a passing weak test with an input that exposes the untested behavior.
- [ ] #5 Record which checks ran and what evidence each layer contributes.
- [ ] #6 Use an unfamiliar run to elicit a bounded claim and counterexample.
- [ ] #7 The Week 8 plan, scheduled exercises, instructor brief and generated reviews reconcile time, decisions, tools, support, evidence and software needs with explicit unresolved gaps.
- [ ] #8 Students design a comparison against stated acceptance criteria before interpreting the dashboard.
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
Incorporates the teaching brief and validation criteria from TASK-122.
<!-- SECTION:NOTES:END -->
