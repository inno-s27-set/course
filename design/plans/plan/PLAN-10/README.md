<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-10/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-10 · Investigate a fault and justify a repair

[Week 10](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-06](../PLAN-06/README.md), [PLAN-07](../PLAN-07/README.md), [PLAN-08](../PLAN-08/README.md)

Quiz — QUIZ-10

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-10//EX-01 · 1.
  Complete the final quiz](brief.md#exlab-10ex-01), [EX@LAB-10//EX-02 · 2.
  Verify the exam workspace](brief.md#exlab-10ex-02), [EX@LAB-10//EX-03 · 3.
  Investigate the failure](brief.md#exlab-10ex-03), [EX@LAB-10//EX-04 · 4.
  Justify and submit a repair](brief.md#exlab-10ex-04)
- [Topic notes](../../../assessment/exam.md) · Reproducible bug reports

## Lecture · 90 min

> **Problem.**
> The familiar poll 17 case returns: Ana votes A, Ben votes A, Ana changes to B, Mira closes the poll, and poll 18 stays untouched.
> The result reports two A and zero B instead of one each, although the stored choices show the latest choice of Ana as B.
> Only the latest accepted choice per voter in poll 17 counts, so the result is one A and one B, zeros included.
> This is the Lab 10 investigation: separate a faulty tally from a lost switch, test both candidate repairs, and justify the choice.

Revisit one incident and compare two earlier choices under changed constraints.
Explain which benefit is lost and which cost remains.
Reproduce the failure and the single-A comparison case from the same faulty revision and seed, match the response to its log event by request ID, and predict what each candidate repair returns before running it.
Choose an input that distinguishes the candidates -- a lone A vote separates the correct tally from a repair that special-cases two votes -- then verify the chosen repair against FR-005 on both original cases and report predictions, observations and limits.

## Lab · 180 min

- 15 min — 1.
  Complete the final quiz
- 15 min — 2.
  Verify the exam workspace
- 75 min — 3.
  Investigate the failure
- 75 min — 4.
  Justify and submit a repair

## Check · Evaluate

Match observations across a boundary and explain the fault.
Test two patches separately from the same starting state on an input that distinguishes them.
Verify the chosen repair on the original and comparison cases.

## Depth limit

Work individually under supervision with working source, fault changes, both repairs, supplied references and conventional tools.
No AI assistance, peer help or sharing exam work.

## Exercise checkpoints

### 1. Complete the final quiz

Incomplete checkpoint.
This draft has no questions yet.

### 2. Verify the exam workspace

Incomplete checkpoint.
This draft has no questions yet.

### 3. Investigate the failure

Incomplete checkpoint.
This draft has no questions yet.

### 4. Justify and submit a repair

Incomplete checkpoint.
This draft has no questions yet.
