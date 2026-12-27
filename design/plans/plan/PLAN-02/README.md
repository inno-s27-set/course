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
- [Instructor notes](../../../delivery/collaboration.md)
- Software Project — Individual contributions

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

**Target Bloom level** · Apply

## Depth limit

Read a supplied workflow.
Defer advanced history repair and grading written reviews.

## Weekly intent and evidence

Compare the [plan](plan.ncl) with mapped opportunities.
Only exact actions and levels match.
Assumptions and checks establish no individual attainment.
Missing checks invite review only.

### Assumed on entry

Undecided — knowledge, competencies, tools.

- Background · CMP:run-known-revision — Week 1 setup precedes local startup.
  Partner-assisted success does not verify individual readiness or revision selection. ([design/plans/plan/PLAN-02/plan.ncl · requires (setup), lab](../../../../design/plans/plan/PLAN-02/plan.ncl)).
  Earlier weeks — Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned

### Expected and scheduled outcomes

Identify the merged fix and show the approval and merge.
Use the supplied staging command.
Undecided — knowledge, competencies.

Introductions include demonstrations.
Incidental tool use earns no practice credit.

- **[Expected](plan.ncl)** · `TOOL@TOPIC:integration//git` · No mapped practice or check
  - Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
- **[Expected](plan.ncl)** · `TOOL@TOPIC:integration//github` · No mapped practice or check
  - Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
- **Unknown mapping** · `CMP:run-known-revision` · level unknown
  - Check · [W2 quiz · CHECK@QUIZ-02//q1](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · recognize · Identify the requested revision in a checkout log · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.
  - Check · [W2 quiz · CHECK@QUIZ-02//q2](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select a checkout command for a supplied revision · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.
  - Check · [W2 quiz · CHECK@QUIZ-02//q5](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select evidence of a clean run at the requested revision · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.
- **Unknown mapping** · `CMP:explain-transformation` · level unknown
  - Check · [W2 quiz · CHECK@QUIZ-02//q3](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Predict a supplied input’s result · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.
- **Unknown mapping** · `CMP:prepare-change` · level unknown
  - Check · [W2 quiz · CHECK@QUIZ-02//q4](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select files for a focused change · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.
  - Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
- **Unknown mapping** · `CMP:verify-deployment` · level unknown
  - Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
- **Unknown mapping** · `CMP:trace-behavior` · level unknown
  - Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
- **Incidental only** · `TOOL@TOPIC:browser//browser`
  - Incidental use · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
- **Unknown mapping** · `CMP:communicate-evidence` · level unknown
  - Practice · [W2 lab · Week 2 boundary](../../../../design/assessment/assessment.md#L694-L700) · week-end · planned · guided · explain · Distinguish prediction, observation and interpretation · Example asks for the actual destination and last successful deployment revision.

### Preparation before use

Compare the first use of each demand under the stated guidance.
Unordered uses remain separate.
Checks never supply preparation.
Unsupported means no suitable preparation or assumption is mapped.
Actual coverage remains unknown outside the [review limits](../../../coverage.md#plan-02).

- **Unknown mapping** · `CMP:run-known-revision` · level unknown — Check · [W2 quiz · CHECK@QUIZ-02//q1](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · recognize · Identify the requested revision in a checkout log · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
  No live execution.
  - Earlier weeks — Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
- **Unknown mapping** · `CMP:run-known-revision` · level unknown — Check · [W2 quiz · CHECK@QUIZ-02//q2](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select a checkout command for a supplied revision · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
  No live execution.
  - Earlier weeks — Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
- **Unknown mapping** · `CMP:explain-transformation` · level unknown — Check · [W2 quiz · CHECK@QUIZ-02//q3](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Predict a supplied input’s result · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
  No live execution.
  - Earlier weeks — Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
- **Unknown mapping** · `CMP:prepare-change` · level unknown — Check · [W2 quiz · CHECK@QUIZ-02//q4](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select files for a focused change · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
  No live execution.
- **Unknown mapping** · `CMP:run-known-revision` · level unknown — Check · [W2 quiz · CHECK@QUIZ-02//q5](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select evidence of a clean run at the requested revision · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
  No live execution.
  - Earlier weeks — Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned
- **Unknown mapping** · `Match revision identifiers across artifacts` — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · Match revision identifiers across artifacts · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · [design/competencies/cmp/verify-deployment.md#L12-L19](../../../../design/competencies/cmp/verify-deployment.md#L12-L19)
- **Unknown mapping** · `CMP:communicate-evidence` · level unknown — Practice · [W2 lab · Week 2 boundary](../../../../design/assessment/assessment.md#L694-L700) · week-end · planned · guided · explain · Distinguish prediction, observation and interpretation · Example asks for the actual destination and last successful deployment revision.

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
