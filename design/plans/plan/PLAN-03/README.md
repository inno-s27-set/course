<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-03/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-03 · Week 3

[Week 3](../../README.md) · [Overview](README.md) · [Activities](activities.md) · [Evidence](evidence.md) · [Instructor brief](brief.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-01](../PLAN-01/README.md), [PLAN-02](../PLAN-02/README.md)

Follow the [teaching links](evidence.md#teaching-links) to see which parts of the [worked example](../../../delivery/verify-release.md#check-what-survives-container-replacement) students use.

Prior patch application, without evidence of independent patch design.

Previous staging deployment expected.
No individual diagnostic supplied.

[Entry assumptions](evidence.md#assumed-on-entry) · [Preparation before use](evidence.md#preparation-before-use)

### Intended outcomes

Predict and verify which votes persist under a changed mount configuration.
Relate the image, service logs, container IDs and mount paths to a keyed vote before and after replacement.
Distinguish a failed read from an empty result and explain the scope of reset.
Defer full manual teardown, orchestration and backup administration.

### Key checks

Quiz — QUIZ-03

- [CHECK@LAB-03//EX-01//baseline](activities.md#checklab-03ex-01baseline) · Demonstration (guided)
- [CHECK@LAB-03//EX-02//recovery-demo](activities.md#checklab-03ex-02recovery-demo) · Demonstration (guided)
- [CHECK@LAB-03//EX-03//storage](activities.md#checklab-03ex-03storage) · Demonstration (guided)
- [CHECK@LAB-03//EX-04//mount-demo](activities.md#checklab-03ex-04mount-demo) · Demonstration (guided)

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- [Lecture session](../../../../lectures/lecture-03/session.ncl)
- Lab exercises — [EX@LAB-03//EX-01 · 1.
  Start the recovery environment](brief.md#exlab-03ex-01), [EX@LAB-03//EX-02 · 2.
  Recover a stalled save](brief.md#exlab-03ex-02), [EX@LAB-03//EX-03 · 3.
  Compare restart and replacement](brief.md#exlab-03ex-03), [EX@LAB-03//EX-04 · 4.
  Verify the storage repair](brief.md#exlab-03ex-04)
- [Private TA guide](../../../../labs/lab-03/TA.md)

## Lecture · 90 min

[Run the lecture](activities.md#lecture-activities--90-minutes)

> **Problem.**
> A student saves a vote.
> The team restarts the database container, then replaces it with the same configuration.
> The vote is still there after the restart.
> After replacement, a lookup for the same poll and voter returns no choice.
> The student should be able to retrieve the vote after either operation.
> A deployment can erase customer work even when every service starts.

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
