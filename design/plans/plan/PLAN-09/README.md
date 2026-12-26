<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-09/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-09 · Poll results time out on staging

[Week 9](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-04](../PLAN-04/README.md), [PLAN-06](../PLAN-06/README.md), [PLAN-08](../PLAN-08/README.md)

Quiz — QUIZ-09

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-09//EX-01 · 1.
  Check the staging client](brief.md#exlab-09ex-01), [EX@LAB-09//EX-02 · 2.
  Trace two requests](brief.md#exlab-09ex-02), [EX@LAB-09//EX-03 · 3.
  Count failed requests](brief.md#exlab-09ex-03), [EX@LAB-09//EX-04 · 4.
  Evaluate the results report](brief.md#exlab-09ex-04)
- [Topic notes](../../../plans/observability.md) · Customer trial support

## Lecture · 90 min

> **Problem.**
> On staging, requesting the closed poll 17 result succeeds once and times out on a later attempt.
> The dashboard counts failures, but repeated events for one timed-out request make the count hard to read.
> Each attempt is matched by request ID to its events, and failed requests are counted distinctly from log events.
> A verdict about the poll 17 result needs every attempt, including failures, inside a stated timing boundary.

Trace two requests for the same closed poll 17 result, one successful and one timed out, recording the ID the client saw before dispatch.
A dashboard summarizes frequency but can obscure repeated events for one request.
Compare the underlying logs and a trace of one attempt.
Reconcile the dashboard count with distinct failed requests grouped by ID, and state what a missing event can and cannot prove.

## Lab · 180 min

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

- 10 min — 1.
  Check the staging client
- 25 min — 2.
  Trace two requests
- 40 min — 3.
  Count failed requests
- 25 min — 4.
  Evaluate the results report

## Check · Evaluate

Show matching events for a fresh request, explain the deduplicated failure count and justify the performance verdict using the tested workload, timing boundary and all attempts, including failures.

## Depth limit

Use staff instrumentation and seeded activity.
Defer alert configuration, tracing setup and load generation.

## Exercise checkpoints

### 1. Check the staging client

Incomplete checkpoint.
This draft has no questions yet.

### 2. Trace two requests

Incomplete checkpoint.
This draft has no questions yet.

### 3. Count failed requests

Incomplete checkpoint.
This draft has no questions yet.

### 4. Evaluate the results report

Incomplete checkpoint.
This draft has no questions yet.
