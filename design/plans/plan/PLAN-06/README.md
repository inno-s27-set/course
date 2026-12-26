<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-06/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-06 · A valid vote change gets the wrong status

[Week 6](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-05](../PLAN-05/README.md)

Quiz — QUIZ-06

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-06//EX-01 · 1.
  Prepare the vote change](brief.md#exlab-06ex-01), [EX@LAB-06//EX-02 · 2.
  Trace a vote change](brief.md#exlab-06ex-02), [EX@LAB-06//EX-03 · 3.
  Check the status repair](brief.md#exlab-06ex-03), [EX@LAB-06//EX-04 · 4.
  Test a switch after closure](brief.md#exlab-06ex-04)
- [Topic notes](../../../plans/backend.md) · Maintenance and architecture

## Lecture · 90 min

> **Problem.**
> Poll 17 is open and the switch of Ana from A to B is a valid vote change.
> The API returns the wrong HTTP status for the valid switch, although the stored choice changes.
> A valid switch returns success, and a switch after closure is rejected, with the branch value visible at the decision point.
> A wrong status makes clients and logs disagree about an accepted vote, which later investigations must disentangle.

Pause a second request for the switch of Ana in poll 17 and show its input and caller, keeping the unchanged vote of Ben as the control.
Separating the FastAPI handler and service makes a rule easier to test in isolation but adds a call to trace.
Compare an inline rule.
Finish by naming the value that selected the branch and predicting the status for a switch after Mira closes the poll.

## Lab · 180 min

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

- 10 min — 1.
  Prepare the vote change
- 25 min — 2.
  Trace a vote change
- 30 min — 3.
  Check the status repair
- 35 min — 4.
  Test a switch after closure

## Check · Apply

Pause a second request, show its input and caller and identify the value that selected the branch.
A passing test leaves debugger use unobserved.

## Depth limit

Navigate supplied code and make a small change.
Defer designing a new architecture and writing ADRs.

## Exercise checkpoints

### 1. Prepare the vote change

Incomplete checkpoint.
This draft has no questions yet.

### 2. Trace a vote change

Incomplete checkpoint.
This draft has no questions yet.

### 3. Check the status repair

Incomplete checkpoint.
This draft has no questions yet.

### 4. Test a switch after closure

Incomplete checkpoint.
This draft has no questions yet.
