<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-06/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-06 · Week 6

[Week 6](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-05](../PLAN-05/README.md)

Quiz — QUIZ-06

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-06//EX-01 · 1.
  Prepare the vote change](brief.md#exlab-06ex-01), [EX@LAB-06//EX-02 · 2.
  Trace a vote change](brief.md#exlab-06ex-02), [EX@LAB-06//EX-03 · 3.
  Check the status repair](brief.md#exlab-06ex-03), [EX@LAB-06//EX-04 · 4.
  Test a switch after closure](brief.md#exlab-06ex-04)
- [Private TA guide](../../../../labs/lab-06/TA.md)

## Lecture · 90 min

> **Problem.**
> Poll 17 is open and the switch of Ana from A to B is a valid vote change.
> The API returns the wrong HTTP status for the valid switch, although the stored choice changes.
> A valid switch returns success, and a switch after closure is rejected, with the branch value visible at the decision point.
> A wrong status makes clients and logs disagree about an accepted vote, which later investigations must disentangle.

Pause a second request for the switch of Ana in poll 17 and show its input and caller, keeping the unchanged vote of Ben as the control.
Separating the FastAPI handler and service makes a rule easier to test in isolation but adds a call to trace.
Compare an inline rule.
Finish by naming the value that selected the branch and predicting the status for a switch after Mira closes the poll.

## Lab · 180 min

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

- 10 min — 1.
  Prepare the vote change
- 25 min — 2.
  Trace a vote change
- 30 min — 3.
  Check the status repair
- 35 min — 4.
  Test a switch after closure

## Weekly intent and evidence

Compare the [plan](plan.ncl) with mapped opportunities.
Only exact actions and levels match.
Assumptions and checks establish no individual attainment.
Missing checks invite review only.

### Assumed on entry

Undecided — knowledge, competencies, tools.

- Background · TOOL@TOPIC:backend//python-debugger — Earlier caller inspection is requested.
  No diagnostic establishes unaided debugger setup or breakpoint choice. ([labs/lab-05/lab/exercises/exercise-04/exercise.ncl · Draft exercise](../../../../labs/lab-05/lab/exercises/exercise-04/exercise.ncl)).
  Earlier weeks — Demonstration · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned

### Expected and scheduled outcomes

Pause a second request and explain the result from the caller and the value at the decision.
Navigate supplied code and make a small change.
Defer designing a new architecture and writing ADRs.
Undecided — knowledge, competencies.

Introductions include demonstrations.
Incidental tool use earns no practice credit.

- **[Expected](plan.ncl)** · `TOOL@TOPIC:backend//python-debugger` · No mapped practice or check
  - Demonstration · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned
- **Unknown mapping** · `CMP:verify-access-rule` · level unknown
  - Check · [W6 quiz · OP@QUIZ-06//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Apply ownership to a request · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
  - Check · [W6 quiz · OP@QUIZ-06//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Select a case exposing excessive access · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:trace-behavior` · level unknown
  - Check · [W6 quiz · OP@QUIZ-06//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace the session through the request · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
  - Check · [W6 quiz · OP@QUIZ-06//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
  - Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned
- **Unknown mapping** · `CMP:diagnose-discrepancy` · level unknown
  - Check · [W6 quiz · OP@QUIZ-06//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Distinguish missing authentication from denied ownership · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:locate-code` · level unknown
  - Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned
- **Unknown mapping** · `CMP:explain-transformation` · level unknown
  - Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned
- **Incidental only** · `TOOL@TOPIC:backend//fastapi`
  - Incidental use · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned

### Preparation before use

Compare the first use of each demand under the stated guidance.
Unordered uses remain separate.
Checks never supply preparation.
Unsupported means no suitable preparation or assumption is mapped.
Missing evidence leaves [preparation](../../../coverage.md#findings) unknown.

- **Unknown mapping** · `CMP:verify-access-rule` · level unknown — Check · [W6 quiz · OP@QUIZ-06//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Apply ownership to a request · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Unknown earlier action** · `CONCEPT@TOPIC:access//authorization` · apply — Check · [W6 quiz · OP@QUIZ-06//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Apply ownership to a request · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:access//authorization · apply · Choosing permitted and restricted controls requires applying the action and resource rule to each actor. · [design/competencies/cmp/verify-access-rule.md#L12-L18](../../../../design/competencies/cmp/verify-access-rule.md#L12-L18)
  - Action unknown — Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Unknown earlier action** · `CONCEPT@TOPIC:access//authorization` · apply — Check · [W6 quiz · OP@QUIZ-06//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Select a case exposing excessive access · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:access//authorization · apply · Choosing permitted and restricted controls requires applying the action and resource rule to each actor. · [design/competencies/cmp/verify-access-rule.md#L12-L18](../../../../design/competencies/cmp/verify-access-rule.md#L12-L18)
  - Action unknown — Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Unknown mapping** · `CMP:trace-behavior` · level unknown — Check · [W6 quiz · OP@QUIZ-06//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace the session through the request · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Unknown mapping** · `CMP:diagnose-discrepancy` · level unknown — Check · [W6 quiz · OP@QUIZ-06//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Distinguish missing authentication from denied ownership · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Check · [W4 quiz · OP@QUIZ-04//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Infer the responsible mount · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:trace-behavior` · level unknown — Check · [W6 quiz · OP@QUIZ-06//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Distinguish missing authentication from denied ownership · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · [design/competencies/cmp/diagnose-discrepancy.md#L12-L18](../../../../design/competencies/cmp/diagnose-discrepancy.md#L12-L18)
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Unknown mapping** · `CMP:verify-access-rule` · level unknown — Check · [W6 quiz · OP@QUIZ-06//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Select a case exposing excessive access · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Unknown mapping** · `CMP:trace-behavior` · level unknown — Check · [W6 quiz · OP@QUIZ-06//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Unknown mapping** · `Follow calls from an entry point to the responsible operation` — Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · [design/competencies/cmp/locate-code.md#L12-L18](../../../../design/competencies/cmp/locate-code.md#L12-L18)

## Exercise checkpoints

### 1. Prepare the vote change

Incomplete checkpoint.
This draft has no questions yet.

### 2. Trace a vote change

Incomplete checkpoint.
This draft has no questions yet.

### 3. Check the status repair

Incomplete checkpoint.
This draft has no questions yet.

### 4. Test a switch after closure

Incomplete checkpoint.
This draft has no questions yet.
