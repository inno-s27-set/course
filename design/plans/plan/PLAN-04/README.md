<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-04/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-04 · Week 4

[Week 4](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-02](../PLAN-02/README.md), [PLAN-03](../PLAN-03/README.md)

Quiz — QUIZ-04

Use the [Networking example](../../../delivery/verify-release.md#locate-a-failed-connection-from-the-laptop) to separate the client location from the destination address.

See the [instructor guide](#instructor-guide), [operations and tools](#operations-and-tools), [weekly learning outcomes](#weekly-learning-outcomes) and [assessment coverage](#assessment-coverage).

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-04//EX-01 · 1.
  Verify the running build](brief.md#exlab-04ex-01), [EX@LAB-04//EX-02 · 2.
  Trace the unreachable request](brief.md#exlab-04ex-02), [EX@LAB-04//EX-03 · 3.
  Retest the route](brief.md#exlab-04ex-03)

## Lecture · 90 min

> **Problem.**
> A developer tests the staging API on the VM.
> A teammate tries it from a laptop on the lab network.
> The API answers on VM loopback.
> The laptop cannot connect at the assigned VM address and port.
> Both hosts should reach the API while the administrative viewer stays private.
> The team needs to let a customer try the release without exposing administrative data.

Building from source makes the checkout visible but takes time and can diverge from CI.
Compare pulling a pinned image.
Trace a laptop request through a published VM port to Caddy and the application.
Predict which destinations a loopback-only mapping accepts.
Introduce the exam format.

## Lab · 180 min

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

- 35 min — 1.
  Verify the running build
- 35 min — 2.
  Trace the unreachable request
- 30 min — 3.
  Retest the route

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
- Background · CMP:verify-deployment — Prior staging use and patch application expected.
  No individual verification supplied. ([design/plans/plan/PLAN-04/plan.ncl · inputs.assumed.background](../../../../design/plans/plan/PLAN-04/plan.ncl)).
  Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W3 quiz · OP@QUIZ-03//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Compare deployed and merged revisions · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.<br>Check · [W3 quiz · OP@QUIZ-03//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Select a check covering both deployed links · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
- Background · TOOL@TOPIC:containers/storage//docker-compose — Inspect a running container before interpreting its publication. ([labs/lab-04/lab/exercises/exercise-02/exercise.ncl · Assume](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl)).
  Earlier weeks — Practice · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Supply a keyed lookup and uptime probe.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
  A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
  Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//restart-hung-app](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
  A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
  Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
  A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
  Deleting volumes destroys evidence.<br>Check · [W3 lab checkpoint · OP@LAB-03//EX-02//CHECK:recovery-demo//compare-services](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · changed case · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data.<br>Check · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided

### Expected and scheduled outcomes

Match the staging checkout to the intended revision and explain which path each probe tests.
Use the assigned IP and port.
Defer DNS administration, TLS provisioning and production operations.

Introductions include demonstrations.
Incidental tool use earns no practice credit.

- **[Expected](plan.ncl)** · `PRIN@TOPIC:networking//loopback-only-publication` · apply · No mapped introduction
  - Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
  - Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//repeat-requests](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Repeat the supplied probes after redeployment and verify the known poll ID.
  - Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//diagnose](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **[Expected](plan.ncl)** · `LVL@CMP:run-known-revision//identify-checkout/basic` · No mapped introduction or practice or check
- **[Expected](plan.ncl)** · `TOOL@TOPIC:ssh//ssh` · No mapped introduction or check
  - Practice · [W4 lab · OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Run the identity probe on the VM so it works before the repair.
    Missing build metadata blocks verification.
    A checkout alone cannot identify the running build.
  - Incidental use · [W4 lab · OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Run the identity probe on the VM so it works before the repair.
    Missing build metadata blocks verification.
    A checkout alone cannot identify the running build.
  - Incidental use · [W4 lab checkpoint · OP@LAB-04//EX-01//CHECK:build-demo//identify-host](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Incidental use · [W4 lab checkpoint · OP@LAB-04//EX-01//CHECK:build-demo//probe-build](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//check-viewer-binding](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
  - Incidental use · [W4 lab · OP@LAB-04//EX-03//ACT:retest//advance-checkout](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
  - Incidental use · [W4 lab · OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
  - Incidental use · [W4 lab · OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
  - Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//recheck-publication](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
- **Unknown mapping** · `CMP:recover-service` · level unknown
  - Check · [W4 quiz · OP@QUIZ-04//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Predict survival after container replacement · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
  - Check · [W4 quiz · OP@QUIZ-04//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Select recovery preserving the volume · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:inspect-stored-state` · level unknown
  - Check · [W4 quiz · OP@QUIZ-04//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Select a query separating missing data from display failure · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:diagnose-discrepancy` · level unknown
  - Check · [W4 quiz · OP@QUIZ-04//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Infer the responsible mount · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:prepare-change` · level unknown
  - Check · [W4 quiz · OP@QUIZ-04//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Select the smallest reviewable diff · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CONCEPT@TOPIC:networking//loopback-address` · action unknown
  - Introduction · [W4 lecture · PLAN-04/lecture](../../../../lectures/lecture-04/session.ncl) · planned
  - Practice · [W4 lab · ACT@LAB-04//EX-02//probe](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Unknown mapping** · `CONCEPT@TOPIC:networking//published-port` · action unknown
  - Introduction · [W4 lecture · PLAN-04/lecture](../../../../lectures/lecture-04/session.ncl) · planned
- **Unknown mapping** · `PRIN@TOPIC:networking//loopback-only-publication` · action unknown
  - Introduction · [W4 lecture · PLAN-04/lecture](../../../../lectures/lecture-04/session.ncl) · planned
- **Incidental only** · `TOOL@TOPIC:integration//git`
  - Incidental use · [W4 lab · OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Run the identity probe on the VM so it works before the repair.
    Missing build metadata blocks verification.
    A checkout alone cannot identify the running build.
  - Incidental use · [W4 lab checkpoint · OP@LAB-04//EX-01//CHECK:build-demo//identify-host](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided
- **Incidental only** · `TOOL@TOPIC:networking//curl`
  - Incidental use · [W4 lab · OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Run the identity probe on the VM so it works before the repair.
    Missing build metadata blocks verification.
    A checkout alone cannot identify the running build.
  - Incidental use · [W4 lab checkpoint · OP@LAB-04//EX-01//CHECK:build-demo//probe-build](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Incidental use · [W4 lab · OP@LAB-04//EX-02//ACT:probe//request-loopback](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Supply the host-labelled curl command and expected poll ID.
  - Incidental use · [W4 lab · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
  - Incidental use · [W4 lab · OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
  - Incidental use · [W4 lab · OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
  - Incidental use · [W4 lab · OP@LAB-04//EX-03//ACT:retest//repeat-requests](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Repeat the supplied probes after redeployment and verify the known poll ID.
  - Incidental use · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//verify-route](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Additional** · `LVL@CMP:verify-deployment//match-build/basic`
  - Practice · [W4 lab · OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Run the identity probe on the VM so it works before the repair.
    Missing build metadata blocks verification.
    A checkout alone cannot identify the running build.
  - Check · [W4 lab checkpoint · OP@LAB-04//EX-01//CHECK:build-demo//probe-build](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
- **Unknown mapping** · `CMP:run-known-revision` · level unknown
  - Check · [W4 lab checkpoint · OP@LAB-04//EX-01//CHECK:build-demo//identify-host](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided
- **Additional** · `TOOL@TOPIC:observability//openobserve`
  - Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//check-viewer-binding](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
  - Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//match-control-event](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
  - Incidental use · [W4 lab · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
  - Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//match-events](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
  - Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//recheck-publication](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
  - Incidental use · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//match-event](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Additional** · `LVL@CMP:trace-behavior//match-events/basic`
  - Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//match-control-event](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
  - Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//match-events](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
  - Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//match-event](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Additional** · `LVL@CMP:localize-reachability-failure//compare-probes/basic`
  - Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
  - Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//repeat-requests](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Repeat the supplied probes after redeployment and verify the known poll ID.
  - Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//diagnose](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Additional** · `LVL@CMP:trace-behavior//compare-trace/basic`
  - Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Additional** · `CONCEPT@TOPIC:networking//published-port` · explain
  - Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//explain-destinations](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
  - Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//explain-results](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Additional** · `PRIN@TOPIC:networking//loopback-only-publication` · explain
  - Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//explain-destinations](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
  - Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//explain-results](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Additional** · `LVL@CMP:localize-reachability-failure//bound-failure/basic`
  - Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//explain-destinations](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Additional** · `CONCEPT@TOPIC:networking//loopback-address` · recognize
  - Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//explain-results](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:localize-reachability-failure` · level unknown
  - Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//verify-route](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Incidental only** · `TOOL@TOPIC:containers/storage//docker-compose`
  - Incidental use · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//verify-route](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided

### Preparation before use

Compare the first use of each demand under the stated guidance.
Unordered uses remain separate.
Checks never supply preparation.
Unsupported means no suitable preparation or assumption is mapped.
Missing evidence leaves [preparation](../../../coverage.md#findings) unknown.

- **Unknown mapping** · `CMP:recover-service` · level unknown — Check · [W4 quiz · OP@QUIZ-04//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Predict survival after container replacement · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W3 lecture · OP@PLAN-03//ACT:isolate//mark-stalled-service](../../../../lectures/lecture-03/session.ncl) · planned · Use a different project and vote from the lab.
    Mark each service start time.<br>Check · [W3 lab checkpoint · OP@LAB-03//EX-02//CHECK:recovery-demo//retry](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:inspect-stored-state` · level unknown — Check · [W4 quiz · OP@QUIZ-04//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Select a query separating missing data from display failure · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Practice · [W3 lab · ACT@LAB-03//EX-03//compare](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.
- **Unknown mapping** · `CMP:diagnose-discrepancy` · level unknown — Check · [W4 quiz · OP@QUIZ-04//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Infer the responsible mount · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
- **Unknown mapping** · `CMP:trace-behavior` · level unknown — Check · [W4 quiz · OP@QUIZ-04//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Infer the responsible mount · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · [design/competencies/cmp/diagnose-discrepancy.md#L12-L18](../../../../design/competencies/cmp/diagnose-discrepancy.md#L12-L18)
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
- **Unknown mapping** · `CMP:recover-service` · level unknown — Check · [W4 quiz · OP@QUIZ-04//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Select recovery preserving the volume · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W3 lecture · OP@PLAN-03//ACT:isolate//mark-stalled-service](../../../../lectures/lecture-03/session.ncl) · planned · Use a different project and vote from the lab.
    Mark each service start time.<br>Check · [W3 lab checkpoint · OP@LAB-03//EX-02//CHECK:recovery-demo//retry](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:prepare-change` · level unknown — Check · [W4 quiz · OP@QUIZ-04//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Select the smallest reviewable diff · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Check · [W2 quiz · OP@QUIZ-02//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select files for a focused change · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W3 quiz · OP@QUIZ-03//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Select the smallest reviewable diff · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown earlier action** · `CONCEPT@TOPIC:networking//loopback-address` · explain — Introduction · [W4 lecture · PLAN-04/lecture](../../../../lectures/lecture-04/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:networking//loopback-address · explain · Whether the destination is local depends on where the client runs. · [wiki/networking.md#loopback-only-publication](../../../../wiki/networking.md#loopback-only-publication)
  - Action unknown — Introduction · [W4 lecture · PLAN-04/lecture](../../../../lectures/lecture-04/session.ncl) · planned
- **Unknown earlier action** · `CONCEPT@TOPIC:networking//published-port` · explain — Introduction · [W4 lecture · PLAN-04/lecture](../../../../lectures/lecture-04/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:networking//published-port · explain · The host address of the publication determines which direct requests can use it. · [wiki/networking.md#loopback-only-publication](../../../../wiki/networking.md#loopback-only-publication)
  - Action unknown — Introduction · [W4 lecture · PLAN-04/lecture](../../../../lectures/lecture-04/session.ncl) · planned
- **Unknown mapping** · `CONCEPT@TOPIC:networking//loopback-address` · action unknown — Requirement · [W4 lab · EX@LAB-04//EX-02](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · entry · planned
  - Earlier this week — Introduction · [W4 lecture · PLAN-04/lecture](../../../../lectures/lecture-04/session.ncl) · planned
- **Unknown mapping** · `CMP:verify-deployment` · level unknown — Requirement · [W4 lab · EX@LAB-04//EX-03](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · entry · planned
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W3 quiz · OP@QUIZ-03//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Compare deployed and merged revisions · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W3 quiz · OP@QUIZ-03//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Select a check covering both deployed links · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Prior weeks** · `CONCEPT@TOPIC:integration//revision-identity` · apply — Requirement · [W4 lab · EX@LAB-04//EX-03](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · entry · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:integration//revision-identity · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · [design/competencies/cmp/verify-deployment.md#L12-L19](../../../../design/competencies/cmp/verify-deployment.md#L12-L19)
  - Earlier weeks — Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Model one evidence row.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the diff checklist and mark the checkout step.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown mapping** · `CONCEPT@TOPIC:networking//published-port` · action unknown — Requirement · [W4 lab · EX@LAB-04//EX-03](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · entry · planned
  - Earlier this week — Introduction · [W4 lecture · PLAN-04/lecture](../../../../lectures/lecture-04/session.ncl) · planned
- **Prior weeks** · `TOOL@TOPIC:ssh//ssh` — Practice · [W4 lab · OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Run the identity probe on the VM so it works before the repair.
  Missing build metadata blocks verification.
  A checkout alone cannot identify the running build.
  - Earlier weeks — Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//check-viewer-binding](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.<br>Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//recheck-publication](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
- **Prior weeks** · `LVL@CMP:verify-deployment//match-build/basic` — Practice · [W4 lab · OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Run the identity probe on the VM so it works before the repair.
  Missing build metadata blocks verification.
  A checkout alone cannot identify the running build.
  - Earlier weeks — Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
- **Prior weeks** · `LVL@CMP:verify-deployment//match-build/basic` — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
  The results alone cannot identify a particular firewall or VPN fault.
  - Earlier weeks — Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Run the identity probe on the VM so it works before the repair.
    Missing build metadata blocks verification.
    A checkout alone cannot identify the running build.<br>Check · [W4 lab checkpoint · OP@LAB-04//EX-01//CHECK:build-demo//probe-build](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:run-known-revision` · level unknown — Check · [W4 lab checkpoint · OP@LAB-04//EX-01//CHECK:build-demo//identify-host](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Earlier weeks — Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Check · [W2 quiz · OP@QUIZ-02//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · recognize · Identify the requested revision in a checkout log · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Check · [W2 quiz · OP@QUIZ-02//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select a checkout command for a supplied revision · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Check · [W2 quiz · OP@QUIZ-02//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select evidence of a clean run at the requested revision · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Check · [W3 quiz · OP@QUIZ-03//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · recognize · Identify the requested revision in a checkout log · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Earlier in week** · `LVL@CMP:verify-deployment//match-build/basic` — Check · [W4 lab checkpoint · OP@LAB-04//EX-01//CHECK:build-demo//probe-build](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Earlier weeks — Introduction · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Supply the VM route, restart commands and evidence columns.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W4 lab · OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Run the identity probe on the VM so it works before the repair.
    Missing build metadata blocks verification.
    A checkout alone cannot identify the running build.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
- **Unknown mapping** · `CONCEPT@TOPIC:networking//loopback-address` · action unknown — Practice · [W4 lab · ACT@LAB-04//EX-02//probe](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence.
  - Earlier this week — Introduction · [W4 lecture · PLAN-04/lecture](../../../../lectures/lecture-04/session.ncl) · planned
- **Prior weeks** · `TOOL@TOPIC:ssh//ssh` — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//check-viewer-binding](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence.
  - Earlier weeks — Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Run the identity probe on the VM so it works before the repair.
    Missing build metadata blocks verification.
    A checkout alone cannot identify the running build.<br>Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//recheck-publication](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
- **Unknown order** · `TOOL@TOPIC:observability//openobserve` — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//check-viewer-binding](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//match-events](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.<br>Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//recheck-publication](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
- **Unknown order** · `LVL@CMP:trace-behavior//match-events/basic` — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//match-control-event](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//match-events](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.<br>Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//match-event](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Unknown order** · `LVL@CMP:trace-behavior//match-events/basic` — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//match-events](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
  The results alone cannot identify a particular firewall or VPN fault.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//match-control-event](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Unknown order** · `PRIN@TOPIC:networking//loopback-only-publication` · apply — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//repeat-requests](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Repeat the supplied probes after redeployment and verify the known poll ID.<br>Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//diagnose](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Unknown order** · `LVL@CMP:localize-reachability-failure//compare-probes/basic` — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//repeat-requests](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Repeat the supplied probes after redeployment and verify the known poll ID.<br>Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//diagnose](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Prior weeks** · `LVL@CMP:trace-behavior//compare-trace/basic` — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence.
  - Earlier weeks — Introduction · [W2 lecture · OP@PLAN-02//ACT:trace-link//trace-link](../../../../lectures/lecture-02/session.ncl) · planned · Highlight the mapping and tally independently.<br>Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-02//CHECK:trace//show](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **Prior weeks** · `TOOL@TOPIC:containers/storage//docker-compose` — Requirement · [W4 lab · OP@LAB-04//EX-02//ACT:probe//inspect-publication-route](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence.
  - Earlier weeks — Practice · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Supply a keyed lookup and uptime probe.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//restart-hung-app](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Check · [W3 lab checkpoint · OP@LAB-03//EX-02//CHECK:recovery-demo//compare-services](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Check · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown earlier action** · `CONCEPT@TOPIC:networking//loopback-address` · apply — Requirement · [W4 lab · OP@LAB-04//EX-02//ACT:probe//locate-loopback](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence.
  - Action unknown — Introduction · [W4 lecture · PLAN-04/lecture](../../../../lectures/lecture-04/session.ncl) · planned<br>Practice · [W4 lab · ACT@LAB-04//EX-02//probe](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Unknown earlier action** · `CONCEPT@TOPIC:networking//published-port` · explain — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//explain-destinations](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence.
  - Order unknown — Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//explain-results](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Action unknown — Introduction · [W4 lecture · PLAN-04/lecture](../../../../lectures/lecture-04/session.ncl) · planned
- **Unknown earlier action** · `PRIN@TOPIC:networking//loopback-only-publication` · explain — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//explain-destinations](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence.
  - Order unknown — Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//explain-results](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Action unknown — Introduction · [W4 lecture · PLAN-04/lecture](../../../../lectures/lecture-04/session.ncl) · planned
- **Unsupported in mappings** · `LVL@CMP:localize-reachability-failure//bound-failure/basic` — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//explain-destinations](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence.
- **Prior weeks** · `TOOL@TOPIC:integration//git` — Requirement · [W4 lab · OP@LAB-04//EX-03//ACT:retest//advance-checkout](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
  The results alone cannot identify a particular firewall or VPN fault.
  - Earlier weeks — Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · Show both streams and reset the change in view.<br>Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/README.md#restore-the-baseline) · planned · guided · procedure · Reverse the staged patch and verify a clean checkout. · Supply the patch, review checklist and reversal commands.<br>Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · Label the process start separately.<br>Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/README.md#compare-two-commits) · planned · guided · procedure · Compare the regression with its parent and check the supplied patch in reverse. · Point to LINKS and the latest assignment.
- **Prior weeks** · `TOOL@TOPIC:containers/storage//docker-compose` — Requirement · [W4 lab · OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
  The results alone cannot identify a particular firewall or VPN fault.
  - Earlier weeks — Practice · [W3 lab · OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup](../../../../labs/lab-03/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Supply a keyed lookup and uptime probe.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//record-baseline](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//restart-hung-app](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Practice · [W3 lab · OP@LAB-03//EX-02//ACT:recover//retry-and-verify](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If the hang recurs after every restart, ask when to redeploy a corrected revision.
    A [restart](https://docs.docker.com/reference/cli/docker/compose/restart/) leaves the old configuration in place.
    Deleting volumes destroys evidence.<br>Check · [W3 lab checkpoint · OP@LAB-03//EX-02//CHECK:recovery-demo//compare-services](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · procedure · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Check · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown earlier action** · `CONCEPT@TOPIC:networking//published-port` · recognize — Requirement · [W4 lab · OP@LAB-04//EX-03//ACT:retest//read-port](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
  The results alone cannot identify a particular firewall or VPN fault.
  - Action unknown — Introduction · [W4 lecture · PLAN-04/lecture](../../../../lectures/lecture-04/session.ncl) · planned
- **Unknown order** · `PRIN@TOPIC:networking//loopback-only-publication` · apply — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//repeat-requests](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Repeat the supplied probes after redeployment and verify the known poll ID.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Unknown order** · `LVL@CMP:localize-reachability-failure//compare-probes/basic` — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//repeat-requests](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Repeat the supplied probes after redeployment and verify the known poll ID.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Unknown order** · `TOOL@TOPIC:observability//openobserve` — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//match-events](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
  The results alone cannot identify a particular firewall or VPN fault.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//check-viewer-binding](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.<br>Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//match-control-event](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Prior weeks** · `TOOL@TOPIC:ssh//ssh` — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//recheck-publication](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
  The results alone cannot identify a particular firewall or VPN fault.
  - Earlier weeks — Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:verify-deployment//verify-deployment](../../../../lectures/lecture-02/session.ncl) · planned · Display the SHA beside each returned poll.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided · procedure · Run the identity probe on the VM so it works before the repair.
    Missing build metadata blocks verification.
    A checkout alone cannot identify the running build.<br>Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//check-viewer-binding](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Unknown earlier action** · `CONCEPT@TOPIC:networking//loopback-address` · recognize — Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//explain-results](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Action unknown — Practice · [W4 lab · ACT@LAB-04//EX-02//probe](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Unknown order** · `CONCEPT@TOPIC:networking//published-port` · explain — Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//explain-results](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//explain-destinations](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Unknown order** · `PRIN@TOPIC:networking//loopback-only-publication` · explain — Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//explain-results](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//explain-destinations](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Earlier in week** · `PRIN@TOPIC:networking//loopback-only-publication` · apply — Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//diagnose](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//repeat-requests](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Repeat the supplied probes after redeployment and verify the known poll ID.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Unknown mapping** · `CMP:localize-reachability-failure` · level unknown — Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//verify-route](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Earlier in week** · `LVL@CMP:trace-behavior//match-events/basic` — Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//match-event](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//match-events](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//match-control-event](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Earlier in week** · `LVL@CMP:localize-reachability-failure//compare-probes/basic` — Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//diagnose](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//repeat-requests](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Repeat the supplied probes after redeployment and verify the known poll ID.
  - Order unknown — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.

## Curriculum inventory

Assigned staging VM and laptop.
Host, requested commit, SSH, build and identity commands.
Host-labelled curl commands, known poll ID, diagram and filtered viewer.
Binding patch, deployment and identity probes.
Run the identity probe on the VM so it works before the repair.
Missing build metadata blocks verification.
A checkout alone cannot identify the running build.
Serve a known poll ID on one read-only path through Caddy.
A fixed body suffices.
Exclude writes, database access and login.
A default proxy page must fail the check.

## Weekly learning outcomes

These actions come from scheduled student practice.
The levels describe the task with the available help.
See [course progression](../../../curriculum/progression.md) for introductions, prerequisites and checks.

| Performance                                                                                                 | Level | Support | What students practise                                                                                                                                                         |
| ----------------------------------------------------------------------------------------------------------- | ----- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Match the served build to the reviewed revision](../../../competencies/cmp/verify-deployment.md)           | Basic | Guided  | Build and deploy the checkout. Probe the embedded revision over VM loopback.<br>Probe the running revision over VM loopback before redeploying.                                |
| [Match observations across a boundary](../../../competencies/cmp/trace-behavior.md)                         | Basic | Guided  | Match the control to a fresh event by time, path and status.<br>Match the responses to fresh application events.                                                               |
| [Compare the same operation from two locations](../../../competencies/cmp/localize-reachability-failure.md) | Basic | Guided  | Predict and try the same direct request to the assigned IP from the VM and then the laptop. Refresh the stream after each attempt.<br>Repeat all three requests one at a time. |
| [Identify agreement or divergence in a trace](../../../competencies/cmp/trace-behavior.md)                  | Basic | Guided  | Predict and try the same direct request to the assigned IP from the VM and then the laptop. Refresh the stream after each attempt.                                             |
| [Bound the failure and select a next probe](../../../competencies/cmp/localize-reachability-failure.md)     | Basic | Guided  | Explain which destinations the publication accepts.                                                                                                                            |

| Knowledge                                                                                                                       | Action  | Support | What students practise                                                                                                                                                                                                                                                                                                                                                         |
| ------------------------------------------------------------------------------------------------------------------------------- | ------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Loopback address](../../../../wiki/networking.md#loopback-address)                                                             | Unknown | Guided  | Open OpenObserve through the SSH tunnel. From the VM, use curl against loopback. Verify the poll ID and match the response to a new event by time, path and status. Predict and try the assigned VM IP from the VM, then the laptop. Refresh after each attempt. Identify the running container and inspect the published address and Caddy route to explain the two failures. |
| [A loopback-only publication excludes direct requests to the host IP](../../../../wiki/networking.md#loopback-only-publication) | apply   | Guided  | Predict and try the same direct request to the assigned IP from the VM and then the laptop. Refresh the stream after each attempt.                                                                                                                                                                                                                                             |
| [Published port](../../../../wiki/networking.md#published-port)                                                                 | explain | Guided  | Explain which destinations the publication accepts.                                                                                                                                                                                                                                                                                                                            |
| [A loopback-only publication excludes direct requests to the host IP](../../../../wiki/networking.md#loopback-only-publication) | explain | Guided  | Explain which destinations the publication accepts.                                                                                                                                                                                                                                                                                                                            |
| [A loopback-only publication excludes direct requests to the host IP](../../../../wiki/networking.md#loopback-only-publication) | apply   | Guided  | Repeat all three requests one at a time.                                                                                                                                                                                                                                                                                                                                       |

## Instructor guide

Both hosts should reach the API while the administrative viewer stays private.
Inspect the running loopback-only publication on VM port 8080.
Compare it with the Caddy upstream route.
Keep the [viewer tunnel](../../../delivery/verify-release.md#staging-access-paths) separate from direct application requests.
The 180-minute lab includes 100 minutes for the 3 exercises and 80 minutes for the shared routine.
Send one direct HTTP request at a time.
Bypass proxies and forwarding.
Keep method, path and port fixed.
VM loopback succeeds.
VM and laptop requests to the assigned IP fail to connect before repair.
Separate connection failure from HTTP status.
Isolate the student’s application and path in OpenObserve.
Match successive successful requests to distinct events by time, path and status.
Allow for ingestion delay and repeat a successful control before interpreting silence.

### 1. Verify the running build · 35 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Support and pilot notes                                                                                                                                                                                                                            |
| ------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|      35 | **Student practice** · [EX@LAB-04//EX-01 · 1. Verify the running build](brief.md#exlab-04ex-01) · ACT@LAB-04//EX-01//verify-build — Connect to the assigned VM over SSH. Check the host and checkout, build and deploy, then compare the running revision with the requested one.<br>**Student decisions** · Which observation identifies the serving build?<br>**Expected results** · Compare requested, checked-out and running IDs separately. Missing runtime metadata leaves identity unknown. | Run the identity probe on the VM so it works before the repair. Missing build metadata blocks verification. A checkout alone cannot identify the running build.<br>**Supplied choices** · Host, requested commit, SSH, build and identity commands |

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. Which revision is serving requests on the VM, and what evidence distinguishes it from the checkout?

**Question 1**

**Demonstration** · CHECK@LAB-04//EX-01//build-demo · Guidance · guided

**Expected outcome**

Show the VM identity, checkout and running revision.
Explain which observation establishes what is serving requests.

**TA instructions**

Supply the commands and include a response without a build ID.

**Hint on request**

Which observation came from the running service itself?

**Limitations**

A matching checkout alone is insufficient.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. Show the assigned VM and compare the checkout with the requested revision.
   The host and checkout are identified separately from the running build. · CMP:run-known-revision
2. Compare the revision returned over VM loopback with the requested commit.
   The embedded ID identifies the serving build, which remains unverified if the ID is missing. · LVL@CMP:verify-deployment//match-build/basic

### 2. Trace the unreachable request · 35 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Support and pilot notes                                                                                                                                                                                                                                                                                                                               |
| ------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|      35 | **Student practice** · [EX@LAB-04//EX-02 · 2. Trace the unreachable request](brief.md#exlab-04ex-02) · ACT@LAB-04//EX-02//probe — Open OpenObserve through the SSH tunnel. From the VM, use curl against loopback. Verify the poll ID and match the response to a new event by time, path and status. Predict and try the assigned VM IP from the VM, then the laptop. Refresh after each attempt. Identify the running container and inspect the published address and Caddy route to explain the two failures.<br>**Student decisions** · Which destination should fail from each host? · Can a missing event locate the failed hop?<br>**Expected results** · Only VM loopback returns the poll and a fresh event. Both assigned-address attempts fail to connect. The publication excludes that address. | If several events match, pause other traffic and repeat the request in a fresh time window. If the control event is missing, check the stream, filters, time window and ingestion delay. Repeat the successful control before interpreting silence.<br>**Supplied choices** · Host-labelled curl commands, known poll ID, diagram and filtered viewer |

**Exercise checkpoint**

Incomplete checkpoint.
This draft has no questions yet.

### 3. Retest the route · 30 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Support and pilot notes                                                                                                                                                                                                                                           |
| ------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|      30 | **Student practice** · [EX@LAB-04//EX-03 · 3. Retest the route](brief.md#exlab-04ex-03) · ACT@LAB-04//EX-03//retest — Advance the checkout to the patch and verify that loopback still reports the old build. Redeploy. Compare the running revision with the intended release again. Verify both publications and the unchanged upstream. Repeat all three requests one at a time. Verify the poll ID each time and match each response to a distinct new application event. Check the viewer still binds only to loopback.<br>**Student decisions** · Which observations verify the route and private viewer? · What would a laptop-only failure leave unresolved?<br>**Expected results** · Both bindings reach the unchanged upstream. Three direct responses match three distinct events. The viewer stays on loopback. | If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules. The results alone cannot identify a particular firewall or VPN fault.<br>**Supplied choices** · Binding patch, deployment and identity probes |

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. How does the original binding explain all three connection results?
   Show both repaired bindings, the poll ID returned directly to the laptop and the matching application event.
   If only the laptop failed while the VM could still reach its assigned IP, what would you check next and why?

**Question 1**

**Demonstration** · CHECK@LAB-04//EX-03//route-demo · Guidance · guided

**Expected outcome**

Identify whose loopback the SSH shell uses and explain all three initial results from the original binding.
Show both bindings after repair, the poll ID from the direct laptop request and its matching event.
If only the laptop failed while the VM still reached its assigned IP, explain why loopback alone would no longer fit and choose the next check.

**TA instructions**

Provide the host diagram and prepared event view.
Ask about the laptop-only failure after the demonstration.

**Hint on request**

Mark the machine that originates each request on the host diagram.

**Limitations**

A working SSH tunnel cannot establish direct access.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. Identify the client and destination for each original request.
   The SSH shell runs on the VM, where the loopback request succeeds.
   Both the VM and laptop fail to connect to the assigned IP because the original publication binds only to VM loopback. · CONCEPT@TOPIC:networking//loopback-address (recognize) · CONCEPT@TOPIC:networking//published-port (explain) · PRIN@TOPIC:networking//loopback-only-publication (explain)
2. Show both repaired bindings and request the poll directly from the laptop without forwarding or a proxy.
   The VM publishes on loopback and its assigned IP, and the direct response contains the expected poll ID. · CMP:localize-reachability-failure
3. Find the application event for the fresh laptop request.
   The event matches the request time, path and response status. · LVL@CMP:trace-behavior//match-events/basic
4. Suppose only the laptop fails while the VM still reaches its assigned IP.
   Choose and justify a next check.
   VM success rules out loopback-only publication.
   Checking the laptop’s network path or access rules can narrow down the remaining failure. · PRIN@TOPIC:networking//loopback-only-publication (apply) · LVL@CMP:localize-reachability-failure//compare-probes/basic

## Teaching links

Demonstrations show what a prompt asks for.
Actual performance and help received can vary.
Unlisted items have unknown coverage.

| Source                          | Role                    | Item                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ------------------------------- | ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Lecture                         | Exposure                | [CONCEPT@TOPIC:networking//loopback-address · Loopback address](../../../../wiki/networking.md#loopback-address)<br>[CONCEPT@TOPIC:networking//published-port · Published port](../../../../wiki/networking.md#published-port)<br>[PRIN@TOPIC:networking//loopback-only-publication · A loopback-only publication excludes direct requests to the host IP](../../../../wiki/networking.md#loopback-only-publication)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ACT@LAB-04//EX-01//verify-build | 2. Guided practice      | [LVL@CMP:verify-deployment//match-build/basic · Verify a deployed revision (match-build/basic)](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-04//EX-02//probe        | Guided practice         | [CONCEPT@TOPIC:networking//loopback-address · Loopback address](../../../../wiki/networking.md#loopback-address)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| ACT@LAB-04//EX-02//probe        | 3. Guided practice      | [LVL@CMP:trace-behavior//match-events/basic · Trace system behavior (match-events/basic)](../../../competencies/cmp/trace-behavior.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ACT@LAB-04//EX-02//probe        | 4. Guided practice      | [PRIN@TOPIC:networking//loopback-only-publication · A loopback-only publication excludes direct requests to the host IP](../../../../wiki/networking.md#loopback-only-publication)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ACT@LAB-04//EX-02//probe        | 4. Guided practice      | [LVL@CMP:localize-reachability-failure//compare-probes/basic · Localize a service reachability failure (compare-probes/basic)](../../../competencies/cmp/localize-reachability-failure.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ACT@LAB-04//EX-02//probe        | 4. Guided practice      | [LVL@CMP:trace-behavior//compare-trace/basic · Trace system behavior (compare-trace/basic)](../../../competencies/cmp/trace-behavior.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ACT@LAB-04//EX-02//probe        | 6. Assumed prerequisite | [CONCEPT@TOPIC:networking//loopback-address · Loopback address](../../../../wiki/networking.md#loopback-address)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| ACT@LAB-04//EX-02//probe        | 7. Guided practice      | [CONCEPT@TOPIC:networking//published-port · Published port](../../../../wiki/networking.md#published-port)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ACT@LAB-04//EX-02//probe        | 7. Guided practice      | [PRIN@TOPIC:networking//loopback-only-publication · A loopback-only publication excludes direct requests to the host IP](../../../../wiki/networking.md#loopback-only-publication)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ACT@LAB-04//EX-02//probe        | 7. Guided practice      | [LVL@CMP:localize-reachability-failure//bound-failure/basic · Localize a service reachability failure (bound-failure/basic)](../../../competencies/cmp/localize-reachability-failure.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ACT@LAB-04//EX-03//retest       | 2. Guided practice      | [LVL@CMP:verify-deployment//match-build/basic · Verify a deployed revision (match-build/basic)](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-04//EX-03//retest       | 3. Assumed prerequisite | [CMP:verify-deployment · Verify a deployed revision](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ACT@LAB-04//EX-03//retest       | 4. Assumed prerequisite | [CONCEPT@TOPIC:networking//published-port · Published port](../../../../wiki/networking.md#published-port)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ACT@LAB-04//EX-03//retest       | 5. Guided practice      | [PRIN@TOPIC:networking//loopback-only-publication · A loopback-only publication excludes direct requests to the host IP](../../../../wiki/networking.md#loopback-only-publication)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ACT@LAB-04//EX-03//retest       | 5. Guided practice      | [LVL@CMP:localize-reachability-failure//compare-probes/basic · Localize a service reachability failure (compare-probes/basic)](../../../competencies/cmp/localize-reachability-failure.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ACT@LAB-04//EX-03//retest       | 6. Guided practice      | [LVL@CMP:trace-behavior//match-events/basic · Trace system behavior (match-events/basic)](../../../competencies/cmp/trace-behavior.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| CHECK@QUIZ-04//q1               | Quiz (independent)      | [CMP:recover-service · Recover one service without losing state](../../../competencies/cmp/recover-service.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| CHECK@QUIZ-04//q2               | Quiz (independent)      | [CMP:inspect-stored-state · Inspect stored state for a specific case](../../../competencies/cmp/inspect-stored-state.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| CHECK@QUIZ-04//q3               | Quiz (independent)      | [CMP:diagnose-discrepancy · Diagnose the cause of a discrepancy](../../../competencies/cmp/diagnose-discrepancy.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| CHECK@QUIZ-04//q4               | Quiz (independent)      | [CMP:recover-service · Recover one service without losing state](../../../competencies/cmp/recover-service.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| CHECK@QUIZ-04//q5               | Quiz (independent)      | [CMP:prepare-change · Prepare a focused change for review](../../../competencies/cmp/prepare-change.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| CHECK@LAB-04//EX-01//build-demo | Demonstration (guided)  | [CMP:run-known-revision · Run a known revision](../../../competencies/cmp/run-known-revision.md)<br>[LVL@CMP:verify-deployment//match-build/basic · Verify a deployed revision (match-build/basic)](../../../competencies/cmp/verify-deployment.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| CHECK@LAB-04//EX-03//route-demo | Demonstration (guided)  | [CONCEPT@TOPIC:networking//loopback-address · Loopback address](../../../../wiki/networking.md#loopback-address)<br>[CONCEPT@TOPIC:networking//published-port · Published port](../../../../wiki/networking.md#published-port)<br>[PRIN@TOPIC:networking//loopback-only-publication · A loopback-only publication excludes direct requests to the host IP](../../../../wiki/networking.md#loopback-only-publication)<br>[CMP:localize-reachability-failure · Localize a service reachability failure](../../../competencies/cmp/localize-reachability-failure.md)<br>[LVL@CMP:trace-behavior//match-events/basic · Trace system behavior (match-events/basic)](../../../competencies/cmp/trace-behavior.md)<br>[LVL@CMP:localize-reachability-failure//compare-probes/basic · Localize a service reachability failure (compare-probes/basic)](../../../competencies/cmp/localize-reachability-failure.md) |

## Operations and tools

Each row shows one expected path.
Students may take another path.
Results describe what to look for.
Only tools identified in the pilot or its linked instructions are named.

| Activity                        | Operations and tools                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ACT@LAB-04//EX-01//verify-build | OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · Connect to the assigned VM and compare the checkout with the requested commit. The assigned host, requested commit and checkout ID are recorded separately. (Guided practice · [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh))<br>OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe · Build and deploy the checkout. Probe the embedded revision over VM loopback. The reported build matches the requested revision or remains unverified. (Guided practice · [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| ACT@LAB-04//EX-02//probe        | OP@LAB-04//EX-02//ACT:probe//check-viewer-binding · Check the viewer binding on the VM and open the filtered OpenObserve view through SSH. The viewer listens only on VM loopback and is reachable through the tunnel. (Guided practice · [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:observability//openobserve · OpenObserve](../../../../wiki/observability.md#openobserve))<br>OP@LAB-04//EX-02//ACT:probe//request-loopback · Request the poll directly over VM loopback and verify its ID. The response contains the assigned poll ID. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl))<br>OP@LAB-04//EX-02//ACT:probe//match-control-event · Match the control to a fresh event by time, path and status. The loopback control has a matching event. (Guided practice · [TOOL@TOPIC:observability//openobserve · OpenObserve](../../../../wiki/observability.md#openobserve))<br>OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · Predict and try the same direct request to the assigned IP from the VM and then the laptop. Refresh the stream after each attempt. Both connections fail before HTTP. Neither produces a matching event. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl), [TOOL@TOPIC:observability//openobserve · OpenObserve](../../../../wiki/observability.md#openobserve))<br>OP@LAB-04//EX-02//ACT:probe//inspect-publication-route · Inspect the running container’s publication and the Caddy route. Caddy publishes port 8080 only on VM loopback and routes the poll path to the application. (Assumed prerequisite · [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose))<br>OP@LAB-04//EX-02//ACT:probe//locate-loopback · Identify the machine addressed by loopback from the SSH shell. Loopback refers to the VM. (Assumed prerequisite · No tools)<br>OP@LAB-04//EX-02//ACT:probe//explain-destinations · Explain which destinations the publication accepts. The binding explains both failures. (Guided practice · No tools)                                                                                                    |
| ACT@LAB-04//EX-03//retest       | OP@LAB-04//EX-03//ACT:retest//advance-checkout · Advance the VM checkout to the supplied binding patch and inspect the diff. The checkout adds the assigned IP and retains loopback. The viewer configuration is unchanged. (Assumed prerequisite · [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git))<br>OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy · Probe the running revision over VM loopback before redeploying. The old build still serves requests. A missing ID leaves the build unverified. (Guided practice · [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl))<br>OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare · Redeploy and compare the serving revision and routes. The VM serves the patched commit on both addresses with the original upstream. (Assumed prerequisite · [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl), [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose))<br>OP@LAB-04//EX-03//ACT:retest//read-port · Identify the published port in the repaired bindings. Both addresses use VM port 8080. (Assumed prerequisite · No tools)<br>OP@LAB-04//EX-03//ACT:retest//repeat-requests · Repeat all three requests one at a time. Each response identifies the assigned poll. (Guided practice · [TOOL@TOPIC:networking//curl · curl](../../../../wiki/networking.md#curl))<br>OP@LAB-04//EX-03//ACT:retest//match-events · Match the responses to fresh application events. Three distinct events confirm the route. (Guided practice · [TOOL@TOPIC:observability//openobserve · OpenObserve](../../../../wiki/observability.md#openobserve))<br>OP@LAB-04//EX-03//ACT:retest//recheck-publication · Recheck the viewer publication and refresh it through SSH. The viewer remains bound only to VM loopback. (Guided practice · [TOOL@TOPIC:ssh//ssh · SSH](../../../../wiki/ssh.md#ssh), [TOOL@TOPIC:observability//openobserve · OpenObserve](../../../../wiki/observability.md#openobserve)) |

## Assessment coverage

Use these as [sampled practical checks](../../../assessment/assessment.md#frequency).
Record hints given.
Neither adds points or a passing requirement.

Levels describe what the prompt can reveal.
Individual attainment depends on the response and help received.

| Check                                           | What to check                                                                                                                                                                                                                                                                                                                                                   | Guidance and limits                                           | Indicator levels                                                                                                   |
| ----------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Demonstration · CHECK@LAB-04//EX-01//build-demo | Show the VM identity, checkout and running revision. Explain which observation establishes what is serving requests.                                                                                                                                                                                                                                            | guided · A matching checkout alone is insufficient.           | Can assess LVL@CMP:verify-deployment//match-build/basic                                                            |
| Demonstration · CHECK@LAB-04//EX-03//route-demo | Identify whose loopback the SSH shell uses and explain all three initial results from the original binding. Show both bindings after repair, the poll ID from the direct laptop request and its matching event. If only the laptop failed while the VM still reached its assigned IP, explain why loopback alone would no longer fit and choose the next check. | guided · A working SSH tunnel cannot establish direct access. | Can assess LVL@CMP:trace-behavior//match-events/basic, LVL@CMP:localize-reachability-failure//compare-probes/basic |
