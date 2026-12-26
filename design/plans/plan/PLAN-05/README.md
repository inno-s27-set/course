<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-05/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-05 · A teacher cannot close their own poll

[Week 5](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-04](../PLAN-04/README.md)

Quiz — QUIZ-05

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-05//EX-01 · 1.
  Start the local teacher session](brief.md#exlab-05ex-01), [EX@LAB-05//EX-02 · 2.
  Trace a teacher session](brief.md#exlab-05ex-02), [EX@LAB-05//EX-03 · 3.
  Inspect the ownership check](brief.md#exlab-05ex-03), [EX@LAB-05//EX-04 · 4.
  Check both teachers](brief.md#exlab-05ex-04)
- [Topic notes](../../../plans/browser.md) · Customer access

## Lecture · 90 min

> **Problem.**
> Mira owns poll 17.
> Ana and Ben vote A, Ana switches to B, and Mira tries to close the poll so the class can see the result.
> Mira is refused when closing her own poll, although she signed in as a teacher.
> The owner can close poll 17, another teacher cannot, and a signed-out request is refused for a different reason.
> If authentication and ownership are conflated, the result in poll 17 is never revealed and every count is disputed.

Follow the Mira teacher session through one closing request for poll 17, with poll 18 owned by someone else as the control.
Demonstrate a breakpoint, caller inspection and resume in the session lookup.
Server sessions allow central revocation but require a lookup.
Compare a self-contained signed token before expiry.
Finish by changing one thing at a time -- no session, wrong teacher, right owner -- and predicting where the request stops.

## Lab · 180 min

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

- 10 min — 1.
  Start the local teacher session
- 20 min — 2.
  Trace a teacher session
- 30 min — 3.
  Inspect the ownership check
- 40 min — 4.
  Check both teachers

## Check · Analyze

Use the API contract and a changed request to distinguish a missing session from an authenticated user lacking permission.

## Depth limit

Inspect the browser and API with disposable accounts.
Defer frontend development and implementing authentication.

## Exercise checkpoints

### 1. Start the local teacher session

Incomplete checkpoint.
This draft has no questions yet.

### 2. Trace a teacher session

Incomplete checkpoint.
This draft has no questions yet.

### 3. Inspect the ownership check

Incomplete checkpoint.
This draft has no questions yet.

### 4. Check both teachers

Incomplete checkpoint.
This draft has no questions yet.
