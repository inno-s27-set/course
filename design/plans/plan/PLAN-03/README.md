<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-03/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-03 · Votes disappear when a container is replaced

[Week 3](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-01](../PLAN-01/README.md), [PLAN-02](../PLAN-02/README.md)

Quiz — QUIZ-03

Follow the [teaching links](#teaching-links) to see which parts of the [worked example](../../../delivery/verify-release.md#check-what-survives-container-replacement) students use.

See the [instructor guide](#instructor-guide), [operations and tools](#operations-and-tools), [weekly learning outcomes](#weekly-learning-outcomes) and [assessment coverage](#assessment-coverage).

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-03//EX-01 · 1.
  Start the recovery environment](brief.md#exlab-03ex-01), [EX@LAB-03//EX-02 · 2.
  Recover a stalled save](brief.md#exlab-03ex-02), [EX@LAB-03//EX-03 · 3.
  Compare restart and replacement](brief.md#exlab-03ex-03), [EX@LAB-03//EX-04 · 4.
  Verify the storage repair](brief.md#exlab-03ex-04)
- Software Project — Reproducible configuration

## Lecture · 90 min

> **Problem.**
> A student saves a vote.
> The team restarts the database container, then replaces it with the same configuration.
> The vote is still there after the restart.
> After replacement, a lookup for the same poll and voter returns no choice.
> The student should be able to retrieve the vote after either operation.
> A deployment can erase customer work even when every service starts.

A volume preserves PostgreSQL data across replacement but complicates clean resets.
Compare the container’s writable layer.

## Lab · 180 min

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

- 5 min — 1.
  Start the recovery environment
- 10 min — 2.
  Recover a stalled save
- 35 min — 3.
  Compare restart and replacement
- 50 min — 4.
  Verify the storage repair

**Target Bloom level** · Analyze

## Depth limit

Inspect supplied images and mounts.
Explain automatic cleanup.
Defer full manual teardown, orchestration and backup administration.

## Weekly intent and evidence

Compare the [plan](plan.ncl) with mapped opportunities.
Only exact actions and levels match.
Assumptions and checks establish no individual attainment.
Missing checks invite review only.

### Assumed on entry

Prior staging experience extends only to running a supplied command.
Manual deployment remains unverified.
Undecided — knowledge, competencies.

- `TOOL@TOPIC:shell//terminal-and-shell` · Earlier weeks — Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Practice · [W1 lab · OP@LAB-01//EX-03//ACT:capture//capture](../../../../labs/lab-01/lab/exercises/exercise-03/README.md#capture-each-run) · planned · guided · procedure · Redirect the streams and save the status before printing either file. · Model immediate status capture.<br>Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
- Background · CMP:prepare-change — Prior patch application, without evidence of independent patch design. ([design/plans/plan/PLAN-03/plan.ncl · background](../../../../design/plans/plan/PLAN-03/plan.ncl)).
  Earlier weeks — Check · [W2 quiz · CHECK@QUIZ-02//q4](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select files for a focused change · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
  No live execution.<br>Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
- Background · CMP:verify-deployment — Previous staging deployment expected.
  No individual diagnostic supplied. ([design/plans/plan/PLAN-03/plan.ncl · background, requires](../../../../design/plans/plan/PLAN-03/plan.ncl)).
  Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned

### Expected and scheduled outcomes

Predict and verify which votes persist under a changed mount configuration.
Undecided — competencies.

Introductions include demonstrations.
Incidental tool use earns no practice credit.

- **[Expected](plan.ncl)** · `PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data` · apply · No mapped introduction
  - Practice · [W3 lecture · OP@PLAN-03//ACT:predict-source//compare-lookups](../../../../lectures/lecture-03/session.ncl) · planned · guided · changed case · Ask what evidence would distinguish a disconnected volume from deletion.
  - Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Check · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//predict](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `TOOL@TOPIC:containers/storage//docker-compose` · No mapped introduction
  - Practice · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Supply a keyed lookup and uptime probe.
  - Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.
  - Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//restart-hung-app](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.
  - Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.
  - Incidental use · [W3 lab checkpoint · OP@LAB-03//EX-02//CHECK:recovery-demo//compare-services](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Check · [W3 lab checkpoint · CHECK@LAB-03//EX-02//recovery-demo](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
  - Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
  - Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
  - Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Incidental use · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Check · [W3 lab checkpoint · CHECK@LAB-03//EX-04//mount-demo](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:prepare-change` · level unknown
  - Check · [W3 quiz · CHECK@QUIZ-03//q1](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Select the smallest reviewable diff · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:interpret-ci-run` · level unknown
  - Check · [W3 quiz · CHECK@QUIZ-03//q2](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · recognize · Identify the tested revision · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:verify-deployment` · level unknown
  - Check · [W3 quiz · CHECK@QUIZ-03//q3](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Compare deployed and merged revisions · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
  - Check · [W3 quiz · CHECK@QUIZ-03//q4](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Select a check covering both deployed links · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:run-known-revision` · level unknown
  - Check · [W3 quiz · CHECK@QUIZ-03//q5](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · recognize · Identify the requested revision in a checkout log · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CONCEPT@TOPIC:containers/storage//container-writable-layer` · action unknown
  - Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
- **Unknown mapping** · `CONCEPT@TOPIC:containers/storage//named-volume` · action unknown
  - Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
- **Unknown mapping** · `PRIN@TOPIC:containers/storage//restart-preserves-writable-layer` · action unknown
  - Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
- **Unknown mapping** · `PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data` · action unknown
  - Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
- **Additional** · `CONCEPT@TOPIC:containers/storage//container-writable-layer` · explain
  - Introduction · [W3 lecture · OP@PLAN-03//ACT:layers//trace-writes](../../../../lectures/lecture-03/session.ncl) · planned · Leave the layer and volume labels visible.
    Separate container identity from process uptime.
- **Additional** · `CONCEPT@TOPIC:containers/storage//named-volume` · explain
  - Introduction · [W3 lecture · OP@PLAN-03//ACT:layers//trace-writes](../../../../lectures/lecture-03/session.ncl) · planned · Leave the layer and volume labels visible.
    Separate container identity from process uptime.
  - Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//explain-retained-state](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Check · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Additional** · `PRIN@TOPIC:containers/storage//restart-preserves-writable-layer` · apply
  - Practice · [W3 lecture · OP@PLAN-03//ACT:predict-storage//mark-surviving-records](../../../../lectures/lecture-03/session.ncl) · planned · guided · Collect individual predictions before pair discussion.
    Reveal only the container IDs first.
  - Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//predict-outcomes](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
  - Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
- **Additional** · `PRIN@TOPIC:containers/storage//restart-preserves-writable-layer` · explain
  - Practice · [W3 lecture · OP@PLAN-03//ACT:predict-storage//mark-surviving-records](../../../../lectures/lecture-03/session.ncl) · planned · guided · Collect individual predictions before pair discussion.
    Reveal only the container IDs first.
- **Additional** · `TOOL@TOPIC:networking//curl`
  - Incidental use · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply a keyed lookup and uptime probe.
  - Incidental use · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.
  - Incidental use · [W3 lab · OP@LAB-03//EX-02//ACT:recover//submit-save](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.
  - Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.
  - Incidental use · [W3 lab checkpoint · OP@LAB-03//EX-02//CHECK:recovery-demo//retry](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Check · [W3 lab checkpoint · CHECK@LAB-03//EX-02//recovery-demo](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Incidental use · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
  - Incidental use · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
  - Incidental use · [W3 lab · OP@LAB-03//EX-03//ACT:compare//run-unavailable-control](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
  - Incidental use · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Incidental use · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Incidental use · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Incidental use · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Undecided** · `LVL@CMP:recover-service//capture-baseline/basic`
  - Practice · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply a keyed lookup and uptime probe.
  - Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.
- **Undecided** · `LVL@CMP:recover-service//isolate-restart/basic`
  - Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//restart-hung-app](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.
- **Undecided** · `LVL@CMP:recover-service//verify-recovery/basic`
  - Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.
  - Check · [W3 lab checkpoint · OP@LAB-03//EX-02//CHECK:recovery-demo//compare-services](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:inspect-stored-state` · level unknown
  - Practice · [W3 lab · ACT@LAB-03//EX-03//compare](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
- **Additional** · `CONCEPT@TOPIC:containers/storage//container-writable-layer` · apply
  - Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//predict-outcomes](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
  - Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
- **Undecided** · `LVL@CMP:inspect-stored-state//compare-rows/basic`
  - Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
  - Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
  - Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
- **Additional** · `CONCEPT@TOPIC:containers/storage//named-volume` · apply
  - Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
- **Undecided** · `LVL@CMP:diagnose-discrepancy//explain-mechanism/basic`
  - Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
  - Check · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Additional** · `CONCEPT@TOPIC:containers/storage//named-volume` · recognize
  - Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
- **Additional** · `PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data` · explain
  - Check · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided

### Preparation before use

Compare the first use of each demand under the stated guidance.
Unordered uses remain separate.
Checks never supply preparation.
Unsupported means no suitable preparation or assumption is mapped.
Missing evidence leaves [preparation](../../../coverage.md#findings) unknown.

- **Unknown mapping** · `CMP:prepare-change` · level unknown — Check · [W3 quiz · CHECK@QUIZ-03//q1](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Select the smallest reviewable diff · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Check · [W2 quiz · CHECK@QUIZ-02//q4](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select files for a focused change · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
- **Unknown mapping** · `CMP:interpret-ci-run` · level unknown — Check · [W3 quiz · CHECK@QUIZ-03//q2](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · recognize · Identify the tested revision · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
- **Unsupported in mappings** · `CONCEPT@TOPIC:integration//ci-outcome` · recognize — Check · [W3 quiz · CHECK@QUIZ-03//q2](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · recognize · Identify the tested revision · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:integration//ci-outcome · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · [design/competencies/cmp/interpret-ci-run.md#L12-L18](../../../../design/competencies/cmp/interpret-ci-run.md#L12-L18)
- **Unknown mapping** · `CMP:verify-deployment` · level unknown — Check · [W3 quiz · CHECK@QUIZ-03//q3](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Compare deployed and merged revisions · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
- **Prior weeks** · `CONCEPT@TOPIC:integration//revision-identity` · apply — Check · [W3 quiz · CHECK@QUIZ-03//q3](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Compare deployed and merged revisions · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:integration//revision-identity · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · [design/competencies/cmp/verify-deployment.md#L12-L19](../../../../design/competencies/cmp/verify-deployment.md#L12-L19)
  - Earlier weeks — Introduction · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.<br>Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.<br>Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Prior weeks** · `CONCEPT@TOPIC:integration//revision-identity` · apply — Check · [W3 quiz · CHECK@QUIZ-03//q4](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Select a check covering both deployed links · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:integration//revision-identity · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · [design/competencies/cmp/verify-deployment.md#L12-L19](../../../../design/competencies/cmp/verify-deployment.md#L12-L19)
  - Earlier weeks — Introduction · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.<br>Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.<br>Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:verify-deployment` · level unknown — Check · [W3 quiz · CHECK@QUIZ-03//q4](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Select a check covering both deployed links · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
- **Unknown mapping** · `CMP:run-known-revision` · level unknown — Check · [W3 quiz · CHECK@QUIZ-03//q5](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · recognize · Identify the requested revision in a checkout log · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Check · [W2 quiz · CHECK@QUIZ-02//q1](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · recognize · Identify the requested revision in a checkout log · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Check · [W2 quiz · CHECK@QUIZ-02//q2](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select a checkout command for a supplied revision · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Check · [W2 quiz · CHECK@QUIZ-02//q5](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select evidence of a clean run at the requested revision · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.
- **Unknown order** · `CONCEPT@TOPIC:containers/storage//container-writable-layer` · explain — Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:containers/storage//container-writable-layer · explain · The restart guarantee concerns writes in the retained container layer. · [wiki/containers/storage.md#restart-preserves-writable-layer](../../../../wiki/containers/storage.md#restart-preserves-writable-layer)
  - Order unknown — Introduction · [W3 lecture · OP@PLAN-03//ACT:layers//trace-writes](../../../../lectures/lecture-03/session.ncl) · planned · Leave the layer and volume labels visible.
    Separate container identity from process uptime.
- **Earlier in week** · `CONCEPT@TOPIC:containers/storage//container-writable-layer` · explain — Practice · [W3 lecture · OP@PLAN-03//ACT:predict-storage//mark-surviving-records](../../../../lectures/lecture-03/session.ncl) · planned · guided · Collect individual predictions before pair discussion.
  Reveal only the container IDs first.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:containers/storage//container-writable-layer · explain · The restart guarantee concerns writes in the retained container layer. · [wiki/containers/storage.md#restart-preserves-writable-layer](../../../../wiki/containers/storage.md#restart-preserves-writable-layer)
  - Earlier this week — Introduction · [W3 lecture · OP@PLAN-03//ACT:layers//trace-writes](../../../../lectures/lecture-03/session.ncl) · planned · Leave the layer and volume labels visible.
    Separate container identity from process uptime.
- **Unknown mapping** · `Mount source, destination and write path` — Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · Mount source, destination and write path · explain · A repeated destination alone cannot identify the retained source.
    A named volume and a host directory are alternatives. · [wiki/containers/storage.md#replacement-reuses-mounted-data](../../../../wiki/containers/storage.md#replacement-reuses-mounted-data)
- **Unknown mapping** · `Mount source, destination and write path` — Practice · [W3 lecture · OP@PLAN-03//ACT:predict-source//compare-lookups](../../../../lectures/lecture-03/session.ncl) · planned · guided · changed case · Ask what evidence would distinguish a disconnected volume from deletion.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · Mount source, destination and write path · explain · A repeated destination alone cannot identify the retained source.
    A named volume and a host directory are alternatives. · [wiki/containers/storage.md#replacement-reuses-mounted-data](../../../../wiki/containers/storage.md#replacement-reuses-mounted-data)
- **Unknown earlier action** · `CONCEPT@TOPIC:containers/storage//container-writable-layer` · apply — Requirement · [W3 lecture · OP@PLAN-03//ACT:predict-storage//locate-writes](../../../../lectures/lecture-03/session.ncl) · planned · Collect individual predictions before pair discussion.
  Reveal only the container IDs first.
  - Action unknown — Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
- **Unknown earlier action** · `CONCEPT@TOPIC:containers/storage//named-volume` · apply — Requirement · [W3 lecture · OP@PLAN-03//ACT:predict-storage//locate-writes](../../../../lectures/lecture-03/session.ncl) · planned · Collect individual predictions before pair discussion.
  Reveal only the container IDs first.
  - Action unknown — Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
- **Unknown earlier action** · `PRIN@TOPIC:containers/storage//restart-preserves-writable-layer` · apply — Practice · [W3 lecture · OP@PLAN-03//ACT:predict-storage//mark-surviving-records](../../../../lectures/lecture-03/session.ncl) · planned · guided · Collect individual predictions before pair discussion.
  Reveal only the container IDs first.
  - Action unknown — Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
- **Unknown earlier action** · `PRIN@TOPIC:containers/storage//restart-preserves-writable-layer` · explain — Practice · [W3 lecture · OP@PLAN-03//ACT:predict-storage//mark-surviving-records](../../../../lectures/lecture-03/session.ncl) · planned · guided · Collect individual predictions before pair discussion.
  Reveal only the container IDs first.
  - Action unknown — Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
- **Unknown earlier action** · `CONCEPT@TOPIC:containers/storage//named-volume` · recognize — Requirement · [W3 lecture · OP@PLAN-03//ACT:predict-source//identify-volume](../../../../lectures/lecture-03/session.ncl) · planned · Ask what evidence would distinguish a disconnected volume from deletion.
  - Action unknown — Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
- **Unknown earlier action** · `PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data` · apply — Practice · [W3 lecture · OP@PLAN-03//ACT:predict-source//compare-lookups](../../../../lectures/lecture-03/session.ncl) · planned · guided · changed case · Ask what evidence would distinguish a disconnected volume from deletion.
  - Action unknown — Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
- **Unknown mapping** · `CONCEPT@TOPIC:containers/storage//named-volume` · action unknown — Requirement · [W3 lab · EX@LAB-03//EX-04](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · entry · planned
  - Earlier this week — Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
- **Unknown mapping** · `CMP:verify-deployment` · level unknown — Requirement · [W3 lab · EX@LAB-03//EX-04](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · entry · planned
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
  - Earlier this week — Check · [W3 quiz · CHECK@QUIZ-03//q3](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Compare deployed and merged revisions · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W3 quiz · CHECK@QUIZ-03//q4](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Select a check covering both deployed links · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown order** · `TOOL@TOPIC:containers/storage//docker-compose` — Practice · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Supply a keyed lookup and uptime probe.
  - Order unknown — Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//restart-hung-app](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Check · [W3 lab checkpoint · CHECK@LAB-03//EX-02//recovery-demo](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Check · [W3 lab checkpoint · CHECK@LAB-03//EX-04//mount-demo](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown order** · `LVL@CMP:recover-service//capture-baseline/basic` — Practice · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply a keyed lookup and uptime probe.
  - Order unknown — Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.
- **Unknown order** · `LVL@CMP:recover-service//capture-baseline/basic` — Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If the hang recurs after every restart, ask when to redeploy a corrected revision.
  A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
  Deleting volumes destroys evidence.
  - Order unknown — Practice · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply a keyed lookup and uptime probe.
- **Unknown order** · `TOOL@TOPIC:containers/storage//docker-compose` — Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
  A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
  Deleting volumes destroys evidence.
  - Order unknown — Practice · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Supply a keyed lookup and uptime probe.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Check · [W3 lab checkpoint · CHECK@LAB-03//EX-04//mount-demo](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unsupported in mappings** · `LVL@CMP:recover-service//isolate-restart/basic` — Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//restart-hung-app](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If the hang recurs after every restart, ask when to redeploy a corrected revision.
  A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
  Deleting volumes destroys evidence.
- **Unsupported in mappings** · `TOOL@TOPIC:networking//curl` — Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
  A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
  Deleting volumes destroys evidence.
- **Unsupported in mappings** · `LVL@CMP:recover-service//verify-recovery/basic` — Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If the hang recurs after every restart, ask when to redeploy a corrected revision.
  A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
  Deleting volumes destroys evidence.
- **Earlier in week** · `LVL@CMP:recover-service//verify-recovery/basic` — Check · [W3 lab checkpoint · OP@LAB-03//EX-02//CHECK:recovery-demo//compare-services](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.
- **Earlier in week** · `TOOL@TOPIC:containers/storage//docker-compose` — Check · [W3 lab checkpoint · CHECK@LAB-03//EX-02//recovery-demo](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//restart-hung-app](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.
  - Order unknown — Practice · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Supply a keyed lookup and uptime probe.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Check · [W3 lab checkpoint · CHECK@LAB-03//EX-04//mount-demo](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Earlier in week** · `TOOL@TOPIC:containers/storage//docker-compose` — Check · [W3 lab checkpoint · CHECK@LAB-03//EX-04//mount-demo](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Order unknown — Practice · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Supply a keyed lookup and uptime probe.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//restart-hung-app](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Check · [W3 lab checkpoint · CHECK@LAB-03//EX-02//recovery-demo](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
- **Earlier in week** · `TOOL@TOPIC:networking//curl` — Check · [W3 lab checkpoint · CHECK@LAB-03//EX-02//recovery-demo](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.
- **Unknown mapping** · `CMP:inspect-stored-state` · level unknown — Practice · [W3 lab · ACT@LAB-03//EX-03//compare](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount.
- **Unknown earlier action** · `CONCEPT@TOPIC:containers/storage//container-writable-layer` · apply — Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//predict-outcomes](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount.
  - Action unknown — Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
- **Earlier in week** · `PRIN@TOPIC:containers/storage//restart-preserves-writable-layer` · apply — Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//predict-outcomes](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount.
  - Earlier this week — Practice · [W3 lecture · OP@PLAN-03//ACT:predict-storage//mark-surviving-records](../../../../lectures/lecture-03/session.ncl) · planned · guided · Collect individual predictions before pair discussion.
    Reveal only the container IDs first.
- **Unknown order** · `TOOL@TOPIC:containers/storage//docker-compose` — Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount.
  - Order unknown — Practice · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Supply a keyed lookup and uptime probe.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//restart-hung-app](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Check · [W3 lab checkpoint · CHECK@LAB-03//EX-02//recovery-demo](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Check · [W3 lab checkpoint · CHECK@LAB-03//EX-04//mount-demo](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown order** · `LVL@CMP:inspect-stored-state//compare-rows/basic` — Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount.
  - Order unknown — Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
- **Unknown earlier action** · `CONCEPT@TOPIC:containers/storage//named-volume` · apply — Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount.
  - Action unknown — Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
- **Unsupported in mappings** · `LVL@CMP:diagnose-discrepancy//explain-mechanism/basic` — Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount.
  - Order unknown — Check · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Prior weeks** · `TOOL@TOPIC:integration//git` — Requirement · [W3 lab · OP@LAB-03//EX-04//ACT:repair//apply-mount-patch](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data.
  - Earlier weeks — Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/README.md#restore-the-baseline) · planned · guided · procedure · Reverse the staged patch and verify a clean checkout. · Supply the patch, review checklist and reversal commands.<br>Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.<br>Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/README.md#compare-two-commits) · planned · guided · procedure · Compare the regression with its parent and check the supplied patch in reverse. · Point to LINKS and the latest assignment.
- **Unknown order** · `TOOL@TOPIC:containers/storage//docker-compose` — Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data.
  - Order unknown — Practice · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Supply a keyed lookup and uptime probe.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//restart-hung-app](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Check · [W3 lab checkpoint · CHECK@LAB-03//EX-02//recovery-demo](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
- **Unknown earlier action** · `CONCEPT@TOPIC:containers/storage//named-volume` · recognize — Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data.
  - Action unknown — Introduction · [W3 lecture · PLAN-03/lecture](../../../../lectures/lecture-03/session.ncl) · planned
- **Earlier in week** · `CONCEPT@TOPIC:containers/storage//named-volume` · recognize — Requirement · [W3 lab · OP@LAB-03//EX-04//ACT:repair//identify-source](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data.
  - Earlier this week — Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
- **Unknown case transfer** · `TOOL@TOPIC:containers/storage//docker-compose` — Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · changed case · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data.
  - Earlier this week — Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Order unknown — Practice · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Supply a keyed lookup and uptime probe.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//restart-hung-app](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Check · [W3 lab checkpoint · CHECK@LAB-03//EX-02//recovery-demo](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
- **Earlier in week** · `PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data` · apply — Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · changed case · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data.
  - Earlier this week — Practice · [W3 lecture · OP@PLAN-03//ACT:predict-source//compare-lookups](../../../../lectures/lecture-03/session.ncl) · planned · guided · changed case · Ask what evidence would distinguish a disconnected volume from deletion.
- **Unknown order** · `LVL@CMP:inspect-stored-state//compare-rows/basic` — Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · changed case · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data.
  - Order unknown — Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
- **Unsupported in mappings** · `TOOL@TOPIC:integration//lab-script` — Requirement · [W3 lab · OP@LAB-03//EX-04//ACT:repair//deploy-patch](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data.
- **Earlier in week** · `PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data` · apply — Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data.
  - Earlier this week — Practice · [W3 lecture · OP@PLAN-03//ACT:predict-source//compare-lookups](../../../../lectures/lecture-03/session.ncl) · planned · guided · changed case · Ask what evidence would distinguish a disconnected volume from deletion.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
- **Earlier in week** · `LVL@CMP:inspect-stored-state//compare-rows/basic` — Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data.
  - Earlier this week — Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Order unknown — Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
- **Earlier in week** · `CONCEPT@TOPIC:containers/storage//named-volume` · explain — Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//explain-retained-state](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data.
  - Earlier this week — Introduction · [W3 lecture · OP@PLAN-03//ACT:layers//trace-writes](../../../../lectures/lecture-03/session.ncl) · planned · Leave the layer and volume labels visible.
    Separate container identity from process uptime.
- **Earlier in week** · `PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data` · apply — Check · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//predict](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W3 lecture · OP@PLAN-03//ACT:predict-source//compare-lookups](../../../../lectures/lecture-03/session.ncl) · planned · guided · changed case · Ask what evidence would distinguish a disconnected volume from deletion.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
- **Unsupported in mappings** · `PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data` · explain — Check · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Earlier in week** · `CONCEPT@TOPIC:containers/storage//named-volume` · explain — Check · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W3 lecture · OP@PLAN-03//ACT:layers//trace-writes](../../../../lectures/lecture-03/session.ncl) · planned · Leave the layer and volume labels visible.
    Separate container identity from process uptime.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//explain-retained-state](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
- **Unknown order** · `LVL@CMP:diagnose-discrepancy//explain-mechanism/basic` — Check · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Order unknown — Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.

## Curriculum inventory

Students have already applied a patch and deployed a revision to staging.
Disposable local Compose project and staging database.
Compose project and logs, timed curl save, keyed lookup and database uptime probe.
Git patch, staging procedure, replacement and volume controls.
Supply a keyed lookup and uptime probe.
Each student operates their own instance with wiki syntax and TA help available.

## Weekly learning outcomes

These actions come from scheduled student practice.
The levels describe the task with the available help.
See [course progression](../../../curriculum/progression.md) for introductions, prerequisites and checks.

| Performance                                                                                | Level | Support | What students practise                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ------------------------------------------------------------------------------------------ | ----- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Establish a recovery baseline](../../../competencies/cmp/recover-service.md)              | Basic | Guided  | Start the services, inspect their IDs and database uptime and look up Ada’s choice.<br>Record both container IDs and uptimes and look up Ada in poll 31.                                                                                                                                                                                                                                                                                             |
| [Limit recovery to the affected service](../../../competencies/cmp/recover-service.md)     | Basic | Guided  | Inspect the project and logs and restart only the hung application.                                                                                                                                                                                                                                                                                                                                                                                  |
| [Verify recovery and state continuity](../../../competencies/cmp/recover-service.md)       | Basic | Guided  | Retry the save, look up the original vote and compare database identity and uptime.                                                                                                                                                                                                                                                                                                                                                                  |
| [Compare stored state around an action](../../../competencies/cmp/inspect-stored-state.md) | Basic | Guided  | Restart only PostgreSQL. After readiness, compare IDs and uptimes and look up Ada in poll 31.<br>Replace only PostgreSQL. After readiness, compare IDs and uptimes and repeat the lookup.<br>Save B for Ada in poll 32 locally. Replace PostgreSQL with records, then spare, then records again. Check the mount and vote after each replacement.<br>Save B for Ada in staging poll 32 and repeat the records, spare and records replacements there. |
| [Explain the mechanism](../../../competencies/cmp/diagnose-discrepancy.md)                 | Basic | Guided  | Compare the mount destination with the data directory.                                                                                                                                                                                                                                                                                                                                                                                               |

| Knowledge                                                                                                                       | Action         | Support | What students practise                                                                                                                               |
| ------------------------------------------------------------------------------------------------------------------------------- | -------------- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| [A container keeps its writable layer across restarts](../../../../wiki/containers/storage.md#restart-preserves-writable-layer) | apply, explain | Guided  | Mark surviving records after each intervention.                                                                                                      |
| [A replacement can reuse mounted data](../../../../wiki/containers/storage.md#replacement-reuses-mounted-data)                  | apply          | Guided  | Compare the two supplied lookup results.                                                                                                             |
| [Container writable layer](../../../../wiki/containers/storage.md#container-writable-layer)                                     | apply          | Guided  | Predict the database ID and Ada’s choice after restart and replacement.                                                                              |
| [A container keeps its writable layer across restarts](../../../../wiki/containers/storage.md#restart-preserves-writable-layer) | apply          | Guided  | Predict the database ID and Ada’s choice after restart and replacement.                                                                              |
| [A container keeps its writable layer across restarts](../../../../wiki/containers/storage.md#restart-preserves-writable-layer) | apply          | Guided  | Restart only PostgreSQL. After readiness, compare IDs and uptimes and look up Ada in poll 31.                                                        |
| [Container writable layer](../../../../wiki/containers/storage.md#container-writable-layer)                                     | apply          | Guided  | Replace only PostgreSQL. After readiness, compare IDs and uptimes and repeat the lookup.                                                             |
| [Named volume](../../../../wiki/containers/storage.md#named-volume)                                                             | apply          | Guided  | Compare the mount destination with the data directory.                                                                                               |
| [Named volume](../../../../wiki/containers/storage.md#named-volume)                                                             | recognize      | Guided  | Recreate only PostgreSQL, inspect the live mount and look up Ada in poll 31 after readiness.                                                         |
| [A replacement can reuse mounted data](../../../../wiki/containers/storage.md#replacement-reuses-mounted-data)                  | apply          | Guided  | Save B for Ada in poll 32 locally. Replace PostgreSQL with records, then spare, then records again. Check the mount and vote after each replacement. |
| [A replacement can reuse mounted data](../../../../wiki/containers/storage.md#replacement-reuses-mounted-data)                  | apply          | Guided  | Save B for Ada in staging poll 32 and repeat the records, spare and records replacements there.                                                      |
| [Named volume](../../../../wiki/containers/storage.md#named-volume)                                                             | explain        | Guided  | Explain what the deployment script retains when switching labs.                                                                                      |

## Instructor guide

Lecture — Use a different project and vote from the lab.
Mark each service start time.
Lab — Start the project and verify Ada’s A in poll 31.
Record PostgreSQL uptime before intervention.
The 180-minute lab includes 100 minutes for the 4 exercises and 80 minutes for the shared routine.
Model [forced termination](https://docs.docker.com/reference/cli/docker/compose/kill/) only as an emergency fallback.
The default signal leaves no opportunity for application cleanup.

### Lecture activities · 90 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                      | Support and pilot notes                                                                                                                                                                      |
| ------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|      15 | **Staff demonstration** · isolate — Model a stalled save while the database stays healthy. Contrast stopping one service with clearing the whole project.<br>**Student decisions** · None<br>**Expected results** · A timeout alone cannot identify a failed component. A stable database ID and uninterrupted uptime help rule out a reset.                                                                                                         | Use a different project and vote from the lab. Mark each service start time.<br>**Supplied choices** · Service timeline, timeout and successful lookup                                       |
|      25 | **Staff demonstration** · layers — Draw the writable layer and a separate named volume. Trace a write inside a mount and another outside it. Compare restart with replacement.<br>After isolate<br>**Student decisions** · None<br>**Expected results** · A restart keeps both locations. Replacement discards the old layer and can reattach the volume.                                                                                            | Leave the layer and volume labels visible. Separate container identity from process uptime.<br>**Supplied choices** · Before and after diagrams with IDs, write paths and mount destinations |
|      30 | **Student practice** · predict-storage — Predict which of two records survives restart and replacement when only one write falls under the mount. Explain why both may survive restart.<br>After layers<br>**Student decisions** · Which data moves with the volume? · Can a successful restart establish durability?<br>**Expected results** · Both survive restart. Only the write under /store survives replacement with the same volume.         | Collect individual predictions before pair discussion. Reveal only the container IDs first.<br>**Supplied choices** · A write to /cache and another to /store with a volume at /store        |
|      20 | **Student practice** · predict-source — Predict the result when the destination stays fixed and the volume source changes. Compare an empty lookup with an unavailable service.<br>After predict-storage<br>**Student decisions** · Which source should be reattached? · When does a failed lookup establish absence?<br>**Expected results** · An empty replacement volume hides the old record. An access failure says nothing about its presence. | Ask what evidence would distinguish a disconnected volume from deletion.<br>**Supplied choices** · Two volume IDs and three possible lookup outcomes                                         |

### 1. Start the recovery environment · 5 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                        | Support and pilot notes                                                                             |
| ------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------- |
|       5 | **Student practice** · [EX@LAB-03//EX-01 · 1. Start the recovery environment](brief.md#exlab-03ex-01) · ACT@LAB-03//EX-01//baseline — Start the project and verify Ada’s A in poll 31.<br>**Student decisions** · Which identifiers distinguish the two services?<br>**Expected results** · Both service IDs, database uptime and the original choice. | Supply a keyed lookup and uptime probe.<br>**Supplied choices** · Seeded Compose project and probes |

**Exercise checkpoint**

Incomplete checkpoint.
This draft has no questions yet.

### 2. Recover a stalled save · 10 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Support and pilot notes                                                                                                                                                                                                                                                                                                                              |
| ------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|      10 | **Student practice** · [EX@LAB-03//EX-02 · 2. Recover a stalled save](brief.md#exlab-03ex-02) · ACT@LAB-03//EX-02//recover — Record both IDs, uptimes and Ada’s vote before reproducing the timeout. Identify the project and service with `docker compose ps` and inspect recent service logs. Stop and start only the application normally. Retry the supplied curl save and verify the original record and database uptime.<br>**Student decisions** · Which service needs restarting? · What would rule out a database reset?<br>**Expected results** · The retry saves a second vote. The original vote, database ID and uninterrupted database uptime establish continuity. | If the hang recurs after every restart, ask when to redeploy a corrected revision. A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place. Deleting volumes destroys evidence.<br>**Supplied choices** · Compose project and logs, timed curl save, keyed lookup and database uptime probe |

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. What changed after the retry, and how can you tell whether the database kept running and retained the original vote?

**Question 1**

**Demonstration** · CHECK@LAB-03//EX-02//recovery-demo · Guidance · guided

**Expected outcome**

Show the retry and its response, identify the running services and compare database uptime and the original record.

**TA instructions**

Use the supplied probes.

**Hint on request**

Compare the service uptimes and the saved vote before and after the retry.

**Limitations**

A successful save alone cannot establish continuity.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. Retry Bo’s save and read back both choices in poll 31.
   The retry succeeds and the records show B for Bo and A for Ada.
2. Compare the running services, container IDs and uptimes with the baseline.
   Only the application uptime resets, while the same database continues serving Ada’s original vote. · LVL@CMP:recover-service//verify-recovery/basic

### 3. Compare restart and replacement · 35 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Support and pilot notes                                                                                                                                                                                                     |
| ------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|      35 | **Student practice** · [EX@LAB-03//EX-03 · 3. Compare restart and replacement](brief.md#exlab-03ex-03) · ACT@LAB-03//EX-03//compare — Predict what survives each test. Restart the database, then replace it. Compare IDs and look up the same vote after each step. Inspect the mounts and trace the write to `/data` outside the mount at `/backup`. Compare the successful empty result with the supplied failed lookup.<br>**Student decisions** · Which ID must change? · Does the mount cover the write? · Did a lookup succeed with no record or fail to reach storage?<br>**Expected results** · Restart preserves the vote. Replacement changes the database ID and loses the vote outside the mount. Failed access cannot establish absence. | Supply the replacement command. Ask why a successful restart test concealed the missing mount.<br>**Supplied choices** · Keyed lookup, restart and replacement commands, effective data directory and failed-access control |

**Exercise checkpoint**

Incomplete checkpoint.
This draft has no questions yet.

### 4. Verify the storage repair · 50 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Support and pilot notes                                                                                                                                                                                                            |
| ------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|      50 | **Student practice** · [EX@LAB-03//EX-04 · 4. Verify the storage repair](brief.md#exlab-03ex-04) · ACT@LAB-03//EX-04//repair — Apply the supplied patch mounting `records` at `/data` and check the Git diff. Recreate only PostgreSQL, verify the mount and confirm the old vote is still absent. Save a fresh vote locally, replace only the database and verify the same record and volume. Predict the result with an empty volume, change the source and reattach the first one. Use `./lab deploy`, verify the patched staging revision and repeat both tests with a fresh staging vote. Explain what automatic cleanup retains.<br>**Student decisions** · Which fresh vote would test the repair? · Would a new volume at the same destination show that vote?<br>**Expected results** · In each environment the fresh vote follows the original source across replacement. A different empty source hides it. Reattaching the first volume reveals it again. | Provide the staging procedure. Compare mount source and destination before and after replacement. The patch cannot restore discarded data.<br>**Supplied choices** · Git patch, staging procedure, replacement and volume controls |

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. Which votes would you expect with a different empty volume at `/data`, and how would you check your prediction?

**Question 1**

**Demonstration** · CHECK@LAB-03//EX-04//mount-demo · Guidance · guided

**Expected outcome**

Given a replacement using a different empty volume at `/data`, predict which vote remains visible.
Inspect the mount and explain the result using its source and destination.

**TA instructions**

Supply the inspection command and record the prediction before hints.

**Hint on request**

Compare the source and destination of each mount before looking up the vote.

**Limitations**

A supplied inspection command cannot establish independent probe selection.
An absent vote cannot establish deletion of the original volume.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. Predict the lookup after replacing the database with a different empty volume at /data.
   Neither the discarded vote nor the fresh vote on the original volume is visible. · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data (apply)
2. Compare the live mount source and destination with the previous mount and look up the vote.
   The new source backs the same data directory, so the lookup cannot see the vote on the original volume. · CONCEPT@TOPIC:containers/storage//named-volume (explain) · PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data (explain) · LVL@CMP:diagnose-discrepancy//explain-mechanism/basic

## Teaching links

Demonstrations show what a prompt asks for.
Actual performance and help received can vary.
Unlisted items have unknown coverage.

| Source                             | Role                    | Item                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ---------------------------------- | ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Lecture                            | Exposure                | [CONCEPT@TOPIC:containers/storage//container-writable-layer · Container writable layer](../../../../wiki/containers/storage.md#container-writable-layer)<br>[CONCEPT@TOPIC:containers/storage//named-volume · Named volume](../../../../wiki/containers/storage.md#named-volume)<br>[PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · A container keeps its writable layer across restarts](../../../../wiki/containers/storage.md#restart-preserves-writable-layer)<br>[PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · A replacement can reuse mounted data](../../../../wiki/containers/storage.md#replacement-reuses-mounted-data) |
| layers                             | 1. Exposure             | [CONCEPT@TOPIC:containers/storage//container-writable-layer · Container writable layer](../../../../wiki/containers/storage.md#container-writable-layer)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| layers                             | 1. Exposure             | [CONCEPT@TOPIC:containers/storage//named-volume · Named volume](../../../../wiki/containers/storage.md#named-volume)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| predict-storage                    | 1. Assumed prerequisite | [CONCEPT@TOPIC:containers/storage//container-writable-layer · Container writable layer](../../../../wiki/containers/storage.md#container-writable-layer)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| predict-storage                    | 1. Assumed prerequisite | [CONCEPT@TOPIC:containers/storage//named-volume · Named volume](../../../../wiki/containers/storage.md#named-volume)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| predict-storage                    | 2. Guided practice      | [PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · A container keeps its writable layer across restarts](../../../../wiki/containers/storage.md#restart-preserves-writable-layer)                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| predict-source                     | 1. Assumed prerequisite | [CONCEPT@TOPIC:containers/storage//named-volume · Named volume](../../../../wiki/containers/storage.md#named-volume)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| predict-source                     | 2. Guided practice      | [PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · A replacement can reuse mounted data](../../../../wiki/containers/storage.md#replacement-reuses-mounted-data)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| ACT@LAB-03//EX-01//baseline        | 1. Guided practice      | [LVL@CMP:recover-service//capture-baseline/basic · Recover one service without losing state (capture-baseline/basic)](../../../competencies/cmp/recover-service.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ACT@LAB-03//EX-02//recover         | 1. Guided practice      | [LVL@CMP:recover-service//capture-baseline/basic · Recover one service without losing state (capture-baseline/basic)](../../../competencies/cmp/recover-service.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ACT@LAB-03//EX-02//recover         | 3. Guided practice      | [LVL@CMP:recover-service//isolate-restart/basic · Recover one service without losing state (isolate-restart/basic)](../../../competencies/cmp/recover-service.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ACT@LAB-03//EX-02//recover         | 4. Guided practice      | [LVL@CMP:recover-service//verify-recovery/basic · Recover one service without losing state (verify-recovery/basic)](../../../competencies/cmp/recover-service.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ACT@LAB-03//EX-03//compare         | Guided practice         | [CMP:inspect-stored-state · Inspect stored state for a specific case](../../../competencies/cmp/inspect-stored-state.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ACT@LAB-03//EX-03//compare         | 1. Guided practice      | [CONCEPT@TOPIC:containers/storage//container-writable-layer · Container writable layer](../../../../wiki/containers/storage.md#container-writable-layer)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ACT@LAB-03//EX-03//compare         | 1. Guided practice      | [PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · A container keeps its writable layer across restarts](../../../../wiki/containers/storage.md#restart-preserves-writable-layer)                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ACT@LAB-03//EX-03//compare         | 2. Guided practice      | [PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · A container keeps its writable layer across restarts](../../../../wiki/containers/storage.md#restart-preserves-writable-layer)                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ACT@LAB-03//EX-03//compare         | 2. Guided practice      | [LVL@CMP:inspect-stored-state//compare-rows/basic · Inspect stored state for a specific case (compare-rows/basic)](../../../competencies/cmp/inspect-stored-state.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ACT@LAB-03//EX-03//compare         | 3. Guided practice      | [CONCEPT@TOPIC:containers/storage//container-writable-layer · Container writable layer](../../../../wiki/containers/storage.md#container-writable-layer)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ACT@LAB-03//EX-03//compare         | 3. Guided practice      | [LVL@CMP:inspect-stored-state//compare-rows/basic · Inspect stored state for a specific case (compare-rows/basic)](../../../competencies/cmp/inspect-stored-state.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ACT@LAB-03//EX-03//compare         | 5. Guided practice      | [CONCEPT@TOPIC:containers/storage//named-volume · Named volume](../../../../wiki/containers/storage.md#named-volume)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ACT@LAB-03//EX-03//compare         | 5. Guided practice      | [LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · Diagnose the cause of a discrepancy (explain-mechanism/basic)](../../../competencies/cmp/diagnose-discrepancy.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ACT@LAB-03//EX-04//repair          | 2. Guided practice      | [CONCEPT@TOPIC:containers/storage//named-volume · Named volume](../../../../wiki/containers/storage.md#named-volume)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ACT@LAB-03//EX-04//repair          | 3. Assumed prerequisite | [CONCEPT@TOPIC:containers/storage//named-volume · Named volume](../../../../wiki/containers/storage.md#named-volume)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ACT@LAB-03//EX-04//repair          | 4. Guided practice      | [PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · A replacement can reuse mounted data](../../../../wiki/containers/storage.md#replacement-reuses-mounted-data)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| ACT@LAB-03//EX-04//repair          | 4. Guided practice      | [LVL@CMP:inspect-stored-state//compare-rows/basic · Inspect stored state for a specific case (compare-rows/basic)](../../../competencies/cmp/inspect-stored-state.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ACT@LAB-03//EX-04//repair          | 6. Guided practice      | [PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · A replacement can reuse mounted data](../../../../wiki/containers/storage.md#replacement-reuses-mounted-data)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| ACT@LAB-03//EX-04//repair          | 6. Guided practice      | [LVL@CMP:inspect-stored-state//compare-rows/basic · Inspect stored state for a specific case (compare-rows/basic)](../../../competencies/cmp/inspect-stored-state.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ACT@LAB-03//EX-04//repair          | 7. Guided practice      | [CONCEPT@TOPIC:containers/storage//named-volume · Named volume](../../../../wiki/containers/storage.md#named-volume)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| CHECK@LAB-03//EX-02//recovery-demo | Demonstration (guided)  | [LVL@CMP:recover-service//verify-recovery/basic · Recover one service without losing state (verify-recovery/basic)](../../../competencies/cmp/recover-service.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| CHECK@LAB-03//EX-04//mount-demo    | Demonstration (guided)  | [PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · A replacement can reuse mounted data](../../../../wiki/containers/storage.md#replacement-reuses-mounted-data)<br>[CONCEPT@TOPIC:containers/storage//named-volume · Named volume](../../../../wiki/containers/storage.md#named-volume)<br>[LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · Diagnose the cause of a discrepancy (explain-mechanism/basic)](../../../competencies/cmp/diagnose-discrepancy.md)                                                                                                                                                                                    |

## Operations and tools

Each row shows one expected path.
Students may take another path.
Results describe what to look for.
Only tools identified in the pilot or its linked instructions are named.

| Activity                    | Operations and tools                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| isolate                     | OP@PLAN-03//ACT:isolate//mark-stalled-service · Mark the stalled service on the timeline. The database continues running. (Exposure · No tools)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| layers                      | OP@PLAN-03//ACT:layers//trace-writes · Trace both writes on the diagram. Only the mounted write reaches the volume. (Exposure · No tools)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| predict-storage             | OP@PLAN-03//ACT:predict-storage//locate-writes · Locate each write on the storage diagram. Each write belongs to the writable layer or the named volume. (Assumed prerequisite · No tools)<br>OP@PLAN-03//ACT:predict-storage//mark-surviving-records · Mark surviving records after each intervention. Both survive restart. Only mounted data survives replacement. (Guided practice · No tools)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| predict-source              | OP@PLAN-03//ACT:predict-source//identify-volume · Identify the named volume in the two configurations. The volume source can be compared across replacements. (Assumed prerequisite · No tools)<br>OP@PLAN-03//ACT:predict-source//compare-lookups · Compare the two supplied lookup results. An empty volume gives a successful empty result. An unreachable service gives no answer. (Guided practice · No tools)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ACT@LAB-03//EX-01//baseline | OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup · Start the services, inspect their IDs and database uptime and look up Ada’s choice. The database is running and poll 31 returns A for Ada. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl), [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-03//EX-02//recover  | OP@LAB-03//EX-02//ACT:recover//record-baseline · Record both container IDs and uptimes and look up Ada in poll 31. Ada has A and both services have a baseline for comparison. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl), [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose))<br>OP@LAB-03//EX-02//ACT:recover//submit-save · Submit the prepared save for Bo. The request times out. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl))<br>OP@LAB-03//EX-02//ACT:recover//restart-hung-app · Inspect the project and logs and restart only the hung application. The application uptime resets while the database keeps running. (Guided practice · [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose))<br>OP@LAB-03//EX-02//ACT:recover//retry-and-verify · Retry the save, look up the original vote and compare database identity and uptime. Bo’s B and Ada’s A are present. The same database has run continuously. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl), [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-03//EX-03//compare  | OP@LAB-03//EX-03//ACT:compare//predict-outcomes · Predict the database ID and Ada’s choice after restart and replacement. Restart keeps the ID and vote. Replacement changes the ID and loses any vote stored only in the writable layer. (Guided practice · No tools)<br>OP@LAB-03//EX-03//ACT:compare//restart-postgresql · Restart only PostgreSQL. After readiness, compare IDs and uptimes and look up Ada in poll 31. Only database uptime resets. Both IDs and Ada’s A remain unchanged. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl), [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose))<br>OP@LAB-03//EX-03//ACT:compare//replace-postgresql · Replace only PostgreSQL. After readiness, compare IDs and uptimes and repeat the lookup. Only the database ID changes and its uptime resets. The lookup succeeds with no vote. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl), [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose))<br>OP@LAB-03//EX-03//ACT:compare//run-unavailable-control · Run the unavailable-storage control for the same key and compare the two lookup statuses. The control fails. Only the successful lookup establishes absence. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl))<br>OP@LAB-03//EX-03//ACT:compare//compare-mount · Compare the mount destination with the data directory. The volume covers /backup while writes go to /data. (Guided practice · [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ACT@LAB-03//EX-04//repair   | OP@LAB-03//EX-04//ACT:repair//apply-mount-patch · Apply the supplied mount patch and inspect the diff. The diff changes the records destination from /backup to /data. (Assumed prerequisite · [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git))<br>OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · Recreate only PostgreSQL, inspect the live mount and look up Ada in poll 31 after readiness. The records volume covers /data. The discarded vote is still absent. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl), [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose))<br>OP@LAB-03//EX-04//ACT:repair//identify-source · Identify the named volume attached at /data. The source distinguishes records from spare. (Assumed prerequisite · No tools)<br>OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · Save B for Ada in poll 32 locally. Replace PostgreSQL with records, then spare, then records again. Check the mount and vote after each replacement. The lookups return B, no vote, then B. Only the database ID changes and its uptime resets each time. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl), [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose))<br>OP@LAB-03//EX-04//ACT:repair//deploy-patch · Deploy the patched revision and verify its identity. The staging revision matches the patch. (Assumed prerequisite · [TOOL@TOPIC:integration//lab-script · Course script (./lab)](../../../../wiki/integration.md#lab-script))<br>OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · Save B for Ada in staging poll 32 and repeat the records, spare and records replacements there. The independent staging lookups also return B, no vote, then B. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl), [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose))<br>OP@LAB-03//EX-04//ACT:repair//explain-retained-state · Explain what the deployment script retains when switching labs. Without confirmation of the previous grade, the stopped project and its data remain. After confirmation, obsolete project volumes can be removed. (Guided practice · No tools) |

## Assessment coverage

These proposed prompts fit the [sampled practical checks](../../../assessment/assessment.md#frequency).
Record the prediction before hints and note who chose the probe.
A supplied command leaves independent probe selection untested.
Neither prompt adds points or an individual passing requirement.

Levels describe what the prompt can reveal.
Individual attainment depends on the response and help received.

| Check                                              | What to check                                                                                                                                                                 | Guidance and limits                                                                                                                                   | Indicator levels                                                 |
| -------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| Demonstration · CHECK@LAB-03//EX-02//recovery-demo | Show the retry and its response, identify the running services and compare database uptime and the original record.                                                           | guided · A successful save alone cannot establish continuity.                                                                                         | Can assess LVL@CMP:recover-service//verify-recovery/basic        |
| Demonstration · CHECK@LAB-03//EX-04//mount-demo    | Given a replacement using a different empty volume at `/data`, predict which vote remains visible. Inspect the mount and explain the result using its source and destination. | guided · A supplied inspection command cannot establish independent probe selection. An absent vote cannot establish deletion of the original volume. | Can assess LVL@CMP:diagnose-discrepancy//explain-mechanism/basic |
