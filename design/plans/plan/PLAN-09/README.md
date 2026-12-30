<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-09/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-09 · Week 9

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
- [Private TA guide](../../../../labs/lab-09/TA.md)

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

## Weekly intent and evidence

Compare the [plan](plan.ncl) with mapped opportunities.
Only exact actions and levels match.
Assumptions and checks establish no individual attainment.
Missing checks invite review only.

### Assumed on entry

Undecided — knowledge, competencies, tools.

- Background · CMP:trace-behavior — Prior staging and handler work expected.
  Timeout correlation without a response remains unverified. ([design/plans/plan/PLAN-09/plan.ncl · requires](../../../../design/plans/plan/PLAN-09/plan.ncl)).
  Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.<br>Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace the session through the request · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned<br>Check · [W7 quiz · OP@QUIZ-07//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Trace handler to service · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.<br>Practice · [W7 lab · OP@LAB-07//EX-01//ACT:start//reload-and-match](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-01//CHECK:baseline-check//match-request](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided
- Background · TOOL@TOPIC:integration//git — Select a revision check only if evidence suggests stale deployment. ([design/delivery/evaluate-evidence.md#L202-L206](../../../../design/delivery/evaluate-evidence.md#L202-L206)).
  Earlier weeks — Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · LVL@CMP:run-known-revision//identify-checkout/basic · Show both streams and reset the change in view.<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:fresh-checkout//verify-source](../../../../lectures/lecture-01/session.ncl) · planned · LVL@CMP:prepare-change//review-diff/basic · Show both streams and reset the change in view.<br>Practice · [W1 lab · OP@LAB-01//EX-03//ACT:compare//compare](../../../../labs/lab-01/lab/exercises/exercise-03/README.md#restore-the-baseline) · planned · LVL@CMP:prepare-change//review-diff/basic · guided · procedure · Reverse the staged patch and verify a clean checkout.<br>Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Demonstration · [W2 lecture · OP@PLAN-02//ACT:opening-incident//opening-incident](../../../../lectures/lecture-02/session.ncl) · planned · LVL@CMP:run-known-revision//identify-checkout/basic · Label the process start separately.
- Background · TOOL@TOPIC:containers/storage//docker — Select a service check if evidence suggests a stopped service.
  No universal Docker requirement. ([design/delivery/evaluate-evidence.md#L202-L206](../../../../design/delivery/evaluate-evidence.md#L202-L206)).
  Earlier weeks — Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · LVL@CMP:recover-service//inspect-mount/basic · guided<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · LVL@CMP:recover-service//inspect-mount/basic · guided<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · LVL@CMP:recover-service//inspect-mount/basic · guided · changed case<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · LVL@CMP:recover-service//inspect-mount/basic · guided

### Expected and scheduled outcomes

Separate duplicate events from failed requests and judge the load report against the requirement.
Use staff instrumentation and seeded activity.
Defer alert configuration, tracing setup and load generation.

Introductions include demonstrations.
Incidental tool use earns no practice credit.

- **[Expected](plan.ncl)** · `CONCEPT@TOPIC:testing//measurement-boundary` · apply · No mapped introduction or practice or check
- **[Expected](plan.ncl)** · `LVL@CMP:reconcile-metric//group-records/basic` · No mapped introduction or practice or check
- **[Expected](plan.ncl)** · `TOOL@TOPIC:observability//openobserve` · No mapped practice or check
  - Demonstration · [W9 lecture · PLAN-09/lecture](../../../../lectures/lecture-09/session.ncl) · planned
- **Unknown mapping** · `CMP:interpret-ci-run` · level unknown
  - Check · [W9 quiz · OP@QUIZ-09//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Determine which journeys ran · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:evaluate-check` · level unknown
  - Check · [W9 quiz · OP@QUIZ-09//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Identify a violation missed by passing tests · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:judge-compliance` · level unknown
  - Check · [W9 quiz · OP@QUIZ-09//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Judge release acceptance against supplied criteria · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:evaluate-repairs` · level unknown
  - Check · [W9 quiz · OP@QUIZ-09//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Select the repair supported by the tests · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:inspect-stored-state` · level unknown
  - Check · [W9 quiz · OP@QUIZ-09//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Select the latest vote per voter · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CONCEPT@TOPIC:testing//measurement-boundary` · action unknown
  - Introduction · [W9 lecture · PLAN-09/lecture](../../../../lectures/lecture-09/session.ncl) · planned
- **Unknown mapping** · `CMP:reconcile-metric` · level unknown
  - Introduction · [W9 lecture · PLAN-09/lecture](../../../../lectures/lecture-09/session.ncl) · planned
- **Unknown mapping** · `CMP:trace-behavior` · level unknown
  - Introduction · [W9 lecture · PLAN-09/lecture](../../../../lectures/lecture-09/session.ncl) · planned
- **Incidental only** · `TOOL@TOPIC:browser//browser`
  - Incidental use · [W9 lecture · PLAN-09/lecture](../../../../lectures/lecture-09/session.ncl) · planned

### Preparation before use

Compare the first use of each demand under the stated guidance.
Unordered uses remain separate.
Checks never supply preparation.
Unsupported means no suitable preparation or assumption is mapped.
Missing evidence leaves [preparation](../../../coverage.md#findings) unknown.

- **Unknown mapping** · `CMP:interpret-ci-run` · level unknown — Check · [W9 quiz · OP@QUIZ-09//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Determine which journeys ran · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Check · [W3 quiz · OP@QUIZ-03//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · recognize · Identify the tested revision · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
- **Unknown earlier action** · `CONCEPT@TOPIC:integration//ci-outcome` · recognize — Check · [W9 quiz · OP@QUIZ-09//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Determine which journeys ran · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:integration//ci-outcome · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · [design/competencies/cmp/interpret-ci-run.md#L12-L18](../../../../design/competencies/cmp/interpret-ci-run.md#L12-L18)
  - Action unknown — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
- **Unknown mapping** · `CMP:evaluate-check` · level unknown — Check · [W9 quiz · OP@QUIZ-09//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Identify a violation missed by passing tests · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Check · [W8 quiz · OP@QUIZ-08//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply · Select an input distinguishing two counting rules · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
- **Prior weeks** · `CONCEPT@TOPIC:testing//test-oracle` · apply — Check · [W9 quiz · OP@QUIZ-09//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Identify a violation missed by passing tests · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · [design/competencies/cmp/evaluate-check.md#L12-L20](../../../../design/competencies/cmp/evaluate-check.md#L12-L20)
  - Earlier weeks — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case](../../../../lectures/lecture-07/session.ncl) · planned · independent · changed case · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lab · OP@LAB-07//EX-04//ACT:choose//choose-pair-predict](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:repeat-demo//predict-counts](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:judge-compliance` · level unknown — Check · [W9 quiz · OP@QUIZ-09//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Judge release acceptance against supplied criteria · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
- **Unknown mapping** · `CMP:evaluate-repairs` · level unknown — Check · [W9 quiz · OP@QUIZ-09//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Select the repair supported by the tests · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
- **Unknown mapping** · `CMP:inspect-stored-state` · level unknown — Check · [W9 quiz · OP@QUIZ-09//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Select the latest vote per voter · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Check · [W4 quiz · OP@QUIZ-04//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Select a query separating missing data from display failure · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W7 lecture · ACT@PLAN-07//lookup](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.<br>Introduction · [W7 lecture · OP@PLAN-07//ACT:lookup//join-accounts](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.<br>Check · [W8 quiz · OP@QUIZ-08//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply · Select the latest vote per voter · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `Identify the counting unit and group its records by ID` — Introduction · [W9 lecture · PLAN-09/lecture](../../../../lectures/lecture-09/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · [design/competencies/cmp/reconcile-metric.md#L12-L18](../../../../design/competencies/cmp/reconcile-metric.md#L12-L18)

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
