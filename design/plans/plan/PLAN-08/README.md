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
- [Private TA guide](../../../../labs/lab-08/TA.md)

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
  Earlier weeks — None mapped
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
- **Additional** · `PRIN@TOPIC:database//latest-accepted-update` · apply
  - Check · [W8 quiz · OP@QUIZ-08//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply
- **Additional** · `PRIN@TOPIC:database//moving-preserves-total` · apply
  - Check · [W8 quiz · OP@QUIZ-08//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply
- **Additional** · `PRIN@TOPIC:database//moving-preserves-total` · explain
  - Check · [W8 quiz · OP@QUIZ-08//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · explain
- **Unknown mapping** · `CONCEPT@TOPIC:testing//test-oracle` · action unknown
  - Introduction · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
- **Unknown mapping** · `CONCEPT@TOPIC:testing//measurement-boundary` · action unknown
  - Introduction · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
- **Unknown mapping** · `CMP:evaluate-check` · level unknown
  - Introduction · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
- **Unknown mapping** · `CMP:interpret-ci-run` · level unknown
  - Introduction · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
- **Incidental only** · `TOOL@TOPIC:integration//github-actions`
  - Incidental use · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
- **Undecided** · `TOOL@TOPIC:testing//pytest`
  - Demonstration · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
- **Unknown indicator level** · [W8 quiz · CHECK@QUIZ-08//q4](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · planned · independent
- **Unknown indicator level** · [W8 quiz · CHECK@QUIZ-08//q5](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · planned · independent

### Preparation before use

Compare the first use of each demand under the stated guidance.
Unordered uses remain separate.
Checks never supply preparation.
Unsupported means no suitable preparation or assumption is mapped.
Missing evidence leaves [preparation](../../../coverage.md#findings) unknown.

- **Unknown decision scope** · `PRIN@TOPIC:database//latest-accepted-update` · apply — Check · [W8 quiz · OP@QUIZ-08//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply
  - Earlier weeks — Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.<br>Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Check · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W7 lecture · OP@PLAN-07//ACT:history//tally-updates-separately](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.<br>Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent
- **Unknown earlier action** · `CONCEPT@TOPIC:database//current-state-and-event-history` · explain — Check · [W8 quiz · OP@QUIZ-08//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · [wiki/database.md#latest-accepted-update](../../../../wiki/database.md#latest-accepted-update)
  - Action unknown — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//history](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.<br>Practice · [W7 lecture · ACT@PLAN-07//history](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.<br>Introduction · [W7 lecture · ACT@PLAN-07//group](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.
- **Unknown decision scope** · `PRIN@TOPIC:database//moving-preserves-total` · apply — Check · [W8 quiz · OP@QUIZ-08//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply
  - Earlier weeks — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **Unknown decision scope** · `PRIN@TOPIC:database//moving-preserves-total` · explain — Check · [W8 quiz · OP@QUIZ-08//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · explain
- **Prior weeks** · `CONCEPT@TOPIC:testing//test-oracle` · apply — Introduction · [W8 lecture · PLAN-08/lecture](../../../../lectures/lecture-08/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · [design/competencies/cmp/evaluate-check.md#L12-L20](../../../../design/competencies/cmp/evaluate-check.md#L12-L20)
  - Earlier weeks — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case](../../../../lectures/lecture-07/session.ncl) · planned · independent · changed case · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lab · OP@LAB-07//EX-04//ACT:choose//choose-pair-predict](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:repeat-demo//predict-counts](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided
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
