<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-08/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-08 · Week 8

[Week 8](../../README.md) · [Overview](README.md) · [Activities](activities.md) · [Evidence](evidence.md) · [Instructor brief](brief.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-02](../PLAN-02/README.md), [PLAN-07](../PLAN-07/README.md)

Earlier workflow inspection expected.
Independent interpretation of a job report remains unverified.

Prior tally comparison includes a distinguishing example.
It cannot establish unaided case selection.

[Entry assumptions](evidence.md#assumed-on-entry) · [Preparation before use](evidence.md#preparation-before-use)

### Intended outcomes

Show which incorrect tally passes and bound the claim supported by the CI run.
Run and critique supplied tests.
Defer building a test suite and designing CI from scratch.

### Key checks

Quiz — QUIZ-08

No lab checks mapped yet.

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- [Lecture session](../../../../lectures/lecture-08/session.ncl)
- Lab exercises — [EX@LAB-08//EX-01 · 1.
  Run the baseline tests](brief.md#exlab-08ex-01), [EX@LAB-08//EX-02 · 2.
  Read the passing workflow](brief.md#exlab-08ex-02), [EX@LAB-08//EX-03 · 3.
  Test each choice](brief.md#exlab-08ex-03), [EX@LAB-08//EX-04 · 4.
  Compare the candidate repairs](brief.md#exlab-08ex-04)
- [Private TA guide](../../../../labs/lab-08/TA.md)

## Lecture · 90 min

[Run the lecture](activities.md#lecture-activities--90-minutes)

> **Problem.**
> Poll 17 ends with Ana switched from A to B and Ben on A, so the expected result is one vote each.
> CI is green while a changed vote counts for the wrong choice, because the check compares only the total.
> A check that separates A and B fails on the faulty tally and passes on a correct one, including a zero count.
> A passing pipeline is evidence only for the journeys it ran.
> The class result needs a check that can see a wrong split.

## Lab · 180 min

[Run the lab](activities.md#lab-activities--180-minutes)

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

## Section links

- <a id="activity-schedule"></a>[Activity schedule](activities.md#activity-schedule)
- <a id="exercise-checkpoints"></a>[Exercise checkpoints](activities.md#exercise-checkpoints)
- <a id="weekly-intent-and-evidence"></a>[Weekly intent and evidence](evidence.md#weekly-intent-and-evidence)
- <a id="teaching-links"></a>[Teaching links](evidence.md#teaching-links)
