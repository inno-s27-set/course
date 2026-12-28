<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-10/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-10 · Week 10

[Week 10](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-06](../PLAN-06/README.md), [PLAN-07](../PLAN-07/README.md), [PLAN-08](../PLAN-08/README.md)

Quiz — QUIZ-10

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-10//EX-01 · 1.
  Complete the final quiz](brief.md#exlab-10ex-01), [EX@LAB-10//EX-02 · 2.
  Verify the exam workspace](brief.md#exlab-10ex-02), [EX@LAB-10//EX-03 · 3.
  Investigate the failure](brief.md#exlab-10ex-03), [EX@LAB-10//EX-04 · 4.
  Justify and submit a repair](brief.md#exlab-10ex-04)
- [Private TA guide](../../../../labs/lab-10/TA.md)
- [Exam instructions](../../../assessment/exam.md)

## Lecture · 90 min

> **Problem.**
> The familiar poll 17 case returns: Ana votes A, Ben votes A, Ana changes to B, Mira closes the poll, and poll 18 stays untouched.
> The result reports two A and zero B instead of one each, although the stored choices show the latest choice of Ana as B.
> Only the latest accepted choice per voter in poll 17 counts, so the result is one A and one B, zeros included.
> This is the Lab 10 investigation: separate a faulty tally from a lost switch, test both candidate repairs, and justify the choice.

Revisit one incident and compare two earlier choices under changed constraints.
Explain which benefit is lost and which cost remains.
Reproduce the failure and the single-A comparison case from the same faulty revision and seed, match the response to its log event by request ID, and predict what each candidate repair returns before running it.
Choose an input that distinguishes the candidates -- a lone A vote separates the correct tally from a repair that special-cases two votes -- then verify the chosen repair against FR-005 on both original cases and report predictions, observations and limits.

## Lab · 180 min

- 15 min — 1.
  Complete the final quiz
- 15 min — 2.
  Verify the exam workspace
- 75 min — 3.
  Investigate the failure
- 75 min — 4.
  Justify and submit a repair

## Weekly intent and evidence

Compare the [plan](plan.ncl) with mapped opportunities.
Only exact actions and levels match.
Assumptions and checks establish no individual attainment.
Missing checks invite review only.

### Assumed on entry

Undecided — knowledge, competencies, tools.

- Background · CMP:trace-behavior — Prior handler investigation expected.
  No diagnostic of independent boundary selection. ([design/plans/plan/PLAN-10/plan.ncl · requires, check](../../../../design/plans/plan/PLAN-10/plan.ncl)).
  Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.<br>Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace the session through the request · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned<br>Check · [W7 quiz · OP@QUIZ-07//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Trace handler to service · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.<br>Practice · [W7 lab · OP@LAB-07//EX-01//ACT:start//reload-and-match](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Startup and reset commands.<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-01//CHECK:baseline-check//match-request](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided<br>Introduction · [W9 lecture · PLAN-09/lecture](../../../../lectures/lecture-09/session.ncl) · planned
- Background · CMP:evaluate-repairs — Earlier counting and quality practice precede the workshop.
  Supplied examples do not establish independent case design. ([design/plans/plan/PLAN-10/plan.ncl · requires, outcomes.expected.scope](../../../../design/plans/plan/PLAN-10/plan.ncl)).
  Earlier weeks — Check · [W9 quiz · OP@QUIZ-09//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Select the repair supported by the tests · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.

### Expected and scheduled outcomes

Justify the repair choice and verify the original failure and the working comparison independently.
Work individually under supervision with working source, fault changes, both repairs, supplied references and conventional tools.
No AI assistance, peer help or sharing exam work.
Undecided — knowledge, tools.

Introductions include demonstrations.
Incidental tool use earns no practice credit.

- **[Expected](plan.ncl)** · `LVL@CMP:evaluate-repairs//verify-selection/intermediate` · No mapped introduction or practice or check
- **Unknown mapping** · `CMP:trace-behavior` · level unknown
  - Check · [W10 quiz · OP@QUIZ-10//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-10.ncl) · quiz-start · planned · independent · apply · Trace related events across services · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:reconcile-metric` · level unknown
  - Check · [W10 quiz · OP@QUIZ-10//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-10.ncl) · quiz-start · planned · independent · apply · Count distinct failed requests · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
  - Check · [W10 quiz · OP@QUIZ-10//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-10.ncl) · quiz-start · planned · independent · explain · Explain dashboard and log disagreement · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:judge-compliance` · level unknown
  - Check · [W10 quiz · OP@QUIZ-10//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-10.ncl) · quiz-start · planned · independent · apply · Judge the reliability claim from a load trial · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
  - Introduction · [W10 lecture · PLAN-10/lecture](../../../../lectures/lecture-10/session.ncl) · planned
- **Unknown mapping** · `CMP:interpret-ci-run` · level unknown
  - Check · [W10 quiz · OP@QUIZ-10//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-10.ncl) · quiz-start · planned · independent · apply · Identify the journeys executed by CI · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:reproduce-discrepancy` · level unknown
  - Introduction · [W10 lecture · PLAN-10/lecture](../../../../lectures/lecture-10/session.ncl) · planned
- **Unknown mapping** · `CMP:diagnose-discrepancy` · level unknown
  - Introduction · [W10 lecture · PLAN-10/lecture](../../../../lectures/lecture-10/session.ncl) · planned
- **Unknown mapping** · `CMP:evaluate-repairs` · level unknown
  - Introduction · [W10 lecture · PLAN-10/lecture](../../../../lectures/lecture-10/session.ncl) · planned
- **Unknown mapping** · `CMP:evaluate-check` · level unknown
  - Introduction · [W10 lecture · PLAN-10/lecture](../../../../lectures/lecture-10/session.ncl) · planned
- **Unknown mapping** · `CMP:communicate-evidence` · level unknown
  - Introduction · [W10 lecture · PLAN-10/lecture](../../../../lectures/lecture-10/session.ncl) · planned
- **Unknown mapping** · `PRIN@TOPIC:database//latest-accepted-update` · action unknown
  - Introduction · [W10 lecture · PLAN-10/lecture](../../../../lectures/lecture-10/session.ncl) · planned
- **Incidental only** · `TOOL@TOPIC:integration//git`
  - Incidental use · [W10 lecture · PLAN-10/lecture](../../../../lectures/lecture-10/session.ncl) · planned
- **Incidental only** · `TOOL@TOPIC:containers/storage//docker-compose`
  - Incidental use · [W10 lecture · PLAN-10/lecture](../../../../lectures/lecture-10/session.ncl) · planned
- **Incidental only** · `TOOL@TOPIC:database//psql`
  - Incidental use · [W10 lecture · PLAN-10/lecture](../../../../lectures/lecture-10/session.ncl) · planned
- **Incidental only** · `TOOL@TOPIC:observability//openobserve`
  - Incidental use · [W10 lecture · PLAN-10/lecture](../../../../lectures/lecture-10/session.ncl) · planned

### Preparation before use

Compare the first use of each demand under the stated guidance.
Unordered uses remain separate.
Checks never supply preparation.
Unsupported means no suitable preparation or assumption is mapped.
Missing evidence leaves [preparation](../../../coverage.md#findings) unknown.

- **Unknown mapping** · `CMP:trace-behavior` · level unknown — Check · [W10 quiz · OP@QUIZ-10//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-10.ncl) · quiz-start · planned · independent · apply · Trace related events across services · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace the session through the request · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned<br>Check · [W7 quiz · OP@QUIZ-07//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Trace handler to service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Practice · [W7 lab · OP@LAB-07//EX-01//ACT:start//reload-and-match](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Startup and reset commands.<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-01//CHECK:baseline-check//match-request](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided<br>Introduction · [W9 lecture · PLAN-09/lecture](../../../../lectures/lecture-09/session.ncl) · planned
- **Unknown mapping** · `CMP:reconcile-metric` · level unknown — Check · [W10 quiz · OP@QUIZ-10//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-10.ncl) · quiz-start · planned · independent · apply · Count distinct failed requests · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W7 lecture · ACT@PLAN-07//group](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.<br>Check · [W8 quiz · OP@QUIZ-08//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply · Compute per-choice counts after a switch · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W9 lecture · PLAN-09/lecture](../../../../lectures/lecture-09/session.ncl) · planned
- **Unknown mapping** · `Identify the counting unit and group its records by ID` — Check · [W10 quiz · OP@QUIZ-10//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-10.ncl) · quiz-start · planned · independent · apply · Count distinct failed requests · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · [design/competencies/cmp/reconcile-metric.md#L12-L18](../../../../design/competencies/cmp/reconcile-metric.md#L12-L18)
- **Unknown mapping** · `Identify the counting unit and group its records by ID` — Check · [W10 quiz · OP@QUIZ-10//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-10.ncl) · quiz-start · planned · independent · explain · Explain dashboard and log disagreement · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · [design/competencies/cmp/reconcile-metric.md#L12-L18](../../../../design/competencies/cmp/reconcile-metric.md#L12-L18)
- **Unknown mapping** · `CMP:reconcile-metric` · level unknown — Check · [W10 quiz · OP@QUIZ-10//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-10.ncl) · quiz-start · planned · independent · explain · Explain dashboard and log disagreement · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W7 lecture · ACT@PLAN-07//group](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.<br>Check · [W8 quiz · OP@QUIZ-08//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply · Compute per-choice counts after a switch · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W9 lecture · PLAN-09/lecture](../../../../lectures/lecture-09/session.ncl) · planned
- **Unknown mapping** · `CMP:judge-compliance` · level unknown — Check · [W10 quiz · OP@QUIZ-10//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-10.ncl) · quiz-start · planned · independent · apply · Judge the reliability claim from a load trial · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Check · [W9 quiz · OP@QUIZ-09//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Judge release acceptance against supplied criteria · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:interpret-ci-run` · level unknown — Check · [W10 quiz · OP@QUIZ-10//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-10.ncl) · quiz-start · planned · independent · apply · Identify the journeys executed by CI · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Check · [W3 quiz · OP@QUIZ-03//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · recognize · Identify the tested revision · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned<br>Check · [W9 quiz · OP@QUIZ-09//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply · Determine which journeys ran · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown earlier action** · `CONCEPT@TOPIC:integration//ci-outcome` · recognize — Check · [W10 quiz · OP@QUIZ-10//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-10.ncl) · quiz-start · planned · independent · apply · Identify the journeys executed by CI · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:integration//ci-outcome · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · [design/competencies/cmp/interpret-ci-run.md#L12-L18](../../../../design/competencies/cmp/interpret-ci-run.md#L12-L18)
  - Action unknown — Introduction · [W2 lecture · OP@PLAN-02//ACT:prepare-change//prepare-change](../../../../lectures/lecture-02/session.ncl) · planned · Mark event, ref, checkout and executed command.
- **Unknown mapping** · `CMP:trace-behavior` · level unknown — Introduction · [W10 lecture · PLAN-10/lecture](../../../../lectures/lecture-10/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · [design/competencies/cmp/diagnose-discrepancy.md#L12-L18](../../../../design/competencies/cmp/diagnose-discrepancy.md#L12-L18)
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace the session through the request · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned<br>Check · [W7 quiz · OP@QUIZ-07//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Trace handler to service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Practice · [W7 lab · OP@LAB-07//EX-01//ACT:start//reload-and-match](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Startup and reset commands.<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-01//CHECK:baseline-check//match-request](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided<br>Introduction · [W9 lecture · PLAN-09/lecture](../../../../lectures/lecture-09/session.ncl) · planned
  - Earlier this week — Check · [W10 quiz · OP@QUIZ-10//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-10.ncl) · quiz-start · planned · independent · apply · Trace related events across services · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Prior weeks** · `CONCEPT@TOPIC:testing//test-oracle` · apply — Introduction · [W10 lecture · PLAN-10/lecture](../../../../lectures/lecture-10/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · [design/competencies/cmp/evaluate-check.md#L12-L20](../../../../design/competencies/cmp/evaluate-check.md#L12-L20)
  - Earlier weeks — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case](../../../../lectures/lecture-07/session.ncl) · planned · independent · changed case · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lab · OP@LAB-07//EX-04//ACT:choose//choose-pair-predict](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Worked two-B case available.<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:repeat-demo//predict-counts](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown earlier action** · `CONCEPT@TOPIC:database//current-state-and-event-history` · explain — Introduction · [W10 lecture · PLAN-10/lecture](../../../../lectures/lecture-10/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · [wiki/database.md#latest-accepted-update](../../../../wiki/database.md#latest-accepted-update)
  - Action unknown — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//history](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.<br>Practice · [W7 lecture · ACT@PLAN-07//history](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.<br>Introduction · [W7 lecture · ACT@PLAN-07//group](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.

## Exercise checkpoints

### 1. Complete the final quiz

Incomplete checkpoint.
This draft has no questions yet.

### 2. Verify the exam workspace

Incomplete checkpoint.
This draft has no questions yet.

### 3. Investigate the failure

Incomplete checkpoint.
This draft has no questions yet.

### 4. Justify and submit a repair

Incomplete checkpoint.
This draft has no questions yet.
