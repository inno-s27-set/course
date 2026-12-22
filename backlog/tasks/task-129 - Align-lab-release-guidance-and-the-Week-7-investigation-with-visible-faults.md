---
id: TASK-129
title: Align lab release guidance and the Week 7 investigation with visible faults
status: To Do
assignee: []
created_date: '2026-12-22T14:46:24Z'
labels:
  - curriculum
dependencies: []
references:
  - design/delivery/lab-lifecycle.md
  - design/software-variants/README.md
  - design/plans/plan/PLAN-007/plan.toml
documentation:
  - doc-4
ordinal: 90000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The working build, fault changes and repair candidates can all be inspected. Students need comparable starting states and exercises that still require evidence after reading the diffs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Release and variant guidance distinguishes student-visible source and patches from private staff judgments and history, with reproducible reset that preserves student edits.
- [ ] #2 Week 7 prompts and checks cover the working switch, both faults, intermediate and final counts, and the unchanged control without requiring a hidden diff or a fictional discovery sequence.
- [ ] #3 The plan identifies where students compare repairs from equivalent states, justify a distinguishing case and verify the result within the time budget, flagging untested assumptions for TASK-116.
- [ ] #4 Audit remaining weekly sources for secrecy-dependent claims, reconcile with TASK-124 and TASK-125, regenerate affected views and run design checks.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
