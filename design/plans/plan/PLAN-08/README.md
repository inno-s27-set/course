<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-08/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-08 · Week 8

[Week 8](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-02](../PLAN-02/README.md), [PLAN-07](../PLAN-07/README.md)

Quiz — QUIZ-08

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-08//EX-01 · 1.
  Run the baseline tests](brief.md#exlab-08ex-01), [EX@LAB-08//EX-02 · 2.
  Read the passing workflow](brief.md#exlab-08ex-02), [EX@LAB-08//EX-03 · 3.
  Test each choice](brief.md#exlab-08ex-03), [EX@LAB-08//EX-04 · 4.
  Compare the candidate repairs](brief.md#exlab-08ex-04)

## Lecture · 90 min

> **Problem.**
> Poll 17 ends with Ana switched from A to B and Ben on A, so the expected result is one vote each.
> CI is green while a changed vote counts for the wrong choice, because the check compares only the total.
> A check that separates A and B fails on the faulty tally and passes on a correct one, including a zero count.
> A passing pipeline is evidence only for the journeys it ran.
> The class result needs a check that can see a wrong split.

Replay the poll-17 switch in both directions, Ana A to B and back, with the total fixed at two.
A unit check gives quick feedback on the rule.
A slower browser check also exercises integration and rendering.
Compare which failures each could reveal.
Use CI to name the strongest claim a green run supports and one concrete case it leaves untested, such as a single A vote counted as 1/1.

## Lab · 180 min

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

- 10 min — 1.
  Run the baseline tests
- 20 min — 2.
  Read the passing workflow
- 35 min — 3.
  Test each choice
- 35 min — 4.
  Compare the candidate repairs

## Weekly intent and evidence

Compare the [plan](plan.ncl) with mapped opportunities.
Only exact actions and levels match.
Assumptions and checks establish no individual attainment.
Missing checks invite review only.

### Assumed on entry

Undecided — knowledge, competencies, tools.

- Background · CMP:interpret-ci-run — Earlier workflow inspection expected.
  Independent interpretation of a job report remains unverified. ([design/plans/plan/PLAN-08/plan.ncl · requires (revision)](../../../../design/plans/plan/PLAN-08/plan.ncl)).
  Earlier weeks — Check · [W3 quiz · OP@QUIZ-03//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · recognize · Identify the tested revision · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
- Background · CMP:evaluate-check — Prior tally comparison includes a distinguishing example.
  It cannot establish unaided case selection. ([labs/lab-07/lab/exercises/exercise-04/README.md#design-a-check](../../../../labs/lab-07/lab/exercises/exercise-04/README.md#design-a-check)).
  Earlier weeks — None mapped

### Expected and scheduled outcomes

Show which incorrect tally passes and bound the claim supported by the CI run.
Run and critique supplied tests.
Defer building a test suite and designing CI from scratch.
Undecided — competencies, tools.

Introductions include demonstrations.
Incidental tool use earns no practice credit.

- **[Expected](plan.ncl)** · `CONCEPT@TOPIC:testing//test-oracle` · apply · No mapped introduction or practice or check
- **Unknown mapping** · `CMP:inspect-stored-state` · level unknown
  - Check · [W8 quiz · OP@QUIZ-08//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply · Select the latest vote per voter · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:reconcile-metric` · level unknown
  - Check · [W8 quiz · OP@QUIZ-08//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply · Compute per-choice counts after a switch · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:diagnose-discrepancy` · level unknown
  - Check · [W8 quiz · OP@QUIZ-08//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · explain · Explain a correct total with a wrong split · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:evaluate-check` · level unknown
  - Check · [W8 quiz · OP@QUIZ-08//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply · Select an input distinguishing two counting rules · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
  - Introduction · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
- **Unknown mapping** · `CMP:explain-transformation` · level unknown
  - Check · [W8 quiz · OP@QUIZ-08//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply · Predict the branch for a valid vote · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CONCEPT@TOPIC:testing//test-oracle` · action unknown
  - Introduction · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
- **Unknown mapping** · `CONCEPT@TOPIC:testing//measurement-boundary` · action unknown
  - Introduction · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
- **Unknown mapping** · `CMP:interpret-ci-run` · level unknown
  - Introduction · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
- **Incidental only** · `TOOL@TOPIC:integration//github-actions`
  - Incidental use · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
- **Undecided** · `TOOL@TOPIC:testing//pytest`
  - Demonstration · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned

### Preparation before use

Compare the first use of each demand under the stated guidance.
Unordered uses remain separate.
Checks never supply preparation.
Unsupported means no suitable preparation or assumption is mapped.
Missing evidence leaves [preparation](../../../coverage.md#findings) unknown.

- **Unknown mapping** · `CMP:inspect-stored-state` · level unknown — Check · [W8 quiz · OP@QUIZ-08//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply · Select the latest vote per voter · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Practice · [W3 lab · ACT@LAB-03//EX-03//compare](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Check · [W4 quiz · OP@QUIZ-04//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Select a query separating missing data from display failure · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W7 lecture · ACT@PLAN-07//lookup](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.<br>Introduction · [W7 lecture · OP@PLAN-07//ACT:lookup//join-accounts](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.<br>Practice · [W7 lab · ACT@LAB-07//EX-02//inspect](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · Attempt individually.
    Record progress at ten minutes or the first hint.
- **Unknown mapping** · `CMP:reconcile-metric` · level unknown — Check · [W8 quiz · OP@QUIZ-08//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply · Compute per-choice counts after a switch · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W7 lecture · ACT@PLAN-07//group](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.
- **Unknown mapping** · `Identify the counting unit and group its records by ID` — Check · [W8 quiz · OP@QUIZ-08//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply · Compute per-choice counts after a switch · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · [design/competencies/cmp/reconcile-metric.md#L12-L18](../../../../design/competencies/cmp/reconcile-metric.md#L12-L18)
- **Unknown mapping** · `CMP:diagnose-discrepancy` · level unknown — Check · [W8 quiz · OP@QUIZ-08//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · explain · Explain a correct total with a wrong split · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Check · [W4 quiz · OP@QUIZ-04//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Infer the responsible mount · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Distinguish missing authentication from denied ownership · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W7 quiz · OP@QUIZ-07//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Identify the incorrect decision in a breakpoint trace · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Practice · [W7 lecture · ACT@PLAN-07//forecast-counts](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **Unknown mapping** · `CMP:trace-behavior` · level unknown — Check · [W8 quiz · OP@QUIZ-08//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · explain · Explain a correct total with a wrong split · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · [design/competencies/cmp/diagnose-discrepancy.md#L12-L18](../../../../design/competencies/cmp/diagnose-discrepancy.md#L12-L18)
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace the session through the request · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned<br>Check · [W7 quiz · OP@QUIZ-07//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Trace handler to service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Practice · [W7 lab · OP@LAB-07//EX-01//ACT:start//reload-and-match](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-01//CHECK:baseline-check//match-request](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:evaluate-check` · level unknown — Check · [W8 quiz · OP@QUIZ-08//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply · Select an input distinguishing two counting rules · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
- **Prior weeks** · `CONCEPT@TOPIC:testing//test-oracle` · apply — Check · [W8 quiz · OP@QUIZ-08//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply · Select an input distinguishing two counting rules · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · [design/competencies/cmp/evaluate-check.md#L12-L20](../../../../design/competencies/cmp/evaluate-check.md#L12-L20)
  - Earlier weeks — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case](../../../../lectures/lecture-07/session.ncl) · planned · independent · changed case · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lab · OP@LAB-07//EX-04//ACT:choose//choose-pair-predict](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Record whether the two-B example supplied the decision.<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:repeat-demo//predict-counts](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:explain-transformation` · level unknown — Check · [W8 quiz · OP@QUIZ-08//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply · Predict the branch for a valid vote · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Check · [W2 quiz · OP@QUIZ-02//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Predict a supplied input’s result · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned<br>Check · [W7 quiz · OP@QUIZ-07//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Predict the valid vote branch · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown earlier action** · `CONCEPT@TOPIC:integration//ci-outcome` · recognize — Introduction · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:integration//ci-outcome · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · [design/competencies/cmp/interpret-ci-run.md#L12-L18](../../../../design/competencies/cmp/interpret-ci-run.md#L12-L18)
  - Action unknown — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.

## Exercise checkpoints

### 1. Run the baseline tests

Incomplete checkpoint.
This draft has no questions yet.

### 2. Read the passing workflow

Incomplete checkpoint.
This draft has no questions yet.

### 3. Test each choice

Incomplete checkpoint.
This draft has no questions yet.

### 4. Compare the candidate repairs

Incomplete checkpoint.
This draft has no questions yet.
