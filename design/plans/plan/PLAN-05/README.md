<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-05/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-05 · Week 5

[Week 5](../../README.md) · [Overview](README.md) · [Activities](activities.md) · [Evidence](evidence.md) · [Instructor brief](brief.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-04](../PLAN-04/README.md)

Staging precedes this investigation.
Prior request tracing does not establish session or ownership knowledge.

[Entry assumptions](evidence.md#assumed-on-entry) · [Preparation before use](evidence.md#preparation-before-use)

### Intended outcomes

Distinguish missing authentication from denied access on a changed request.
Inspect the browser and API with disposable accounts.
Defer frontend development and implementing authentication.

### Key checks

Quiz — QUIZ-05

No lab checks mapped yet.

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- [Lecture session](../../../../lectures/lecture-05/session.ncl)
- Lab exercises — [EX@LAB-05//EX-01 · 1.
  Start the local teacher session](brief.md#exlab-05ex-01), [EX@LAB-05//EX-02 · 2.
  Trace a teacher session](brief.md#exlab-05ex-02), [EX@LAB-05//EX-03 · 3.
  Inspect the ownership check](brief.md#exlab-05ex-03), [EX@LAB-05//EX-04 · 4.
  Check both teachers](brief.md#exlab-05ex-04)
- [Private TA guide](../../../../labs/lab-05/TA.md)

## Lecture · 90 min

[Run the lecture](activities.md#lecture-activities--90-minutes)

> **Problem.**
> Mira owns poll 17.
> Ana and Ben vote A, Ana switches to B, and Mira tries to close the poll so the class can see the result.
> Mira is refused when closing her own poll, although she signed in as a teacher.
> The owner can close poll 17, another teacher cannot, and a signed-out request is refused for a different reason.
> If authentication and ownership are conflated, the result in poll 17 is never revealed and every count is disputed.

## Lab · 180 min

[Run the lab](activities.md#lab-activities--180-minutes)

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

## Section links

- <a id="activity-schedule"></a>[Activity schedule](activities.md#activity-schedule)
- <a id="exercise-checkpoints"></a>[Exercise checkpoints](activities.md#exercise-checkpoints)
- <a id="weekly-intent-and-evidence"></a>[Weekly intent and evidence](evidence.md#weekly-intent-and-evidence)
- <a id="teaching-links"></a>[Teaching links](evidence.md#teaching-links)
