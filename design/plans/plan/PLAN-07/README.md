<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-07/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-07 · Week 7

[Week 7](../../README.md) · [Overview](README.md) · [Activities](activities.md) · [Evidence](evidence.md) · [Instructor brief](brief.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-06](../PLAN-06/README.md), [PLAN-03](../PLAN-03/README.md)

Exercises 1 and 2 verify the app and trace a vote.
Exercise 3 models two faults without changing it.
Exercise 4 compares functions on independent inputs.
See the [pilot decisions and gaps](../../../curriculum/week-7.md).

Prior request correlation and persistence practice expected.

First attempt before hints.
Week 6 asks for handler location without verifying unaided route matching.

[Entry assumptions](evidence.md#assumed-on-entry) · [Preparation before use](evidence.md#preparation-before-use)

### Intended outcomes

Predict the tally for another poll, adapt the supplied filter and explain what the original check missed.
Adapt supplied filters and interpret a supplied join.
Keep the replay local.
No patch deployment, debugger inspection or schema design is scheduled.

### Key checks

Quiz — QUIZ-07

- [CHECK@LAB-07//EX-01//baseline-check](activities.md#checklab-07ex-01baseline-check) · Demonstration (guided)
- [CHECK@LAB-07//EX-02//filter-demo](activities.md#checklab-07ex-02filter-demo) · Demonstration (guided)
- [CHECK@LAB-07//EX-03//replay-demo](activities.md#checklab-07ex-03replay-demo) · Demonstration (guided)
- [CHECK@LAB-07//EX-04//repeat-demo](activities.md#checklab-07ex-04repeat-demo) · Demonstration (guided)
- [CHECK@LAB-07//EX-04//claim](activities.md#checklab-07ex-04claim) · Written response (unknown)

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- [Lecture session](../../../../lectures/lecture-07/session.ncl)
- Lab exercises — [EX@LAB-07//EX-01 · 1.
  Run and verify the application](brief.md#exlab-07ex-01), [EX@LAB-07//EX-02 · 2.
  Change a vote](brief.md#exlab-07ex-02), [EX@LAB-07//EX-03 · 3.
  Explain two wrong results](brief.md#exlab-07ex-03), [EX@LAB-07//EX-04 · 4.
  Compare two repairs](brief.md#exlab-07ex-04)
- [Private TA guide](../../../../labs/lab-07/TA.md)

## Lecture · 90 min

[Run the lecture](activities.md#lecture-activities--90-minutes)

Can the total be right when the choices are wrong?

> **Problem.**
> In poll 41, voter 8 chose A and voter 9 chose B.
> Voter 9 switches to A and receives confirmation.
> The results still show one vote for A and one for B.
> Only the latest choice counts, so A should have two votes and B none.
> The teacher sees a tie instead of a unanimous result.
> Checking the total alone would miss the error.

## Lab · 180 min

[Run the lab](activities.md#lab-activities--180-minutes)

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

## Section links

- <a id="activity-schedule"></a>[Activity schedule](activities.md#activity-schedule)
- <a id="weekly-intent-and-evidence"></a>[Weekly intent and evidence](evidence.md#weekly-intent-and-evidence)
- <a id="curriculum-inventory"></a>[Curriculum inventory](evidence.md#curriculum-inventory)
- <a id="weekly-learning-outcomes"></a>[Weekly learning outcomes](evidence.md#weekly-learning-outcomes)
- <a id="teaching-links"></a>[Teaching links](evidence.md#teaching-links)
- <a id="operations-and-tools"></a>[Operations and tools](evidence.md#operations-and-tools)
- <a id="assessment-coverage"></a>[Assessment coverage](evidence.md#assessment-coverage)
