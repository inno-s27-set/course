<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-02/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-02 · The teacher still sees the wrong poll results after a merge

[Week 2](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-01](../PLAN-01/README.md)

Quiz — QUIZ-02

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-02//EX-01 · 1.
  Run the local app](brief.md#exlab-02ex-01), [EX@LAB-02//EX-02 · 2.
  Trace the wrong results link](brief.md#exlab-02ex-02), [EX@LAB-02//EX-03 · 3.
  Review the link correction](brief.md#exlab-02ex-03), [EX@LAB-02//EX-04 · 4.
  Verify the deployed revision](brief.md#exlab-02ex-04)
- [Topic notes](../../../delivery/collaboration.md) · Individual contributions

## Lecture · 90 min

> **Problem.**
> In poll 17 Ana switches from A to B.
> A partner merges a results-link correction and the class still sees the wrong poll results.
> The merged change is on the branch, but the deployed page still does not show the corrected destination.
> Both poll links work on staging for the merged revision, and the change that broke them is identifiable.
> A correct change that never reaches deployment looks like a counting fault.
> Revision identity separates the two.

Return to poll 17 with Ana switched from A to B and poll 18 as the untouched control.
Trace the wrong results link to the change that altered its destination, then verify the merged revision on staging.
Protected branches make review visible but add a dependency on a partner.
Compare a direct push using the same change.
Close by naming the running revision separately from the checkout that produced it.

## Lab · 180 min

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

- 10 min — 1.
  Run the local app
- 25 min — 2.
  Trace the wrong results link
- 35 min — 3.
  Review the link correction
- 30 min — 4.
  Verify the deployed revision

## Check · Apply

Show the merged change and verify both poll links on staging.
Explain why the page was still wrong after the merge.

## Depth limit

Read a supplied workflow.
Defer advanced history repair and grading written reviews.

## Exercise checkpoints

### 1. Run the local app

Incomplete checkpoint.
This draft has no questions yet.

### 2. Trace the wrong results link

Incomplete checkpoint.
This draft has no questions yet.

### 3. Review the link correction

Incomplete checkpoint.
This draft has no questions yet.

### 4. Verify the deployed revision

Incomplete checkpoint.
This draft has no questions yet.
