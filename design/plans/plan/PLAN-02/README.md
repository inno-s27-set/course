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

See the [instructor guide](#instructor-guide), [operations and tools](#operations-and-tools), [weekly learning outcomes](#weekly-learning-outcomes) and [assessment coverage](#assessment-coverage).

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-02//EX-01 · 1.
  Start the baseline](brief.md#exlab-02ex-01), [EX@LAB-02//EX-02 · 2.
  Trace the regression](brief.md#exlab-02ex-02), [EX@LAB-02//EX-03 · 3.
  Review the correction](brief.md#exlab-02ex-03), [EX@LAB-02//EX-04 · 4.
  Check staging](brief.md#exlab-02ex-04)
- [Instructor notes](../../../delivery/collaboration.md)
- Software Project — Individual contributions

Did the tested merge answer both results links?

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
  Start the baseline
- 25 min — 2.
  Trace the regression
- 35 min — 3.
  Review the correction
- 30 min — 4.
  Check staging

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

Reuse the Week 1 shell, Python invocation and latest-choice prediction with supplied commands.
Give individual startup help where needed.
Undecided — competencies.

- `PRIN@TOPIC:database//latest-accepted-update` · apply · Earlier weeks — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.<br>Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.<br>Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Collect the trace before revealing the worked output.<br>Check · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- `TOOL@TOPIC:shell//terminal-and-shell` · Earlier weeks — Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · labs/lab-01/lab/exercises/exercise-03/README.md#capture-each-run](../../../../labs/lab-01/lab/exercises/exercise-03/README.md#capture-each-run) · planned · guided · procedure · Redirect the streams and save the status before printing either file.
- `TOOL@TOPIC:python//python-interpreter` · Earlier weeks — Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · labs/lab-01/README.md#start-here](../../../../labs/lab-01/README.md#start-here) · planned · guided · procedure · Verify the selected executable and version and invoke the first case.
- Background · CMP:run-known-revision — Week 1 setup precedes local startup.
  Partner-assisted success does not verify individual readiness or revision selection. ([design/plans/plan/PLAN-02/plan.ncl · requires (setup), lab](../../../../design/plans/plan/PLAN-02/plan.ncl)).
  Earlier weeks — Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned

### Expected and scheduled outcomes

Use the supplied correction and commands to match approval, branch and main checks and both external responses to their revisions before and after deployment.

Introductions include demonstrations.
Incidental tool use earns no practice credit.

- **[Expected](plan.ncl)** · `CONCEPT@TOPIC:integration//revision-identity` · apply
  - Introduction · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.
  - Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `CONCEPT@TOPIC:integration//protected-merge` · apply
  - Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
  - Practice · [W2 lecture · OP@PLAN-02//ACT:compare-direct-push//compare-direct-push](../../../../lectures/lecture-02/session.ncl) · planned · guided · Mark which steps require a second person.
  - Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `CONCEPT@TOPIC:integration//ci-outcome` · apply
  - Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
  - Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `LVL@CMP:prepare-change//review-diff/basic`
  - Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
  - Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `LVL@CMP:prepare-change//trace-approval/basic`
  - Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
  - Practice · [W2 lecture · OP@PLAN-02//ACT:compare-direct-push//compare-direct-push](../../../../lectures/lecture-02/session.ncl) · planned · guided · Mark which steps require a second person.
  - Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `LVL@CMP:interpret-ci-run//match-run/basic`
  - Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
  - Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `LVL@CMP:verify-deployment//match-build/basic`
  - Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `LVL@CMP:verify-deployment//replay-endpoint/basic`
  - Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `LVL@CMP:verify-deployment//report-findings/basic`
  - Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `LVL@CMP:trace-behavior//compare-trace/basic`
  - Introduction · [W2 lecture · OP@PLAN-02//ACT:trace-link//trace-link](../../../../lectures/lecture-02/session.ncl) · planned · Highlight the mapping and tally independently.
  - Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-02//CHECK:trace//show](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `TOOL@TOPIC:integration//git` · No mapped check
  - Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:trace-link//trace-link](../../../../lectures/lecture-02/session.ncl) · planned · Highlight the mapping and tally independently.
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Incidental use · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · Model one evidence row.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Incidental use · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · Point to LINKS and the latest assignment.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-02//CHECK:trace//show](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Incidental use · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · Supply the diff checklist and mark the checkout step.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Incidental use · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · Supply the VM route, restart commands and evidence columns.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Practice · [W2 lab · labs/lab-02/lab/exercises/exercise-02/README.md#compare-two-commits](../../../../labs/lab-02/lab/exercises/exercise-02/README.md#compare-two-commits) · planned · guided · procedure · Compare the regression with its parent and check the supplied patch in reverse.
- **[Expected](plan.ncl)** · `TOOL@TOPIC:integration//github` · No mapped check
  - Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Incidental use · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · Supply the diff checklist and mark the checkout step.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Incidental use · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · Supply the VM route, restart commands and evidence columns.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Practice · [W2 lab · labs/lab-02/lab/exercises/exercise-03/README.md#match-the-runs](../../../../labs/lab-02/lab/exercises/exercise-03/README.md#match-the-runs) · planned · guided · procedure · Check the PR target, observe the blocked merge and match the reviewer to the approved head.
- **[Expected](plan.ncl)** · `TOOL@TOPIC:integration//github-actions` · No mapped check
  - Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Incidental use · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · Supply the diff checklist and mark the checkout step.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Incidental use · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · Supply the VM route, restart commands and evidence columns.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Practice · [W2 lab · labs/lab-02/lab/exercises/exercise-03/README.md#match-the-runs](../../../../labs/lab-02/lab/exercises/exercise-03/README.md#match-the-runs) · planned · guided · procedure · Read event, ref, checkout and tally output in the branch and main push runs.
- **[Expected](plan.ncl)** · `TOOL@TOPIC:browser//browser` · No mapped check
  - Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:trace-link//trace-link](../../../../lectures/lecture-02/session.ncl) · planned · Highlight the mapping and tally independently.
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Incidental use · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · Model one evidence row.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Incidental use · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · Point to LINKS and the latest assignment.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-02//CHECK:trace//show](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Incidental use · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · Supply the diff checklist and mark the checkout step.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Incidental use · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · Supply the VM route, restart commands and evidence columns.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Practice · [W2 lab · labs/lab-02/lab/exercises/exercise-04/README.md#verify-the-replacement](../../../../labs/lab-02/lab/exercises/exercise-04/README.md#verify-the-replacement) · planned · guided · procedure · Reopen both links from the list and compare destinations and visible build IDs after replacement.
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
- **Additional** · `TOOL@TOPIC:shell//terminal-and-shell`
  - Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:trace-link//trace-link](../../../../lectures/lecture-02/session.ncl) · planned · Highlight the mapping and tally independently.
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Incidental use · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · Model one evidence row.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Incidental use · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · Point to LINKS and the latest assignment.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-02//CHECK:trace//show](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Incidental use · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · Supply the diff checklist and mark the checkout step.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Incidental use · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · Supply the VM route, restart commands and evidence columns.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Additional** · `TOOL@TOPIC:ssh//ssh`
  - Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Incidental use · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · Supply the VM route, restart commands and evidence columns.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Additional** · `TOOL@TOPIC:python//python-interpreter`
  - Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:trace-link//trace-link](../../../../lectures/lecture-02/session.ncl) · planned · Highlight the mapping and tally independently.
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
  - Demonstration · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Incidental use · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · Model one evidence row.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Incidental use · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · Point to LINKS and the latest assignment.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-02//CHECK:trace//show](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Incidental use · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · Supply the diff checklist and mark the checkout step.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Incidental use · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · Supply the VM route, restart commands and evidence columns.
  - Incidental use · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Additional** · `LVL@CMP:run-known-revision//identify-checkout/basic`
  - Introduction · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.
  - Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided
- **Additional** · `LVL@CMP:reproduce-discrepancy//find-control/basic`
  - Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided
- **Additional** · `PRIN@TOPIC:database//latest-accepted-update` · apply
  - Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.
- **Additional** · `LVL@CMP:explain-transformation//check-execution/basic`
  - Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.
  - Check · [W2 lab checkpoint · OP@LAB-02//EX-02//CHECK:trace//show](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **Additional** · `LVL@CMP:reproduce-discrepancy//replay-symptom/basic`
  - Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.
- **Unknown mapping** · `CMP:communicate-evidence` · level unknown
  - Practice · [W2 lab · Week 2 boundary](../../../../design/assessment/assessment.md#L694-L700) · week-end · planned · guided · explain · Distinguish prediction, observation and interpretation · Example asks for the actual destination and last successful deployment revision.

### Preparation before use

Compare the first use of each demand under the stated guidance.
Unordered uses remain separate.
Checks never supply preparation.
Unsupported means no suitable preparation or assumption is mapped.
Missing evidence leaves [preparation](../../../coverage.md#findings) unknown.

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
- **Unknown order** · `CONCEPT@TOPIC:integration//revision-identity` · apply — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:integration//revision-identity · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · [design/competencies/cmp/verify-deployment.md#L12-L19](../../../../design/competencies/cmp/verify-deployment.md#L12-L19)
  - Order unknown — Introduction · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.<br>Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
- **Earlier in week** · `CONCEPT@TOPIC:integration//protected-merge` · apply — Practice · [W2 lecture · OP@PLAN-02//ACT:compare-direct-push//compare-direct-push](../../../../lectures/lecture-02/session.ncl) · planned · guided · Mark which steps require a second person.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
- **Earlier in week** · `LVL@CMP:prepare-change//trace-approval/basic` — Practice · [W2 lecture · OP@PLAN-02//ACT:compare-direct-push//compare-direct-push](../../../../lectures/lecture-02/session.ncl) · planned · guided · Mark which steps require a second person.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
- **Earlier in week** · `CONCEPT@TOPIC:integration//revision-identity` · apply — Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.<br>Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Order unknown — Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Earlier in week** · `LVL@CMP:run-known-revision//identify-checkout/basic` — Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.
  - Earlier weeks — Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.
- **Unsupported in mappings** · `LVL@CMP:reproduce-discrepancy//find-control/basic` — Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.
- **Earlier in week** · `CONCEPT@TOPIC:integration//revision-identity` · apply — Check · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.<br>Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.<br>Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.
  - Order unknown — Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Earlier in week** · `CONCEPT@TOPIC:integration//revision-identity` · apply — Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.<br>Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.<br>Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
  - Order unknown — Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Earlier in week** · `CONCEPT@TOPIC:integration//revision-identity` · apply — Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.<br>Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.
  - Order unknown — Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Earlier in week** · `LVL@CMP:run-known-revision//identify-checkout/basic` — Check · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Earlier weeks — Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Use the platform guide and TA installation help.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.<br>Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.
- **Earlier in week** · `LVL@CMP:reproduce-discrepancy//find-control/basic` — Check · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.
- **Prior weeks** · `PRIN@TOPIC:database//latest-accepted-update` · apply — Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.
  - Earlier weeks — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.<br>Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.<br>Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Collect the trace before revealing the worked output.<br>Check · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **Prior weeks** · `CONCEPT@TOPIC:database//current-state-and-event-history` · explain — Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · [wiki/database.md#latest-accepted-update](../../../../wiki/database.md#latest-accepted-update)
  - Earlier weeks — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//history](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.
- **Unsupported in mappings** · `LVL@CMP:explain-transformation//check-execution/basic` — Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.
- **Unsupported in mappings** · `LVL@CMP:reproduce-discrepancy//replay-symptom/basic` — Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.
- **Earlier in week** · `LVL@CMP:trace-behavior//compare-trace/basic` — Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:trace-link//trace-link](../../../../lectures/lecture-02/session.ncl) · planned · Highlight the mapping and tally independently.
- **Earlier in week** · `LVL@CMP:explain-transformation//check-execution/basic` — Check · [W2 lab checkpoint · OP@LAB-02//EX-02//CHECK:trace//show](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.
- **Earlier in week** · `LVL@CMP:trace-behavior//compare-trace/basic` — Check · [W2 lab checkpoint · OP@LAB-02//EX-02//CHECK:trace//show](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:trace-link//trace-link](../../../../lectures/lecture-02/session.ncl) · planned · Highlight the mapping and tally independently.<br>Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.
- **Earlier in week** · `CONCEPT@TOPIC:integration//revision-identity` · apply — Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.<br>Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Order unknown — Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Earlier in week** · `CONCEPT@TOPIC:integration//protected-merge` · apply — Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.<br>Practice · [W2 lecture · OP@PLAN-02//ACT:compare-direct-push//compare-direct-push](../../../../lectures/lecture-02/session.ncl) · planned · guided · Mark which steps require a second person.
- **Earlier in week** · `CONCEPT@TOPIC:integration//ci-outcome` · apply — Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
- **Earlier in week** · `LVL@CMP:prepare-change//review-diff/basic` — Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
  - Earlier weeks — Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the patch, review checklist and reversal commands.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
- **Earlier in week** · `LVL@CMP:prepare-change//trace-approval/basic` — Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.<br>Practice · [W2 lecture · OP@PLAN-02//ACT:compare-direct-push//compare-direct-push](../../../../lectures/lecture-02/session.ncl) · planned · guided · Mark which steps require a second person.
- **Earlier in week** · `LVL@CMP:interpret-ci-run//match-run/basic` — Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
- **Earlier in week** · `CONCEPT@TOPIC:integration//protected-merge` · apply — Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.<br>Practice · [W2 lecture · OP@PLAN-02//ACT:compare-direct-push//compare-direct-push](../../../../lectures/lecture-02/session.ncl) · planned · guided · Mark which steps require a second person.<br>Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
- **Earlier in week** · `CONCEPT@TOPIC:integration//ci-outcome` · apply — Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.<br>Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
- **Earlier in week** · `LVL@CMP:prepare-change//review-diff/basic` — Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier weeks — Introduction · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the patch, review checklist and reversal commands.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.<br>Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
- **Earlier in week** · `LVL@CMP:prepare-change//trace-approval/basic` — Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.<br>Practice · [W2 lecture · OP@PLAN-02//ACT:compare-direct-push//compare-direct-push](../../../../lectures/lecture-02/session.ncl) · planned · guided · Mark which steps require a second person.<br>Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
- **Earlier in week** · `LVL@CMP:interpret-ci-run//match-run/basic` — Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.<br>Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.
- **Earlier in week** · `CONCEPT@TOPIC:integration//revision-identity` · apply — Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.<br>Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Order unknown — Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Earlier in week** · `LVL@CMP:verify-deployment//match-build/basic` — Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
- **Earlier in week** · `LVL@CMP:verify-deployment//replay-endpoint/basic` — Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
- **Earlier in week** · `LVL@CMP:verify-deployment//report-findings/basic` — Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
- **Earlier in week** · `LVL@CMP:verify-deployment//match-build/basic` — Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.
- **Earlier in week** · `LVL@CMP:verify-deployment//replay-endpoint/basic` — Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.
- **Earlier in week** · `LVL@CMP:verify-deployment//report-findings/basic` — Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.
- **Unknown mapping** · `CMP:communicate-evidence` · level unknown — Practice · [W2 lab · Week 2 boundary](../../../../design/assessment/assessment.md#L694-L700) · week-end · planned · guided · explain · Distinguish prediction, observation and interpretation · Example asks for the actual destination and last successful deployment revision.
- **Unknown timing** · `TOOL@TOPIC:integration//git` — Practice · [W2 lab · labs/lab-02/lab/exercises/exercise-02/README.md#compare-two-commits](../../../../labs/lab-02/lab/exercises/exercise-02/README.md#compare-two-commits) · planned · guided · procedure · Compare the regression with its parent and check the supplied patch in reverse.
  - Earlier weeks — Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//fresh-checkout](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · labs/lab-01/lab/exercises/exercise-03/README.md#restore-the-baseline](../../../../labs/lab-01/lab/exercises/exercise-03/README.md#restore-the-baseline) · planned · guided · procedure · Reverse the staged patch and verify a clean checkout.
  - Order unknown — Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:trace-link//trace-link](../../../../lectures/lecture-02/session.ncl) · planned · Highlight the mapping and tally independently.<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
- **Unknown timing** · `TOOL@TOPIC:integration//github` — Practice · [W2 lab · labs/lab-02/lab/exercises/exercise-03/README.md#match-the-runs](../../../../labs/lab-02/lab/exercises/exercise-03/README.md#match-the-runs) · planned · guided · procedure · Check the PR target, observe the blocked merge and match the reviewer to the approved head.
  - Order unknown — Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
- **Unknown timing** · `TOOL@TOPIC:integration//github-actions` — Practice · [W2 lab · labs/lab-02/lab/exercises/exercise-03/README.md#match-the-runs](../../../../labs/lab-02/lab/exercises/exercise-03/README.md#match-the-runs) · planned · guided · procedure · Read event, ref, checkout and tally output in the branch and main push runs.
  - Order unknown — Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
- **Unknown timing** · `TOOL@TOPIC:browser//browser` — Practice · [W2 lab · labs/lab-02/lab/exercises/exercise-04/README.md#verify-the-replacement](../../../../labs/lab-02/lab/exercises/exercise-04/README.md#verify-the-replacement) · planned · guided · procedure · Reopen both links from the list and compare destinations and visible build IDs after replacement.
  - Order unknown — Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:trace-link//trace-link](../../../../lectures/lecture-02/session.ncl) · planned · Highlight the mapping and tally independently.<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.

## Curriculum inventory

Repeat Week 1 startup and the latest-choice rule before comparing Git and process IDs.
Provide the two-commit release, reviewer, marked Actions logs, staging URL, SSH access and evidence columns.
Model a response row and mark the checkout step.
Arrange a replacement reviewer or prepared fork and record missing individual steps.

## Weekly learning outcomes

These actions come from scheduled student practice.
The levels describe the task with the available help.
See [course progression](../../../curriculum/progression.md) for introductions, prerequisites and checks.

| Performance                                                                                           | Level | Support | What students practise                                                                                                                                                 |
| ----------------------------------------------------------------------------------------------------- | ----- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Trace an approved change to its merge](../../../competencies/cmp/prepare-change.md)                  | Basic | Guided  | Compare the reviewed timeline with a direct push of the same edit.<br>Apply the reverse patch, test both links, review in pairs and match each push log to its commit. |
| [Match a checkout to the requested revision](../../../competencies/cmp/run-known-revision.md)         | Basic | Guided  | Identify the baseline and follow both links from the list.                                                                                                             |
| [Find a nearby working case](../../../competencies/cmp/reproduce-discrepancy.md)                      | Basic | Guided  | Identify the baseline and follow both links from the list.                                                                                                             |
| [Explain prediction differences using execution](../../../competencies/cmp/explain-transformation.md) | Basic | Guided  | Trace Ana’s overwrite and compare both responses with the parent and the supplied diff.                                                                                |
| [Reproduce and record the symptom](../../../competencies/cmp/reproduce-discrepancy.md)                | Basic | Guided  | Trace Ana’s overwrite and compare both responses with the parent and the supplied diff.                                                                                |
| [Identify agreement or divergence in a trace](../../../competencies/cmp/trace-behavior.md)            | Basic | Guided  | Trace Ana’s overwrite and compare both responses with the parent and the supplied diff.                                                                                |
| [Justify the final staged change](../../../competencies/cmp/prepare-change.md)                        | Basic | Guided  | Apply the reverse patch, test both links, review in pairs and match each push log to its commit.                                                                       |
| [Match a CI run to a change](../../../competencies/cmp/interpret-ci-run.md)                           | Basic | Guided  | Apply the reverse patch, test both links, review in pairs and match each push log to its commit.                                                                       |
| [Match the served build to the reviewed revision](../../../competencies/cmp/verify-deployment.md)     | Basic | Guided  | Compare the laptop responses before and after deploying the merge to the VM.                                                                                           |
| [Check required behavior at the target endpoint](../../../competencies/cmp/verify-deployment.md)      | Basic | Guided  | Compare the laptop responses before and after deploying the merge to the VM.                                                                                           |
| [Report build identity and behavior separately](../../../competencies/cmp/verify-deployment.md)       | Basic | Guided  | Compare the laptop responses before and after deploying the merge to the VM.                                                                                           |

| Knowledge                                                                                                        | Action | Support | What students practise                                                                           |
| ---------------------------------------------------------------------------------------------------------------- | ------ | ------- | ------------------------------------------------------------------------------------------------ |
| [Protected merge](../../../../wiki/integration.md#protected-merge)                                               | apply  | Guided  | Compare the reviewed timeline with a direct push of the same edit.                               |
| [Revision identity](../../../../wiki/integration.md#revision-identity)                                           | apply  | Guided  | Identify the baseline and follow both links from the list.                                       |
| [The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update) | apply  | Guided  | Trace Ana’s overwrite and compare both responses with the parent and the supplied diff.          |
| [Revision identity](../../../../wiki/integration.md#revision-identity)                                           | apply  | Guided  | Apply the reverse patch, test both links, review in pairs and match each push log to its commit. |
| [Protected merge](../../../../wiki/integration.md#protected-merge)                                               | apply  | Guided  | Apply the reverse patch, test both links, review in pairs and match each push log to its commit. |
| [CI check outcome](../../../../wiki/integration.md#ci-outcome)                                                   | apply  | Guided  | Apply the reverse patch, test both links, review in pairs and match each push log to its commit. |
| [Revision identity](../../../../wiki/integration.md#revision-identity)                                           | apply  | Guided  | Compare the laptop responses before and after deploying the merge to the VM.                     |

## Instructor guide

Reserve 80 minutes for routine work including fork and VM access, quiz and submission.
Use 10 minutes for the control, 25 for the regression, 35 for review and 30 for staging.
The 180-minute lab includes 100 minutes for the 4 exercises and 80 minutes for the shared routine.
Rehearse with two accounts and a teaching VM before release.
Check branch rules, runner delays, SSH access, proxy routing and reset time.
Platform support and timings remain unverified.

### Lecture activities · 90 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                          | Support and pilot notes                                                                                              |
| ------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
|      10 | **Staff demonstration** · opening-incident — Mark the parent, fault and branch tip on the incident timeline.<br>**Student decisions** · None<br>**Expected results** · The running process retains its start revision.                                                                                   | Label the process start separately.<br>**Supplied choices** · Two vote histories and a moving branch                 |
|      15 | **Staff demonstration** · trace-link — Follow both labels and compare returned IDs with Ana’s latest choice.<br>**Student decisions** · None<br>**Expected results** · The tally keeps B while the first link leads to 18.                                                                               | Highlight the mapping and tally independently.<br>**Supplied choices** · Browser and switch check                    |
|      25 | **Staff demonstration** · prepare-change — Model a blocked merge, approval and separate branch and main push logs.<br>**Student decisions** · None<br>**Expected results** · The approved head and merge differ and a skipped step gives no test result.                                                 | Mark event, ref, checkout and executed command.<br>**Supplied choices** · Reviewed reverse patch and a skipped check |
|      25 | **Staff demonstration** · verify-deployment — Compare the merge with each laptop response before and after VM replacement.<br>**Student decisions** · None<br>**Expected results** · Both links initially return 18 and only the merged process restores 17.                                             | Display the SHA beside each returned poll.<br>**Supplied choices** · Main checkout with a stale server               |
|      15 | **Student practice** · compare-direct-push — Compare the reviewed timeline with a direct push of the same edit.<br>**Student decisions** · Which evidence disappears and when can review delay delivery?<br>**Expected results** · A direct push lacks peer approval and neither path proves deployment. | Mark which steps require a second person.<br>**Supplied choices** · Two printed timelines                            |

### 1. Start the baseline · 10 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                           | Support and pilot notes                                                                           |
| ------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
|      10 | **Student practice** · [EX@LAB-02//EX-01 · 1. Start the baseline](brief.md#exlab-02ex-01) · ACT@LAB-02//EX-01//baseline — Identify the baseline and follow both links from the list.<br>**Student decisions** · Do both links return the intended poll on the parent?<br>**Expected results** · Two matching destinations and counts with the parent SHA. | Model one evidence row.<br>**Supplied choices** · Release SHA, parent command and expected counts |

**Exercise criteria**

- Match the parent SHA and show 17 returning only B and 18 returning only A.

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. Which revision answered each link and what makes this a working control?

**Question 1**

**Demonstration** · CHECK@LAB-02//EX-01//baseline · Guidance · guided

**Expected outcome**

Match the parent SHA and show 17 returning only B and 18 returning only A.

**TA instructions**

Ask for the student’s own evidence and record any hints or unavailable observations.

**Hint on request**

Compare the page with the third Git ID.

**Limitations**

A local control says nothing about staging.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. Which revision answered each link and what makes this a working control?
   Match the parent SHA and show 17 returning only B and 18 returning only A. · CONCEPT@TOPIC:integration//revision-identity (apply) · LVL@CMP:run-known-revision//identify-checkout/basic · LVL@CMP:reproduce-discrepancy//find-control/basic

### 2. Trace the regression · 25 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                     | Support and pilot notes                                                                                           |
| ------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
|      25 | **Student practice** · [EX@LAB-02//EX-02 · 2. Trace the regression](brief.md#exlab-02ex-02) · ACT@LAB-02//EX-02//trace — Trace Ana’s overwrite and compare both responses with the parent and the supplied diff.<br>**Student decisions** · Did the tally or the destination change?<br>**Expected results** · The second write keeps B but the changed link takes 17 to 18 while 18 stays correct. | Point to LINKS and the latest assignment.<br>**Supplied choices** · Parent and fault SHAs, vote history and probe |

**Exercise criteria**

- Show the 17 to 18 mapping in the fault diff, the unchanged control and the second assignment that leaves B for Ana.

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. Which change explains the unexpected response despite a passing switch check?

**Question 1**

**Demonstration** · CHECK@LAB-02//EX-02//trace · Guidance · guided

**Expected outcome**

Show the 17 to 18 mapping in the fault diff, the unchanged control and the second assignment that leaves B for Ana.

**TA instructions**

Ask for the student’s own evidence and record any hints or unavailable observations.

**Hint on request**

Compare the returned poll ID with the link label.

**Limitations**

The check exercises one tally directly and never follows a link.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. Which change explains the unexpected response despite a passing switch check?
   Show the 17 to 18 mapping in the fault diff, the unchanged control and the second assignment that leaves B for Ana. · LVL@CMP:explain-transformation//check-execution/basic · LVL@CMP:trace-behavior//compare-trace/basic

### 3. Review the correction · 35 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                          | Support and pilot notes                                                                                                             |
| ------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
|      35 | **Student practice** · [EX@LAB-02//EX-03 · 3. Review the correction](brief.md#exlab-02ex-03) · ACT@LAB-02//EX-03//review — Apply the reverse patch, test both links, review in pairs and match each push log to its commit.<br>**Student decisions** · Is the approved change on main and which behavior did CI exercise?<br>**Expected results** · Only the mapping changes, the note stays local and each push checks the tally alone. | Supply the diff checklist and mark the checkout step.<br>**Supplied choices** · Correction, local note, protected fork and workflow |

**Exercise criteria**

- Exclude the note, show the link edit, target fork, approved head, reviewer and merge, then match each push SHA to its tally result.

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. How do the staged diff, approval and two run logs establish what reached main and what was tested?

**Question 1**

**Demonstration** · CHECK@LAB-02//EX-03//review · Guidance · guided

**Expected outcome**

Exclude the note, show the link edit, target fork, approved head, reviewer and merge, then match each push SHA to its tally result.

**TA instructions**

Ask for the student’s own evidence and record any hints or unavailable observations.

**Hint on request**

Compare the PR head and merge ID separately with git rev-parse in each log.

**Limitations**

Neither a passing tally nor the approval establishes either live destination.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. How do the staged diff, approval and two run logs establish what reached main and what was tested?
   Exclude the note, show the link edit, target fork, approved head, reviewer and merge, then match each push SHA to its tally result. · CONCEPT@TOPIC:integration//revision-identity (apply) · CONCEPT@TOPIC:integration//protected-merge (apply) · CONCEPT@TOPIC:integration//ci-outcome (apply) · LVL@CMP:prepare-change//review-diff/basic · LVL@CMP:prepare-change//trace-approval/basic · LVL@CMP:interpret-ci-run//match-run/basic

### 4. Check staging · 30 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                   | Support and pilot notes                                                                                                                 |
| ------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
|      30 | **Student practice** · [EX@LAB-02//EX-04 · 4. Check staging](brief.md#exlab-02ex-04) · ACT@LAB-02//EX-04//staging — Compare the laptop responses before and after deploying the merge to the VM.<br>**Student decisions** · Does each response identify the tested merge and satisfy the poll requirement?<br>**Expected results** · The stale build sends both links to 18 and the tested merge restores 17 without changing 18. | Supply the VM route, restart commands and evidence columns.<br>**Supplied choices** · Approved head, merge and run IDs plus both labels |

**Exercise criteria**

- Match review and main CI to the merge, contrast the stale SHA and both 18 responses with the merge SHA and distinct 17 and 18 results.
  Without IDs only behavior is known.

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. Which revision answered each link before and after replacement and what remains unverified?

**Question 1**

**Demonstration** · CHECK@LAB-02//EX-04//staging · Guidance · guided

**Expected outcome**

Match review and main CI to the merge, contrast the stale SHA and both 18 responses with the merge SHA and distinct 17 and 18 results.
Without IDs only behavior is known.

**TA instructions**

Ask for the student’s own evidence and record any hints or unavailable observations.

**Hint on request**

Read the identifier from each response before comparing counts.

**Limitations**

Two samples cannot establish every replica, voter or later deployment.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. Which revision answered each link before and after replacement and what remains unverified?
   Match review and main CI to the merge, contrast the stale SHA and both 18 responses with the merge SHA and distinct 17 and 18 results.
   Without IDs only behavior is known. · CONCEPT@TOPIC:integration//revision-identity (apply) · LVL@CMP:verify-deployment//match-build/basic · LVL@CMP:verify-deployment//replay-endpoint/basic · LVL@CMP:verify-deployment//report-findings/basic

## Teaching links

Demonstrations show what a prompt asks for.
Actual performance and help received can vary.
Unlisted items have unknown coverage.

| Source                        | Role                   | Item                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ----------------------------- | ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Lecture                       | Exposure               | [CMP:prepare-change · Prepare a focused change for review](../../../competencies/cmp/prepare-change.md)<br>[CMP:verify-deployment · Verify a deployed revision](../../../competencies/cmp/verify-deployment.md)<br>[CMP:trace-behavior · Trace system behavior](../../../competencies/cmp/trace-behavior.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| opening-incident              | 1. Exposure            | [CONCEPT@TOPIC:integration//revision-identity · Revision identity](../../../../wiki/integration.md#revision-identity)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| opening-incident              | 1. Exposure            | [LVL@CMP:run-known-revision//identify-checkout/basic · Run a known revision (identify-checkout/basic)](../../../competencies/cmp/run-known-revision.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| trace-link                    | 1. Exposure            | [LVL@CMP:trace-behavior//compare-trace/basic · Trace system behavior (compare-trace/basic)](../../../competencies/cmp/trace-behavior.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| prepare-change                | 1. Exposure            | [CONCEPT@TOPIC:integration//protected-merge · Protected merge](../../../../wiki/integration.md#protected-merge)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| prepare-change                | 1. Exposure            | [CONCEPT@TOPIC:integration//ci-outcome · CI check outcome](../../../../wiki/integration.md#ci-outcome)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| prepare-change                | 1. Exposure            | [LVL@CMP:prepare-change//review-diff/basic · Prepare a focused change for review (review-diff/basic)](../../../competencies/cmp/prepare-change.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| prepare-change                | 1. Exposure            | [LVL@CMP:prepare-change//trace-approval/basic · Prepare a focused change for review (trace-approval/basic)](../../../competencies/cmp/prepare-change.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| prepare-change                | 1. Exposure            | [LVL@CMP:interpret-ci-run//match-run/basic · Interpret a CI run (match-run/basic)](../../../competencies/cmp/interpret-ci-run.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| verify-deployment             | 1. Exposure            | [CONCEPT@TOPIC:integration//revision-identity · Revision identity](../../../../wiki/integration.md#revision-identity)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| verify-deployment             | 1. Exposure            | [LVL@CMP:verify-deployment//match-build/basic · Verify a deployed revision (match-build/basic)](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| verify-deployment             | 1. Exposure            | [LVL@CMP:verify-deployment//replay-endpoint/basic · Verify a deployed revision (replay-endpoint/basic)](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| verify-deployment             | 1. Exposure            | [LVL@CMP:verify-deployment//report-findings/basic · Verify a deployed revision (report-findings/basic)](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| compare-direct-push           | 1. Guided practice     | [CONCEPT@TOPIC:integration//protected-merge · Protected merge](../../../../wiki/integration.md#protected-merge)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| compare-direct-push           | 1. Guided practice     | [LVL@CMP:prepare-change//trace-approval/basic · Prepare a focused change for review (trace-approval/basic)](../../../competencies/cmp/prepare-change.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ACT@LAB-02//EX-01//baseline   | 1. Guided practice     | [CONCEPT@TOPIC:integration//revision-identity · Revision identity](../../../../wiki/integration.md#revision-identity)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ACT@LAB-02//EX-01//baseline   | 1. Guided practice     | [LVL@CMP:run-known-revision//identify-checkout/basic · Run a known revision (identify-checkout/basic)](../../../competencies/cmp/run-known-revision.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ACT@LAB-02//EX-01//baseline   | 1. Guided practice     | [LVL@CMP:reproduce-discrepancy//find-control/basic · Reproduce a discrepancy (find-control/basic)](../../../competencies/cmp/reproduce-discrepancy.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ACT@LAB-02//EX-02//trace      | 1. Guided practice     | [PRIN@TOPIC:database//latest-accepted-update · The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| ACT@LAB-02//EX-02//trace      | 1. Guided practice     | [LVL@CMP:explain-transformation//check-execution/basic · Explain how code transforms an input (check-execution/basic)](../../../competencies/cmp/explain-transformation.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ACT@LAB-02//EX-02//trace      | 1. Guided practice     | [LVL@CMP:reproduce-discrepancy//replay-symptom/basic · Reproduce a discrepancy (replay-symptom/basic)](../../../competencies/cmp/reproduce-discrepancy.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ACT@LAB-02//EX-02//trace      | 1. Guided practice     | [LVL@CMP:trace-behavior//compare-trace/basic · Trace system behavior (compare-trace/basic)](../../../competencies/cmp/trace-behavior.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ACT@LAB-02//EX-03//review     | 1. Guided practice     | [CONCEPT@TOPIC:integration//revision-identity · Revision identity](../../../../wiki/integration.md#revision-identity)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ACT@LAB-02//EX-03//review     | 1. Guided practice     | [CONCEPT@TOPIC:integration//protected-merge · Protected merge](../../../../wiki/integration.md#protected-merge)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-02//EX-03//review     | 1. Guided practice     | [CONCEPT@TOPIC:integration//ci-outcome · CI check outcome](../../../../wiki/integration.md#ci-outcome)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ACT@LAB-02//EX-03//review     | 1. Guided practice     | [LVL@CMP:prepare-change//review-diff/basic · Prepare a focused change for review (review-diff/basic)](../../../competencies/cmp/prepare-change.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ACT@LAB-02//EX-03//review     | 1. Guided practice     | [LVL@CMP:prepare-change//trace-approval/basic · Prepare a focused change for review (trace-approval/basic)](../../../competencies/cmp/prepare-change.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ACT@LAB-02//EX-03//review     | 1. Guided practice     | [LVL@CMP:interpret-ci-run//match-run/basic · Interpret a CI run (match-run/basic)](../../../competencies/cmp/interpret-ci-run.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ACT@LAB-02//EX-04//staging    | 1. Guided practice     | [CONCEPT@TOPIC:integration//revision-identity · Revision identity](../../../../wiki/integration.md#revision-identity)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ACT@LAB-02//EX-04//staging    | 1. Guided practice     | [LVL@CMP:verify-deployment//match-build/basic · Verify a deployed revision (match-build/basic)](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-02//EX-04//staging    | 1. Guided practice     | [LVL@CMP:verify-deployment//replay-endpoint/basic · Verify a deployed revision (replay-endpoint/basic)](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ACT@LAB-02//EX-04//staging    | 1. Guided practice     | [LVL@CMP:verify-deployment//report-findings/basic · Verify a deployed revision (report-findings/basic)](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| CHECK@LAB-02//EX-01//baseline | Demonstration (guided) | [CONCEPT@TOPIC:integration//revision-identity · Revision identity](../../../../wiki/integration.md#revision-identity)<br>[LVL@CMP:run-known-revision//identify-checkout/basic · Run a known revision (identify-checkout/basic)](../../../competencies/cmp/run-known-revision.md)<br>[LVL@CMP:reproduce-discrepancy//find-control/basic · Reproduce a discrepancy (find-control/basic)](../../../competencies/cmp/reproduce-discrepancy.md)                                                                                                                                                                                                                                                                                                                                                                |
| CHECK@LAB-02//EX-02//trace    | Demonstration (guided) | [LVL@CMP:explain-transformation//check-execution/basic · Explain how code transforms an input (check-execution/basic)](../../../competencies/cmp/explain-transformation.md)<br>[LVL@CMP:trace-behavior//compare-trace/basic · Trace system behavior (compare-trace/basic)](../../../competencies/cmp/trace-behavior.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| CHECK@LAB-02//EX-03//review   | Demonstration (guided) | [CONCEPT@TOPIC:integration//revision-identity · Revision identity](../../../../wiki/integration.md#revision-identity)<br>[CONCEPT@TOPIC:integration//protected-merge · Protected merge](../../../../wiki/integration.md#protected-merge)<br>[CONCEPT@TOPIC:integration//ci-outcome · CI check outcome](../../../../wiki/integration.md#ci-outcome)<br>[LVL@CMP:prepare-change//review-diff/basic · Prepare a focused change for review (review-diff/basic)](../../../competencies/cmp/prepare-change.md)<br>[LVL@CMP:prepare-change//trace-approval/basic · Prepare a focused change for review (trace-approval/basic)](../../../competencies/cmp/prepare-change.md)<br>[LVL@CMP:interpret-ci-run//match-run/basic · Interpret a CI run (match-run/basic)](../../../competencies/cmp/interpret-ci-run.md) |
| CHECK@LAB-02//EX-04//staging  | Demonstration (guided) | [CONCEPT@TOPIC:integration//revision-identity · Revision identity](../../../../wiki/integration.md#revision-identity)<br>[LVL@CMP:verify-deployment//match-build/basic · Verify a deployed revision (match-build/basic)](../../../competencies/cmp/verify-deployment.md)<br>[LVL@CMP:verify-deployment//replay-endpoint/basic · Verify a deployed revision (replay-endpoint/basic)](../../../competencies/cmp/verify-deployment.md)<br>[LVL@CMP:verify-deployment//report-findings/basic · Verify a deployed revision (report-findings/basic)](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                            |

## Operations and tools

Each row shows one expected path.
Students may take another path.
Results describe what to look for.
Only tools identified in the pilot or its linked instructions are named.

| Activity                    | Operations and tools                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| --------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| opening-incident            | OP@PLAN-02//ACT:opening-incident//opening-incident · Mark the parent, fault and branch tip on the incident timeline. The running process retains its start revision. (Exposure · [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| trace-link                  | OP@PLAN-02//ACT:trace-link//trace-link · Follow both labels and compare returned IDs with Ana’s latest choice. The tally keeps B while the first link leads to 18. (Exposure · [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter), [TOOL@TOPIC:browser//browser · Browser](../../../../wiki/browser.md#browser))                                                                                                                                                                                                                                                                                                                |
| prepare-change              | OP@PLAN-02//ACT:prepare-change//prepare-change · Model a blocked merge, approval and separate branch and main push logs. The approved head and merge differ and a skipped step gives no test result. (Exposure · [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:integration//github · GitHub](../../../../wiki/integration.md#github), [TOOL@TOPIC:integration//github-actions · GitHub Actions](../../../../wiki/integration.md#github-actions), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter), [TOOL@TOPIC:browser//browser · Browser](../../../../wiki/browser.md#browser))                                                                                |
| verify-deployment           | OP@PLAN-02//ACT:verify-deployment//verify-deployment · Compare the merge with each laptop response before and after VM replacement. Both links initially return 18 and only the merged process restores 17. (Exposure · [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:integration//github · GitHub](../../../../wiki/integration.md#github), [TOOL@TOPIC:integration//github-actions · GitHub Actions](../../../../wiki/integration.md#github-actions), [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter), [TOOL@TOPIC:browser//browser · Browser](../../../../wiki/browser.md#browser))               |
| compare-direct-push         | OP@PLAN-02//ACT:compare-direct-push//compare-direct-push · Compare the reviewed timeline with a direct push of the same edit. A direct push lacks peer approval and neither path proves deployment. (Guided practice · No tools)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ACT@LAB-02//EX-01//baseline | OP@LAB-02//EX-01//ACT:baseline//baseline · Identify the baseline and follow both links from the list. Two matching destinations and counts with the parent SHA. (Guided practice · [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter), [TOOL@TOPIC:browser//browser · Browser](../../../../wiki/browser.md#browser))                                                                                                                                                                                                                                                                                                            |
| ACT@LAB-02//EX-02//trace    | OP@LAB-02//EX-02//ACT:trace//trace · Trace Ana’s overwrite and compare both responses with the parent and the supplied diff. The second write keeps B but the changed link takes 17 to 18 while 18 stays correct. (Guided practice · [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter), [TOOL@TOPIC:browser//browser · Browser](../../../../wiki/browser.md#browser))                                                                                                                                                                                                                                                          |
| ACT@LAB-02//EX-03//review   | OP@LAB-02//EX-03//ACT:review//review · Apply the reverse patch, test both links, review in pairs and match each push log to its commit. Only the mapping changes, the note stays local and each push checks the tally alone. (Guided practice · [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:integration//github · GitHub](../../../../wiki/integration.md#github), [TOOL@TOPIC:integration//github-actions · GitHub Actions](../../../../wiki/integration.md#github-actions), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter), [TOOL@TOPIC:browser//browser · Browser](../../../../wiki/browser.md#browser))                                                 |
| ACT@LAB-02//EX-04//staging  | OP@LAB-02//EX-04//ACT:staging//staging · Compare the laptop responses before and after deploying the merge to the VM. The stale build sends both links to 18 and the tested merge restores 17 without changing 18. (Guided practice · [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell), [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:integration//github · GitHub](../../../../wiki/integration.md#github), [TOOL@TOPIC:integration//github-actions · GitHub Actions](../../../../wiki/integration.md#github-actions), [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter), [TOOL@TOPIC:browser//browser · Browser](../../../../wiki/browser.md#browser)) |

## Assessment coverage

These guided demonstrations carry no points.
Separate observed approval from review quality and a passing tally from the two external observations.
Record unavailable evidence explicitly.

Levels describe what the prompt can reveal.
Individual attainment depends on the response and help received.

| Check                                         | What to check                                                                                                                                                              | Guidance and limits                                                                    | Indicator levels                                                                                                                                            |
| --------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Demonstration · CHECK@LAB-02//EX-01//baseline | Match the parent SHA and show 17 returning only B and 18 returning only A.                                                                                                 | guided · A local control says nothing about staging.                                   | Can assess LVL@CMP:run-known-revision//identify-checkout/basic, LVL@CMP:reproduce-discrepancy//find-control/basic                                           |
| Demonstration · CHECK@LAB-02//EX-02//trace    | Show the 17 to 18 mapping in the fault diff, the unchanged control and the second assignment that leaves B for Ana.                                                        | guided · The check exercises one tally directly and never follows a link.              | Can assess LVL@CMP:explain-transformation//check-execution/basic, LVL@CMP:trace-behavior//compare-trace/basic                                               |
| Demonstration · CHECK@LAB-02//EX-03//review   | Exclude the note, show the link edit, target fork, approved head, reviewer and merge, then match each push SHA to its tally result.                                        | guided · Neither a passing tally nor the approval establishes either live destination. | Can assess LVL@CMP:prepare-change//review-diff/basic, LVL@CMP:prepare-change//trace-approval/basic, LVL@CMP:interpret-ci-run//match-run/basic               |
| Demonstration · CHECK@LAB-02//EX-04//staging  | Match review and main CI to the merge, contrast the stale SHA and both 18 responses with the merge SHA and distinct 17 and 18 results. Without IDs only behavior is known. | guided · Two samples cannot establish every replica, voter or later deployment.        | Can assess LVL@CMP:verify-deployment//match-build/basic, LVL@CMP:verify-deployment//replay-endpoint/basic, LVL@CMP:verify-deployment//report-findings/basic |
