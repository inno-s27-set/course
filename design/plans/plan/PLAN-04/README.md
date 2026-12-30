<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-04/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-04 · Week 4

[Week 4](../../README.md) · [Overview](README.md) · [Activities](activities.md) · [Evidence](evidence.md) · [Instructor brief](brief.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-02](../PLAN-02/README.md), [PLAN-03](../PLAN-03/README.md)

Use the [Networking example](../../../delivery/verify-release.md#locate-a-failed-connection-from-the-laptop) to separate the client location from the destination address.

Prior staging use and patch application expected.
No individual verification supplied.

Inspect a running container before interpreting its publication.

[Entry assumptions](evidence.md#assumed-on-entry) · [Preparation before use](evidence.md#preparation-before-use)

### Intended outcomes

Match the staging checkout to the intended revision and explain which path each probe tests.
Use the assigned IP and port.
Defer DNS administration, TLS provisioning and production operations.

### Key checks

Quiz — QUIZ-04

- [CHECK@LAB-04//EX-01//build-demo](activities.md#checklab-04ex-01build-demo) · Demonstration (guided)
- [CHECK@LAB-04//EX-03//route-demo](activities.md#checklab-04ex-03route-demo) · Demonstration (guided)

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- [Lecture session](../../../../lectures/lecture-04/session.ncl)
- Lab exercises — [EX@LAB-04//EX-01 · 1.
  Verify the running build](brief.md#exlab-04ex-01), [EX@LAB-04//EX-02 · 2.
  Trace the unreachable request](brief.md#exlab-04ex-02), [EX@LAB-04//EX-03 · 3.
  Retest the route](brief.md#exlab-04ex-03)
- [Private TA guide](../../../../labs/lab-04/TA.md)

## Lecture · 90 min

[Run the lecture](activities.md#lecture-activities--90-minutes)

> **Problem.**
> A developer tests the staging API on the VM.
> A teammate tries it from a laptop on the lab network.
> The API answers on VM loopback.
> The laptop cannot connect at the assigned VM address and port.
> Both hosts should reach the API while the administrative viewer stays private.
> The team needs to let a customer try the release without exposing administrative data.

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
