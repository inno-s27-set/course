<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-05/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-05 · Week 5

[Week 5](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-04](../PLAN-04/README.md)

Quiz — QUIZ-05

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-05//EX-01 · 1.
  Start the local teacher session](brief.md#exlab-05ex-01), [EX@LAB-05//EX-02 · 2.
  Trace a teacher session](brief.md#exlab-05ex-02), [EX@LAB-05//EX-03 · 3.
  Inspect the ownership check](brief.md#exlab-05ex-03), [EX@LAB-05//EX-04 · 4.
  Check both teachers](brief.md#exlab-05ex-04)
- [Private TA guide](../../../../labs/lab-05/TA.md)

## Lecture · 90 min

> **Problem.**
> Mira owns poll 17.
> Ana and Ben vote A, Ana switches to B, and Mira tries to close the poll so the class can see the result.
> Mira is refused when closing her own poll, although she signed in as a teacher.
> The owner can close poll 17, another teacher cannot, and a signed-out request is refused for a different reason.
> If authentication and ownership are conflated, the result in poll 17 is never revealed and every count is disputed.

Follow the Mira teacher session through one closing request for poll 17, with poll 18 owned by someone else as the control.
Demonstrate a breakpoint, caller inspection and resume in the session lookup.
Server sessions allow central revocation but require a lookup.
Compare a self-contained signed token before expiry.
Finish by changing one thing at a time -- no session, wrong teacher, right owner -- and predicting where the request stops.

## Lab · 180 min

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

- 10 min — 1.
  Start the local teacher session
- 20 min — 2.
  Trace a teacher session
- 30 min — 3.
  Inspect the ownership check
- 40 min — 4.
  Check both teachers

## Weekly intent and evidence

Compare the [plan](plan.ncl) with mapped opportunities.
Only exact actions and levels match.
Assumptions and checks establish no individual attainment.
Missing checks invite review only.

### Assumed on entry

Undecided — knowledge, competencies, tools.

- Background · CMP:trace-behavior — Staging precedes this investigation.
  Prior request tracing does not establish session or ownership knowledge. ([design/plans/plan/PLAN-05/plan.ncl · requires, outcomes.expected.scope](../../../../design/plans/plan/PLAN-05/plan.ncl)).
  Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned

### Expected and scheduled outcomes

Distinguish missing authentication from denied access on a changed request.
Inspect the browser and API with disposable accounts.
Defer frontend development and implementing authentication.
Undecided — competencies.

Introductions include demonstrations.
Incidental tool use earns no practice credit.

- **[Expected](plan.ncl)** · `CONCEPT@TOPIC:access//authorization` · apply · No mapped introduction or practice or check
- **[Expected](plan.ncl)** · `TOOL@TOPIC:browser//browser-devtools` · No mapped introduction or practice or check
  - Incidental use · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Unknown mapping** · `CMP:trace-behavior` · level unknown
  - Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
  - Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Unknown mapping** · `CMP:localize-reachability-failure` · level unknown
  - Check · [W5 quiz · OP@QUIZ-05//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Identify the first failed hop from two probes · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
  - Check · [W5 quiz · OP@QUIZ-05//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Distinguish binding from routing failure · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:verify-deployment` · level unknown
  - Check · [W5 quiz · OP@QUIZ-05//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Match a staging response to its build · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:recover-service` · level unknown
  - Check · [W5 quiz · OP@QUIZ-05//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Predict survival after replacement · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CONCEPT@TOPIC:access//authorization` · action unknown
  - Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Unknown mapping** · `CMP:verify-access-rule` · level unknown
  - Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Unknown mapping** · `CMP:locate-code` · level unknown
  - Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Incidental only** · `TOOL@TOPIC:observability//openobserve`
  - Incidental use · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Incidental only** · `TOOL@TOPIC:browser//browser`
  - Incidental use · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Additional** · `TOOL@TOPIC:backend//python-debugger`
  - Demonstration · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Unknown mapping** · `Match response ID to application event`
  - Practice · [W5 lab · Week 5 boundary](../../../../design/curriculum/weeks.md#L78) · week-end · planned · guided · apply · Match the response to its event · Planned browser and documented API comparison with the same identity.

### Preparation before use

Compare the first use of each demand under the stated guidance.
Unordered uses remain separate.
Checks never supply preparation.
Unsupported means no suitable preparation or assumption is mapped.
Missing evidence leaves [preparation](../../../coverage.md#findings) unknown.

- **Unknown mapping** · `CMP:trace-behavior` · level unknown — Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
- **Unknown mapping** · `CMP:localize-reachability-failure` · level unknown — Check · [W5 quiz · OP@QUIZ-05//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Identify the first failed hop from two probes · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//verify-route](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:verify-deployment` · level unknown — Check · [W5 quiz · OP@QUIZ-05//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Match a staging response to its build · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W3 quiz · OP@QUIZ-03//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Compare deployed and merged revisions · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W3 quiz · OP@QUIZ-03//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · apply · Select a check covering both deployed links · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Prior weeks** · `CONCEPT@TOPIC:integration//revision-identity` · apply — Check · [W5 quiz · OP@QUIZ-05//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Match a staging response to its build · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:integration//revision-identity · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · [design/competencies/cmp/verify-deployment.md#L12-L19](../../../../design/competencies/cmp/verify-deployment.md#L12-L19)
  - Earlier weeks — Practice · [W2 lab · OP@LAB-02//EX-01//ACT:baseline//baseline](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided · One worked evidence row.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-01//CHECK:baseline//show](../../../../labs/lab-02/lab/exercises/exercise-01/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Diff checklist and marked checkout step.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-04//ACT:staging//staging](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided · VM route, restart commands and evidence columns.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-04//CHECK:staging//show](../../../../labs/lab-02/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:localize-reachability-failure` · level unknown — Check · [W5 quiz · OP@QUIZ-05//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Distinguish binding from routing failure · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//verify-route](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:recover-service` · level unknown — Check · [W5 quiz · OP@QUIZ-05//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Predict survival after replacement · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W3 lecture · OP@PLAN-03//ACT:isolate//mark-stalled-service](../../../../lectures/lecture-03/session.ncl) · planned · Use a different project and vote from the lab.
    Mark each service start time.<br>Check · [W3 lab checkpoint · OP@LAB-03//EX-02//CHECK:recovery-demo//retry](../../../../labs/lab-03/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Check · [W4 quiz · OP@QUIZ-04//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Predict survival after container replacement · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W4 quiz · OP@QUIZ-04//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Select recovery preserving the volume · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown earlier action** · `CONCEPT@TOPIC:access//authorization` · apply — Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:access//authorization · apply · Choosing permitted and restricted controls requires applying the action and resource rule to each actor. · [design/competencies/cmp/verify-access-rule.md#L12-L18](../../../../design/competencies/cmp/verify-access-rule.md#L12-L18)
  - Action unknown — Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Unknown mapping** · `Follow calls from an entry point to the responsible operation` — Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · [design/competencies/cmp/locate-code.md#L12-L18](../../../../design/competencies/cmp/locate-code.md#L12-L18)
- **Unknown mapping** · `Match response ID to application event` — Practice · [W5 lab · Week 5 boundary](../../../../design/curriculum/weeks.md#L78) · week-end · planned · guided · apply · Match the response to its event · Planned browser and documented API comparison with the same identity.

## Exercise checkpoints

### 1. Start the local teacher session

Incomplete checkpoint.
This draft has no questions yet.

### 2. Trace a teacher session

Incomplete checkpoint.
This draft has no questions yet.

### 3. Inspect the ownership check

Incomplete checkpoint.
This draft has no questions yet.

### 4. Check both teachers

Incomplete checkpoint.
This draft has no questions yet.
