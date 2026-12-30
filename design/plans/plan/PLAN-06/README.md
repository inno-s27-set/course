<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-06/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-06 · Week 6

[Week 6](../../README.md) · [Overview](README.md) · [Activities](activities.md) · [Evidence](evidence.md) · [Instructor brief](brief.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-05](../PLAN-05/README.md)

Earlier caller inspection is requested.
No diagnostic establishes unaided debugger setup or breakpoint choice.

[Entry assumptions](evidence.md#assumed-on-entry) · [Preparation before use](evidence.md#preparation-before-use)

### Intended outcomes

Pause a second request and explain the result from the caller and the value at the decision.
Navigate supplied code and make a small change.
Defer designing a new architecture and writing ADRs.

### Key checks

Quiz — QUIZ-06

No lab checks mapped yet.

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- [Lecture session](../../../../lectures/lecture-06/session.ncl)
- Lab exercises — [EX@LAB-06//EX-01 · 1.
  Prepare the vote change](brief.md#exlab-06ex-01), [EX@LAB-06//EX-02 · 2.
  Trace a vote change](brief.md#exlab-06ex-02), [EX@LAB-06//EX-03 · 3.
  Check the status repair](brief.md#exlab-06ex-03), [EX@LAB-06//EX-04 · 4.
  Test a switch after closure](brief.md#exlab-06ex-04)
- [Private TA guide](../../../../labs/lab-06/TA.md)

## Lecture · 90 min

[Run the lecture](activities.md#lecture-activities--90-minutes)

> **Problem.**
> Poll 17 is open and the switch of Ana from A to B is a valid vote change.
> The API returns the wrong HTTP status for the valid switch, although the stored choice changes.
> A valid switch returns success, and a switch after closure is rejected, with the branch value visible at the decision point.
> A wrong status makes clients and logs disagree about an accepted vote, which later investigations must disentangle.

## Lab · 180 min

[Run the lab](activities.md#lab-activities--180-minutes)

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

## Section links

- <a id="activity-schedule"></a>[Activity schedule](activities.md#activity-schedule)
- <a id="exercise-checkpoints"></a>[Exercise checkpoints](activities.md#exercise-checkpoints)
- <a id="weekly-intent-and-evidence"></a>[Weekly intent and evidence](evidence.md#weekly-intent-and-evidence)
- <a id="teaching-links"></a>[Teaching links](evidence.md#teaching-links)
