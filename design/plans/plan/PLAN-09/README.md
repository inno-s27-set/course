<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-09/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-09 · Week 9

[Week 9](../../README.md) · [Overview](README.md) · [Activities](activities.md) · [Evidence](evidence.md) · [Instructor brief](brief.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-04](../PLAN-04/README.md), [PLAN-06](../PLAN-06/README.md), [PLAN-08](../PLAN-08/README.md)

Prior staging and handler work expected.
Timeout correlation without a response remains unverified.

Select a revision check only if evidence suggests stale deployment.

Select a service check if evidence suggests a stopped service.
No universal Docker requirement.

[Entry assumptions](evidence.md#assumed-on-entry) · [Preparation before use](evidence.md#preparation-before-use)

### Intended outcomes

Separate duplicate events from failed requests and judge the load report against the requirement.
Use staff instrumentation and seeded activity.
Defer alert configuration, tracing setup and load generation.

### Key checks

Quiz — QUIZ-09

No lab checks mapped yet.

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- [Lecture session](../../../../lectures/lecture-09/session.ncl)
- Lab exercises — [EX@LAB-09//EX-01 · 1.
  Check the staging client](brief.md#exlab-09ex-01), [EX@LAB-09//EX-02 · 2.
  Trace two requests](brief.md#exlab-09ex-02), [EX@LAB-09//EX-03 · 3.
  Count failed requests](brief.md#exlab-09ex-03), [EX@LAB-09//EX-04 · 4.
  Evaluate the results report](brief.md#exlab-09ex-04)
- [Private TA guide](../../../../labs/lab-09/TA.md)

## Lecture · 90 min

[Run the lecture](activities.md#lecture-activities--90-minutes)

> **Problem.**
> On staging, requesting the closed poll 17 result succeeds once and times out on a later attempt.
> The dashboard counts failures, but repeated events for one timed-out request make the count hard to read.
> Each attempt is matched by request ID to its events, and failed requests are counted distinctly from log events.
> A verdict about the poll 17 result needs every attempt, including failures, inside a stated timing boundary.

## Lab · 180 min

[Run the lab](activities.md#lab-activities--180-minutes)

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

## Section links

- <a id="activity-schedule"></a>[Activity schedule](activities.md#activity-schedule)
- <a id="exercise-checkpoints"></a>[Exercise checkpoints](activities.md#exercise-checkpoints)
- <a id="weekly-intent-and-evidence"></a>[Weekly intent and evidence](evidence.md#weekly-intent-and-evidence)
- <a id="teaching-links"></a>[Teaching links](evidence.md#teaching-links)
