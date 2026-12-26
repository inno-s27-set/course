<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-08/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-08 · CI passes while a changed vote counts for the wrong choice

[Week 8](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-02](../PLAN-02/README.md), [PLAN-07](../PLAN-07/README.md)

Quiz — QUIZ-08

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-08//EX-01 · 1.
  Run the baseline tests](brief.md#exlab-08ex-01), [EX@LAB-08//EX-02 · 2.
  Read the passing workflow](brief.md#exlab-08ex-02), [EX@LAB-08//EX-03 · 3.
  Test each choice](brief.md#exlab-08ex-03), [EX@LAB-08//EX-04 · 4.
  Compare the candidate repairs](brief.md#exlab-08ex-04)
- [Topic notes](../../../plans/testing.md) · Release acceptance

## Lecture · 90 min

> **Problem.**
> Poll 17 ends with Ana switched from A to B and Ben on A, so the expected result is one vote each.
> CI is green while a changed vote counts for the wrong choice, because the check compares only the total.
> A check that separates A and B fails on the faulty tally and passes on a correct one, including a zero count.
> A passing pipeline is evidence only for the journeys it ran.
> The class result needs a check that can see a wrong split.

Replay the poll-17 switch in both directions, Ana A to B and back, with the total fixed at two.
A unit check gives quick feedback on the rule.
A slower browser check also exercises integration and rendering.
Compare which failures each could reveal.
Use CI to name the strongest claim a green run supports and one concrete case it leaves untested, such as a single A vote counted as 1/1.

## Lab · 180 min

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

- 10 min — 1.
  Run the baseline tests
- 20 min — 2.
  Read the passing workflow
- 35 min — 3.
  Test each choice
- 35 min — 4.
  Compare the candidate repairs

## Check · Evaluate

For a passing CI run, select the strongest claim supported by the executed checks and name a concrete untested case.

## Depth limit

Run and critique supplied tests.
Defer building a test suite and designing CI from scratch.

## Exercise checkpoints

### 1. Run the baseline tests

Incomplete checkpoint.
This draft has no questions yet.

### 2. Read the passing workflow

Incomplete checkpoint.
This draft has no questions yet.

### 3. Test each choice

Incomplete checkpoint.
This draft has no questions yet.

### 4. Compare the candidate repairs

Incomplete checkpoint.
This draft has no questions yet.
