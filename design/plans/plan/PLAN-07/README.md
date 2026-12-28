<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-07/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-07 · Week 7

[Week 7](../../README.md) · [Edit plan](plan.ncl)

## Overview

Prerequisites — [PLAN-06](../PLAN-06/README.md), [PLAN-03](../PLAN-03/README.md)

Quiz — QUIZ-07

Exercises 1 and 2 verify the app and trace a vote.
Exercise 3 models two faults without changing it.
Exercise 4 compares functions on independent inputs.
See the [pilot decisions and gaps](../../../curriculum/week-7.md).

See the [instructor guide](#instructor-guide), [operations and tools](#operations-and-tools), [weekly learning outcomes](#weekly-learning-outcomes) and [assessment coverage](#assessment-coverage).

### Teaching materials

- Implementation — [Instructor brief](brief.md)
- Lab exercises — [EX@LAB-07//EX-01 · 1.
  Run and verify the application](brief.md#exlab-07ex-01), [EX@LAB-07//EX-02 · 2.
  Change a vote](brief.md#exlab-07ex-02), [EX@LAB-07//EX-03 · 3.
  Explain two wrong results](brief.md#exlab-07ex-03), [EX@LAB-07//EX-04 · 4.
  Compare two repairs](brief.md#exlab-07ex-04)

## Lecture · 90 min

Can the total be right when the choices are wrong?

> **Problem.**
> In poll 41, voter 8 chose A and voter 9 chose B.
> Voter 9 switches to A and receives confirmation.
> The results still show one vote for A and one for B.
> Only the latest choice counts, so A should have two votes and B none.
> The teacher sees a tie instead of a unanimous result.
> Checking the total alone would miss the error.

Compare a history of accepted votes with a view of current choices.
Predict both counts before grouping by choice within one poll.

## Lab · 180 min

Allow 80 minutes for the [shared routine](../../../curriculum/scope.md#student-and-staff-time).

- 10 min — 1.
  Run and verify the application
- 35 min — 2.
  Change a vote
- 30 min — 3.
  Explain two wrong results
- 25 min — 4.
  Compare two repairs

## Weekly intent and evidence

Compare the [plan](plan.ncl) with mapped opportunities.
Only exact actions and levels match.
Assumptions and checks establish no individual attainment.
Missing checks invite review only.

### Assumed on entry

Undecided — knowledge, competencies, tools.

- Background · CMP:trace-behavior — Prior request correlation and persistence practice expected. ([design/plans/plan/PLAN-07/plan.ncl · inputs.assumed.background](../../../../design/plans/plan/PLAN-07/plan.ncl)).
  Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.<br>Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace the session through the request · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned
- Background · CMP:locate-code — First attempt before hints.
  Week 6 asks for handler location without verifying unaided route matching. ([design/curriculum/week-7.md#L18-L36](../../../../design/curriculum/week-7.md#L18-L36)).
  Earlier weeks — Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned

### Expected and scheduled outcomes

Predict the tally for another poll, adapt the supplied filter and explain what the original check missed.
Adapt supplied filters and interpret a supplied join.
Keep the replay local.
No patch deployment, debugger inspection or schema design is scheduled.
Undecided — tools.

Introductions include demonstrations.
Incidental tool use earns no practice credit.

- **[Expected](plan.ncl)** · `PRIN@TOPIC:database//latest-accepted-update` · apply · No mapped introduction or check
  - Practice · [W7 lecture · OP@PLAN-07//ACT:history//tally-updates-separately](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.
  - Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · Attempt individually.
    Record progress at ten minutes or the first hint.
- **[Expected](plan.ncl)** · `PRIN@TOPIC:database//moving-preserves-total` · apply · No mapped introduction or check
  - Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **[Expected](plan.ncl)** · `LVL@CMP:inspect-stored-state//compare-rows/intermediate` · No mapped introduction or check
  - Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//adapt-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · changed case · Supply the two-column lookup for Ben in poll 17 and ask for Ana’s row.
  - Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//repeat-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · Attempt individually.
    Record progress at ten minutes or the first hint.
- **Unknown mapping** · `CMP:explain-transformation` · level unknown
  - Check · [W7 quiz · OP@QUIZ-07//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Predict the valid vote branch · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:locate-code` · level unknown
  - Check · [W7 quiz · OP@QUIZ-07//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Choose a caller argument inspection point · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:trace-behavior` · level unknown
  - Check · [W7 quiz · OP@QUIZ-07//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Trace handler to service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
  - Practice · [W7 lab · OP@LAB-07//EX-01//ACT:start//reload-and-match](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-01//CHECK:baseline-check//match-request](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:diagnose-discrepancy` · level unknown
  - Check · [W7 quiz · OP@QUIZ-07//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Identify the incorrect decision in a breakpoint trace · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
  - Practice · [W7 lecture · ACT@PLAN-07//forecast-counts](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **Unknown mapping** · `CMP:verify-access-rule` · level unknown
  - Check · [W7 quiz · OP@QUIZ-07//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Apply an ownership rule · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Undecided** · `TOOL@TOPIC:database//pgadmin`
  - Demonstration · [W7 lecture · PLAN-07/lecture](../../../../lectures/lecture-07/session.ncl) · planned
  - Demonstration · [W7 lecture · OP@PLAN-07//ACT:keys//match-voter-account](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.
  - Demonstration · [W7 lecture · OP@PLAN-07//ACT:lookup//filter-choices](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.
  - Demonstration · [W7 lecture · OP@PLAN-07//ACT:lookup//join-accounts](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.
  - Demonstration · [W7 lecture · OP@PLAN-07//ACT:lookup//rerun-after-switch](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.
  - Demonstration · [W7 lecture · OP@PLAN-07//ACT:group//group-before-after](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.
- **Unknown mapping** · `CONCEPT@TOPIC:database//composite-key` · action unknown
  - Introduction · [W7 lecture · ACT@PLAN-07//keys](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.
  - Introduction · [W7 lecture · OP@PLAN-07//ACT:keys//match-voter-account](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.
  - Practice · [W7 lecture · ACT@PLAN-07//identify](../../../../lectures/lecture-07/session.ncl) · planned · guided · Show two accounts with the same display name.
    Ask for a reason before revealing the key.
- **Additional** · `CONCEPT@TOPIC:database//composite-key` · apply
  - Practice · [W7 lecture · OP@PLAN-07//ACT:identify//mark-affected-row](../../../../lectures/lecture-07/session.ncl) · planned · guided · Show two accounts with the same display name.
    Ask for a reason before revealing the key.
- **Additional** · `CONCEPT@TOPIC:database//composite-key` · explain
  - Practice · [W7 lecture · OP@PLAN-07//ACT:identify//mark-affected-row](../../../../lectures/lecture-07/session.ncl) · planned · guided · Show two accounts with the same display name.
    Ask for a reason before revealing the key.
- **Unknown mapping** · `CONCEPT@TOPIC:database//current-state-and-event-history` · action unknown
  - Practice · [W7 lecture · ACT@PLAN-07//history](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.
  - Introduction · [W7 lecture · ACT@PLAN-07//group](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.
- **Unknown mapping** · `PRIN@TOPIC:database//latest-accepted-update` · action unknown
  - Practice · [W7 lecture · ACT@PLAN-07//history](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.
- **Additional** · `CONCEPT@TOPIC:database//current-state-and-event-history` · apply
  - Practice · [W7 lecture · OP@PLAN-07//ACT:history//tally-updates-separately](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.
- **Unknown mapping** · `CMP:inspect-stored-state` · level unknown
  - Introduction · [W7 lecture · ACT@PLAN-07//lookup](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.
  - Introduction · [W7 lecture · OP@PLAN-07//ACT:lookup//join-accounts](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.
  - Practice · [W7 lab · ACT@LAB-07//EX-02//inspect](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · Attempt individually.
    Record progress at ten minutes or the first hint.
- **Additional** · `LVL@CMP:inspect-stored-state//select-record/basic`
  - Introduction · [W7 lecture · OP@PLAN-07//ACT:lookup//filter-choices](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.
- **Additional** · `LVL@CMP:inspect-stored-state//compare-rows/basic`
  - Introduction · [W7 lecture · OP@PLAN-07//ACT:lookup//rerun-after-switch](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.
  - Practice · [W7 lab · OP@LAB-07//EX-02//ACT:join//join-accounts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Offer missing steps after recording the first attempt.
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-02//CHECK:filter-demo//compare-choices](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:reconcile-metric` · level unknown
  - Introduction · [W7 lecture · ACT@PLAN-07//group](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.
- **Unknown mapping** · `PRIN@TOPIC:database//moving-preserves-total` · action unknown
  - Introduction · [W7 lecture · ACT@PLAN-07//group](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.
  - Practice · [W7 lecture · ACT@PLAN-07//forecast-counts](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **Additional** · `LVL@CMP:reconcile-metric//match-population/basic`
  - Introduction · [W7 lecture · OP@PLAN-07//ACT:group//group-before-after](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.
  - Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//group-filtered-choices](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the grouping query and replay.
    Ask for predictions before revealing output.
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-03//CHECK:replay-demo//compare-inputs](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Unknown mapping** · `CONCEPT@TOPIC:testing//test-oracle` · action unknown
  - Practice · [W7 lecture · ACT@PLAN-07//forecast-counts](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **Additional** · `CONCEPT@TOPIC:testing//test-oracle` · apply
  - Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
  - Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case](../../../../lectures/lecture-07/session.ncl) · planned · independent · changed case · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
  - Practice · [W7 lab · OP@LAB-07//EX-04//ACT:choose//choose-pair-predict](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Record whether the two-B example supplied the decision.
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:repeat-demo//predict-counts](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Additional** · `LVL@CMP:diagnose-discrepancy//explain-mechanism/basic`
  - Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//trace-divergence](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
  - Practice · [W7 lab · OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Ask for a reason to revise the preferred explanation.
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-03//CHECK:replay-demo//compare-tallies](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Additional** · `LVL@CMP:evaluate-check//find-escape/basic`
  - Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case](../../../../lectures/lecture-07/session.ncl) · planned · independent · changed case · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:repeat-demo//compare-candidates](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:claim//bound-claim](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guidance unknown
- **Incidental only** · `TOOL@TOPIC:integration//git`
  - Incidental use · [W7 lab · OP@LAB-07//EX-01//ACT:start//start-and-launch](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.
  - Incidental use · [W7 lab · OP@LAB-07//EX-03//ACT:compare//record-replay-inputs](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the grouping query and replay.
    Ask for predictions before revealing output.
  - Incidental use · [W7 lab · OP@LAB-07//EX-04//ACT:judge//run-both-functions](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Ask for a verdict against the rule for each candidate.
  - Incidental use · [W7 lab · OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Ask for a verdict against the rule for each candidate.
  - Incidental use · [W7 lab · OP@LAB-07//EX-04//ACT:vary//predict-partner-output](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Record any suggestion that supplied the check.
- **Incidental only** · `TOOL@TOPIC:containers/storage//docker-compose`
  - Incidental use · [W7 lab · OP@LAB-07//EX-01//ACT:start//start-and-launch](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.
- **Incidental only** · `TOOL@TOPIC:python//uv`
  - Incidental use · [W7 lab · OP@LAB-07//EX-01//ACT:start//start-and-launch](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.
  - Incidental use · [W7 lab · OP@LAB-07//EX-03//ACT:compare//record-replay-inputs](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the grouping query and replay.
    Ask for predictions before revealing output.
  - Incidental use · [W7 lab · OP@LAB-07//EX-04//ACT:judge//run-both-functions](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Ask for a verdict against the rule for each candidate.
  - Incidental use · [W7 lab · OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Ask for a verdict against the rule for each candidate.
  - Incidental use · [W7 lab · OP@LAB-07//EX-04//ACT:vary//predict-partner-output](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Record any suggestion that supplied the check.
- **Incidental only** · `TOOL@TOPIC:devshell//pnpm`
  - Incidental use · [W7 lab · OP@LAB-07//EX-01//ACT:start//start-and-launch](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.
- **Unknown mapping** · `CMP:run-known-revision` · level unknown
  - Practice · [W7 lab · OP@LAB-07//EX-01//ACT:start//start-and-launch](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.
  - Practice · [W7 lab · OP@LAB-07//EX-01//ACT:start//reload-and-match](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-01//CHECK:baseline-check//show-polls](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided
- **Incidental only** · `TOOL@TOPIC:browser//browser-devtools`
  - Incidental use · [W7 lab · OP@LAB-07//EX-01//ACT:start//reload-and-match](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.
  - Incidental use · [W7 lab checkpoint · OP@LAB-07//EX-01//CHECK:baseline-check//match-request](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Incidental use · [W7 lab · OP@LAB-07//EX-02//ACT:join//match-request-id](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Offer missing steps after recording the first attempt.
  - Incidental use · [W7 lab · OP@LAB-07//EX-02//ACT:page//compare-displayed-counts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Check the active account and closure state before interpreting the display.
  - Incidental use · [W7 lab checkpoint · OP@LAB-07//EX-02//CHECK:filter-demo//match-switch](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Incidental use · [W7 lab · OP@LAB-07//EX-03//ACT:explain//compare-live-with-replay](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Ask for a reason to revise the preferred explanation.
- **Incidental only** · `TOOL@TOPIC:shell//terminal-and-shell`
  - Incidental use · [W7 lab · OP@LAB-07//EX-01//ACT:start//reload-and-match](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.
  - Incidental use · [W7 lab checkpoint · OP@LAB-07//EX-01//CHECK:baseline-check//match-request](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Incidental use · [W7 lab · OP@LAB-07//EX-02//ACT:join//match-request-id](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Offer missing steps after recording the first attempt.
  - Incidental use · [W7 lab checkpoint · OP@LAB-07//EX-02//CHECK:filter-demo//match-switch](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **Incidental only** · `TOOL@TOPIC:browser//browser`
  - Incidental use · [W7 lab checkpoint · OP@LAB-07//EX-01//CHECK:baseline-check//show-polls](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Incidental use · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//capture-switch](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · Attempt individually.
    Record progress at ten minutes or the first hint.
  - Incidental use · [W7 lab · OP@LAB-07//EX-02//ACT:page//refresh-personal-choice](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · Check the active account and closure state before interpreting the display.
  - Incidental use · [W7 lab · OP@LAB-07//EX-02//ACT:page//close-and-switch-user](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · Check the active account and closure state before interpreting the display.
  - Incidental use · [W7 lab · OP@LAB-07//EX-02//ACT:page//compare-displayed-counts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Check the active account and closure state before interpreting the display.
  - Incidental use · [W7 lab · OP@LAB-07//EX-03//ACT:explain//compare-live-with-replay](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Ask for a reason to revise the preferred explanation.
- **Undecided** · `TOOL@TOPIC:database//psql`
  - Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//adapt-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · changed case · Supply the two-column lookup for Ben in poll 17 and ask for Ana’s row.
  - Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//save-choices](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · Attempt individually.
    Record progress at ten minutes or the first hint.
  - Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//repeat-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · Attempt individually.
    Record progress at ten minutes or the first hint.
  - Practice · [W7 lab · OP@LAB-07//EX-02//ACT:join//join-accounts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · Offer missing steps after recording the first attempt.
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-02//CHECK:filter-demo//compare-choices](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//group-filtered-choices](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the grouping query and replay.
    Ask for predictions before revealing output.
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-03//CHECK:replay-demo//compare-inputs](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Additional** · `LVL@CMP:trace-behavior//match-events/basic`
  - Practice · [W7 lab · OP@LAB-07//EX-02//ACT:join//match-request-id](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Offer missing steps after recording the first attempt.
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-02//CHECK:filter-demo//match-switch](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **Incidental only** · `TOOL@TOPIC:devshell//vs-code`
  - Incidental use · [W7 lab · OP@LAB-07//EX-02//ACT:join//trace-handler-write](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Offer missing steps after recording the first attempt.
  - Incidental use · [W7 lab · OP@LAB-07//EX-02//ACT:page//follow-results-handler](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Check the active account and closure state before interpreting the display.
- **Additional** · `LVL@CMP:locate-code//find-handler/basic`
  - Practice · [W7 lab · OP@LAB-07//EX-02//ACT:join//trace-handler-write](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Offer missing steps after recording the first attempt.
- **Additional** · `LVL@CMP:locate-code//follow-calls/basic`
  - Practice · [W7 lab · OP@LAB-07//EX-02//ACT:page//follow-results-handler](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Check the active account and closure state before interpreting the display.
- **Additional** · `LVL@CMP:reconcile-metric//recompute-metric/basic`
  - Practice · [W7 lab · OP@LAB-07//EX-02//ACT:page//compare-displayed-counts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Check the active account and closure state before interpreting the display.
  - Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//predict-faulty-counts](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the grouping query and replay.
    Ask for predictions before revealing output.
  - Practice · [W7 lab · OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Ask for a reason to revise the preferred explanation.
- **Additional** · `PRIN@TOPIC:database//latest-accepted-update` · explain
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-02//CHECK:filter-demo//explain-counts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **Additional** · `LVL@CMP:diagnose-discrepancy//compare-causes/basic`
  - Practice · [W7 lab · OP@LAB-07//EX-03//ACT:predict//predict-stored-choice](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · independent · Collect the competing predictions before the replay.
- **Undecided** · `TOOL@TOPIC:python//python-interpreter`
  - Incidental use · [W7 lab · OP@LAB-07//EX-03//ACT:compare//record-replay-inputs](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the grouping query and replay.
    Ask for predictions before revealing output.
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-03//CHECK:replay-demo//compare-tallies](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Incidental use · [W7 lab · OP@LAB-07//EX-04//ACT:judge//run-both-functions](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Ask for a verdict against the rule for each candidate.
  - Incidental use · [W7 lab · OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Ask for a verdict against the rule for each candidate.
  - Incidental use · [W7 lab · OP@LAB-07//EX-04//ACT:vary//predict-partner-output](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Record any suggestion that supplied the check.
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:repeat-demo//compare-candidates](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Additional** · `LVL@CMP:trace-behavior//compare-trace/basic`
  - Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//record-replay-inputs](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the grouping query and replay.
    Ask for predictions before revealing output.
- **Additional** · `LVL@CMP:diagnose-discrepancy//challenge-explanation/basic`
  - Practice · [W7 lab · OP@LAB-07//EX-03//ACT:explain//compare-live-with-replay](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Ask for a reason to revise the preferred explanation.
- **Additional** · `LVL@CMP:evaluate-repairs//predict-patches/basic`
  - Practice · [W7 lab · OP@LAB-07//EX-04//ACT:choose//choose-pair-predict](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Record whether the two-B example supplied the decision.
- **Additional** · `LVL@CMP:evaluate-repairs//compare-runs/basic`
  - Practice · [W7 lab · OP@LAB-07//EX-04//ACT:judge//run-both-functions](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Ask for a verdict against the rule for each candidate.
- **Additional** · `LVL@CMP:evaluate-repairs//judge-criteria/basic`
  - Practice · [W7 lab · OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Ask for a verdict against the rule for each candidate.
- **Additional** · `LVL@CMP:judge-compliance//judge-observations/basic`
  - Practice · [W7 lab · OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Ask for a verdict against the rule for each candidate.
- **Additional** · `LVL@CMP:evaluate-check//strengthen-check/basic`
  - Practice · [W7 lab · OP@LAB-07//EX-04//ACT:vary//predict-partner-output](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Record any suggestion that supplied the check.
- **Additional** · `CONCEPT@TOPIC:testing//test-oracle` · explain
  - Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:claim//bound-claim](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guidance unknown
- **Unknown indicator level** · [W7 lab checkpoint · CHECK@LAB-07//EX-01//baseline-check](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided

### Preparation before use

Compare the first use of each demand under the stated guidance.
Unordered uses remain separate.
Checks never supply preparation.
Unsupported means no suitable preparation or assumption is mapped.
Missing evidence leaves [preparation](../../../coverage.md#findings) unknown.

- **Unknown mapping** · `CMP:explain-transformation` · level unknown — Check · [W7 quiz · OP@QUIZ-07//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Predict the valid vote branch · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Check · [W2 quiz · OP@QUIZ-02//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Predict a supplied input’s result · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned
- **Unknown mapping** · `CMP:locate-code` · level unknown — Check · [W7 quiz · OP@QUIZ-07//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Choose a caller argument inspection point · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned
- **Unknown mapping** · `Follow calls from an entry point to the responsible operation` — Check · [W7 quiz · OP@QUIZ-07//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Choose a caller argument inspection point · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · [design/competencies/cmp/locate-code.md#L12-L18](../../../../design/competencies/cmp/locate-code.md#L12-L18)
- **Unknown mapping** · `CMP:trace-behavior` · level unknown — Check · [W7 quiz · OP@QUIZ-07//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Trace handler to service · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace the session through the request · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned
- **Unknown mapping** · `CMP:diagnose-discrepancy` · level unknown — Check · [W7 quiz · OP@QUIZ-07//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Identify the incorrect decision in a breakpoint trace · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Check · [W4 quiz · OP@QUIZ-04//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Infer the responsible mount · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Distinguish missing authentication from denied ownership · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:trace-behavior` · level unknown — Check · [W7 quiz · OP@QUIZ-07//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Identify the incorrect decision in a breakpoint trace · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · [design/competencies/cmp/diagnose-discrepancy.md#L12-L18](../../../../design/competencies/cmp/diagnose-discrepancy.md#L12-L18)
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace the session through the request · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned
- **Unknown mapping** · `CMP:verify-access-rule` · level unknown — Check · [W7 quiz · OP@QUIZ-07//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Apply an ownership rule · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - Earlier weeks — Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Apply ownership to a request · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Select a case exposing excessive access · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown earlier action** · `CONCEPT@TOPIC:access//authorization` · apply — Check · [W7 quiz · OP@QUIZ-07//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Apply an ownership rule · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:access//authorization · apply · Choosing permitted and restricted controls requires applying the action and resource rule to each actor. · [design/competencies/cmp/verify-access-rule.md#L12-L18](../../../../design/competencies/cmp/verify-access-rule.md#L12-L18)
  - Action unknown — Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned
- **Unknown mapping** · `CONCEPT@TOPIC:database//composite-key` · action unknown — Practice · [W7 lecture · ACT@PLAN-07//identify](../../../../lectures/lecture-07/session.ncl) · planned · guided · Show two accounts with the same display name.
  Ask for a reason before revealing the key.
  - Earlier this week — Introduction · [W7 lecture · ACT@PLAN-07//keys](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>Introduction · [W7 lecture · OP@PLAN-07//ACT:keys//match-voter-account](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.
- **Unknown earlier action** · `CONCEPT@TOPIC:database//composite-key` · apply — Practice · [W7 lecture · OP@PLAN-07//ACT:identify//mark-affected-row](../../../../lectures/lecture-07/session.ncl) · planned · guided · Show two accounts with the same display name.
  Ask for a reason before revealing the key.
  - Action unknown — Introduction · [W7 lecture · ACT@PLAN-07//keys](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>Introduction · [W7 lecture · OP@PLAN-07//ACT:keys//match-voter-account](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>Practice · [W7 lecture · ACT@PLAN-07//identify](../../../../lectures/lecture-07/session.ncl) · planned · guided · Show two accounts with the same display name.
    Ask for a reason before revealing the key.
- **Unknown earlier action** · `CONCEPT@TOPIC:database//composite-key` · explain — Practice · [W7 lecture · OP@PLAN-07//ACT:identify//mark-affected-row](../../../../lectures/lecture-07/session.ncl) · planned · guided · Show two accounts with the same display name.
  Ask for a reason before revealing the key.
  - Action unknown — Introduction · [W7 lecture · ACT@PLAN-07//keys](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>Introduction · [W7 lecture · OP@PLAN-07//ACT:keys//match-voter-account](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>Practice · [W7 lecture · ACT@PLAN-07//identify](../../../../lectures/lecture-07/session.ncl) · planned · guided · Show two accounts with the same display name.
    Ask for a reason before revealing the key.
- **Unknown mapping** · `CONCEPT@TOPIC:database//current-state-and-event-history` · action unknown — Practice · [W7 lecture · ACT@PLAN-07//history](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
  Ask what information would be missing without the order.
  - Earlier weeks — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//history](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.
- **Unknown mapping** · `PRIN@TOPIC:database//latest-accepted-update` · action unknown — Practice · [W7 lecture · ACT@PLAN-07//history](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
  Ask what information would be missing without the order.
  - Earlier weeks — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.
- **Unknown earlier action** · `CONCEPT@TOPIC:database//current-state-and-event-history` · explain — Practice · [W7 lecture · ACT@PLAN-07//history](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
  Ask what information would be missing without the order.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · [wiki/database.md#latest-accepted-update](../../../../wiki/database.md#latest-accepted-update)
  - Action unknown — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//history](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.
- **Unknown earlier action** · `CONCEPT@TOPIC:database//current-state-and-event-history` · explain — Practice · [W7 lecture · OP@PLAN-07//ACT:history//tally-updates-separately](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
  Ask what information would be missing without the order.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · [wiki/database.md#latest-accepted-update](../../../../wiki/database.md#latest-accepted-update)
  - Action unknown — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//history](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.<br>Practice · [W7 lecture · ACT@PLAN-07//history](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.
- **Unknown earlier action** · `CONCEPT@TOPIC:database//current-state-and-event-history` · apply — Practice · [W7 lecture · OP@PLAN-07//ACT:history//tally-updates-separately](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
  Ask what information would be missing without the order.
  - Action unknown — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//history](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.<br>Practice · [W7 lecture · ACT@PLAN-07//history](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.
- **Prior weeks** · `PRIN@TOPIC:database//latest-accepted-update` · apply — Practice · [W7 lecture · OP@PLAN-07//ACT:history//tally-updates-separately](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
  Ask what information would be missing without the order.
  - Earlier weeks — Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.<br>Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Collect the trace before revealing the worked output.<br>Check · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.
- **Earlier in week** · `CONCEPT@TOPIC:database//composite-key` · apply — Requirement · [W7 lecture · OP@PLAN-07//ACT:lookup//filter-choices](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
  Show how to refresh after a committed change.
  - Earlier this week — Practice · [W7 lecture · OP@PLAN-07//ACT:identify//mark-affected-row](../../../../lectures/lecture-07/session.ncl) · planned · guided · Show two accounts with the same display name.
    Ask for a reason before revealing the key.
- **Unknown mapping** · `Identify the counting unit and group its records by ID` — Introduction · [W7 lecture · ACT@PLAN-07//group](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
  Ask which records would settle a dispute about an earlier vote.
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · [design/competencies/cmp/reconcile-metric.md#L12-L18](../../../../design/competencies/cmp/reconcile-metric.md#L12-L18)
- **Unknown mapping** · `CMP:diagnose-discrepancy` · level unknown — Practice · [W7 lecture · ACT@PLAN-07//forecast-counts](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed.
  - Earlier weeks — Check · [W4 quiz · OP@QUIZ-04//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Infer the responsible mount · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Distinguish missing authentication from denied ownership · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
  - Earlier this week — Check · [W7 quiz · OP@QUIZ-07//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Identify the incorrect decision in a breakpoint trace · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CONCEPT@TOPIC:testing//test-oracle` · action unknown — Practice · [W7 lecture · ACT@PLAN-07//forecast-counts](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **Unknown mapping** · `PRIN@TOPIC:database//moving-preserves-total` · action unknown — Practice · [W7 lecture · ACT@PLAN-07//forecast-counts](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed.
  - Earlier this week — Introduction · [W7 lecture · ACT@PLAN-07//group](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.
- **Unknown earlier action** · `CONCEPT@TOPIC:testing//test-oracle` · apply — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed.
  - Action unknown — Practice · [W7 lecture · ACT@PLAN-07//forecast-counts](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **Unknown earlier action** · `PRIN@TOPIC:database//moving-preserves-total` · apply — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed.
  - Action unknown — Introduction · [W7 lecture · ACT@PLAN-07//group](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.<br>Practice · [W7 lecture · ACT@PLAN-07//forecast-counts](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **Prior weeks** · `LVL@CMP:diagnose-discrepancy//explain-mechanism/basic` — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//trace-divergence](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed.
  - Earlier weeks — Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Check · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown case transfer** · `CONCEPT@TOPIC:testing//test-oracle` · apply — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case](../../../../lectures/lecture-07/session.ncl) · planned · independent · changed case · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed.
  - Earlier this week — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **Unsupported in mappings** · `LVL@CMP:evaluate-check//find-escape/basic` — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case](../../../../lectures/lecture-07/session.ncl) · planned · independent · changed case · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **Unknown mapping** · `CONCEPT@TOPIC:database//composite-key` · action unknown — Requirement · [W7 lab · EX@LAB-07//EX-02](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · entry · planned
  - Earlier this week — Introduction · [W7 lecture · ACT@PLAN-07//keys](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>Introduction · [W7 lecture · OP@PLAN-07//ACT:keys//match-voter-account](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>Practice · [W7 lecture · ACT@PLAN-07//identify](../../../../lectures/lecture-07/session.ncl) · planned · guided · Show two accounts with the same display name.
    Ask for a reason before revealing the key.
- **Unknown mapping** · `CONCEPT@TOPIC:database//composite-key` · action unknown — Requirement · [W7 lab · EX@LAB-07//EX-03](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · entry · planned
  - Earlier this week — Introduction · [W7 lecture · ACT@PLAN-07//keys](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>Introduction · [W7 lecture · OP@PLAN-07//ACT:keys//match-voter-account](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>Practice · [W7 lecture · ACT@PLAN-07//identify](../../../../lectures/lecture-07/session.ncl) · planned · guided · Show two accounts with the same display name.
    Ask for a reason before revealing the key.
- **Unknown mapping** · `CMP:locate-code` · level unknown — Requirement · [W7 lab · EX@LAB-07//EX-02](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · entry · planned
  - Earlier weeks — Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned
  - Earlier this week — Check · [W7 quiz · OP@QUIZ-07//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Choose a caller argument inspection point · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `PRIN@TOPIC:database//latest-accepted-update` · action unknown — Requirement · [W7 lab · EX@LAB-07//EX-03](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · entry · planned
  - Earlier weeks — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.
  - Earlier this week — Practice · [W7 lecture · ACT@PLAN-07//history](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.
- **Unknown mapping** · `PRIN@TOPIC:database//moving-preserves-total` · action unknown — Requirement · [W7 lab · EX@LAB-07//EX-04](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · entry · planned
  - Earlier this week — Introduction · [W7 lecture · ACT@PLAN-07//group](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.<br>Practice · [W7 lecture · ACT@PLAN-07//forecast-counts](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **Unknown mapping** · `CMP:run-known-revision` · level unknown — Practice · [W7 lab · OP@LAB-07//EX-01//ACT:start//start-and-launch](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.
  - Earlier weeks — Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Check · [W2 quiz · OP@QUIZ-02//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · recognize · Identify the requested revision in a checkout log · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Check · [W2 quiz · OP@QUIZ-02//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select a checkout command for a supplied revision · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Check · [W2 quiz · OP@QUIZ-02//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select evidence of a clean run at the requested revision · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Check · [W3 quiz · OP@QUIZ-03//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · recognize · Identify the requested revision in a checkout log · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W4 lab checkpoint · OP@LAB-04//EX-01//CHECK:build-demo//identify-host](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided
- **Unknown mapping** · `CMP:trace-behavior` · level unknown — Practice · [W7 lab · OP@LAB-07//EX-01//ACT:start//reload-and-match](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace the session through the request · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned
  - Earlier this week — Check · [W7 quiz · OP@QUIZ-07//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Trace handler to service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
- **Unknown mapping** · `CMP:run-known-revision` · level unknown — Check · [W7 lab checkpoint · OP@LAB-07//EX-01//CHECK:baseline-check//show-polls](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Earlier weeks — Introduction · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Check · [W2 quiz · OP@QUIZ-02//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · recognize · Identify the requested revision in a checkout log · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Check · [W2 quiz · OP@QUIZ-02//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select a checkout command for a supplied revision · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Check · [W2 quiz · OP@QUIZ-02//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-02.ncl) · quiz-start · planned · independent · apply · Select evidence of a clean run at the requested revision · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
    No live execution.<br>Check · [W3 quiz · OP@QUIZ-03//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-03.ncl) · quiz-start · planned · independent · recognize · Identify the requested revision in a checkout log · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W4 lab checkpoint · OP@LAB-04//EX-01//CHECK:build-demo//identify-host](../../../../labs/lab-04/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W7 lab · OP@LAB-07//EX-01//ACT:start//start-and-launch](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.<br>Practice · [W7 lab · OP@LAB-07//EX-01//ACT:start//reload-and-match](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.
- **Unknown mapping** · `CMP:trace-behavior` · level unknown — Check · [W7 lab checkpoint · OP@LAB-07//EX-01//CHECK:baseline-check//match-request](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided
  - Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Check · [W5 quiz · OP@QUIZ-05//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-05.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace the session through the request · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Check · [W6 quiz · OP@QUIZ-06//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-06.ncl) · quiz-start · planned · independent · apply · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned
  - Earlier this week — Check · [W7 quiz · OP@QUIZ-07//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-07.ncl) · quiz-start · planned · independent · apply · Trace handler to service · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.<br>Practice · [W7 lab · OP@LAB-07//EX-01//ACT:start//reload-and-match](../../../../labs/lab-07/lab/exercises/exercise-01/exercise.ncl) · planned · guided · Supply startup and reset commands.
- **Unknown mapping** · `CMP:inspect-stored-state` · level unknown — Practice · [W7 lab · ACT@LAB-07//EX-02//inspect](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · Attempt individually.
  Record progress at ten minutes or the first hint.
  - Earlier weeks — Practice · [W3 lab · ACT@LAB-03//EX-03//compare](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Check · [W4 quiz · OP@QUIZ-04//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-04.ncl) · quiz-start · planned · independent · apply · Select a query separating missing data from display failure · Printed choices under design/assessment/assessment.md#L166-L178.
    No tool execution.
  - Earlier this week — Introduction · [W7 lecture · ACT@PLAN-07//lookup](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.<br>Introduction · [W7 lecture · OP@PLAN-07//ACT:lookup//join-accounts](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.
- **Unknown earlier action** · `PRIN@TOPIC:database//latest-accepted-update` · apply — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · Attempt individually.
  Record progress at ten minutes or the first hint.
  - Earlier weeks — Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.<br>Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Collect the trace before revealing the worked output.<br>Check · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.
  - Earlier this week — Practice · [W7 lecture · OP@PLAN-07//ACT:history//tally-updates-separately](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.
  - Action unknown — Introduction · [W1 lecture · OP@PLAN-01//ACT:predict-latest-choice//predict-latest-choice](../../../../lectures/lecture-01/session.ncl) · planned · Model a trace row before and after the overwrite.<br>Practice · [W7 lecture · ACT@PLAN-07//history](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.
- **Earlier in week** · `CONCEPT@TOPIC:database//composite-key` · apply — Requirement · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//select-key](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · Attempt individually.
  Record progress at ten minutes or the first hint.
  - Earlier this week — Practice · [W7 lecture · OP@PLAN-07//ACT:identify//mark-affected-row](../../../../lectures/lecture-07/session.ncl) · planned · guided · Show two accounts with the same display name.
    Ask for a reason before revealing the key.
- **Unknown order** · `TOOL@TOPIC:database//psql` — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//adapt-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · changed case · Supply the two-column lookup for Ben in poll 17 and ask for Ana’s row.
  - Order unknown — Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//group-filtered-choices](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the grouping query and replay.
    Ask for predictions before revealing output.<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-03//CHECK:replay-demo//compare-inputs](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Unsupported in mappings** · `LVL@CMP:inspect-stored-state//compare-rows/intermediate` — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//adapt-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · changed case · Supply the two-column lookup for Ben in poll 17 and ask for Ana’s row.
- **Earlier in week** · `TOOL@TOPIC:database//psql` — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//save-choices](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · Attempt individually.
  Record progress at ten minutes or the first hint.
  - Earlier this week — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//adapt-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · changed case · Supply the two-column lookup for Ben in poll 17 and ask for Ana’s row.
  - Order unknown — Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//group-filtered-choices](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the grouping query and replay.
    Ask for predictions before revealing output.<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-03//CHECK:replay-demo//compare-inputs](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Unsupported in mappings** · `TOOL@TOPIC:browser//browser-devtools` — Requirement · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//capture-switch](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · Attempt individually.
  Record progress at ten minutes or the first hint.
- **Earlier in week** · `LVL@CMP:inspect-stored-state//compare-rows/intermediate` — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//repeat-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · Attempt individually.
  Record progress at ten minutes or the first hint.
  - Earlier this week — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//adapt-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · changed case · Supply the two-column lookup for Ben in poll 17 and ask for Ana’s row.
- **Unsupported in mappings** · `TOOL@TOPIC:devshell//vs-code` — Requirement · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//locate-handler](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · Attempt individually.
  Record progress at ten minutes or the first hint.
- **Earlier in week** · `TOOL@TOPIC:database//psql` — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:join//join-accounts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · Offer missing steps after recording the first attempt.
  - Earlier this week — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//adapt-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · changed case · Supply the two-column lookup for Ben in poll 17 and ask for Ana’s row.<br>Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//save-choices](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · Attempt individually.
    Record progress at ten minutes or the first hint.<br>Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//repeat-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · Attempt individually.
    Record progress at ten minutes or the first hint.
  - Order unknown — Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//group-filtered-choices](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the grouping query and replay.
    Ask for predictions before revealing output.<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-03//CHECK:replay-demo//compare-inputs](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Unknown mapping** · `CONCEPT@TOPIC:database//composite-key` · action unknown — Requirement · [W7 lab · OP@LAB-07//EX-02//ACT:join//join-accounts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Offer missing steps after recording the first attempt.
  - Earlier this week — Introduction · [W7 lecture · ACT@PLAN-07//keys](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>Introduction · [W7 lecture · OP@PLAN-07//ACT:keys//match-voter-account](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>Practice · [W7 lecture · ACT@PLAN-07//identify](../../../../lectures/lecture-07/session.ncl) · planned · guided · Show two accounts with the same display name.
    Ask for a reason before revealing the key.
- **Unknown mapping** · `CONCEPT@TOPIC:database//composite-key` · action unknown — Requirement · [W7 lab · OP@LAB-07//EX-03//ACT:compare//group-filtered-choices](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the grouping query and replay.
  Ask for predictions before revealing output.
  - Earlier this week — Introduction · [W7 lecture · ACT@PLAN-07//keys](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>Introduction · [W7 lecture · OP@PLAN-07//ACT:keys//match-voter-account](../../../../lectures/lecture-07/session.ncl) · planned · Use polls 41 and 42 throughout the lecture.
    Ask students to explain how the same rule applies to the lab polls.
    Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>Practice · [W7 lecture · ACT@PLAN-07//identify](../../../../lectures/lecture-07/session.ncl) · planned · guided · Show two accounts with the same display name.
    Ask for a reason before revealing the key.
- **Earlier in week** · `LVL@CMP:inspect-stored-state//compare-rows/basic` — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:join//join-accounts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Offer missing steps after recording the first attempt.
  - Earlier weeks — Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Earlier this week — Introduction · [W7 lecture · OP@PLAN-07//ACT:lookup//rerun-after-switch](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.
- **Prior weeks** · `LVL@CMP:trace-behavior//match-events/basic` — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:join//match-request-id](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Offer missing steps after recording the first attempt.
  - Earlier weeks — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//match-control-event](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.<br>Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//match-events](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.<br>Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//match-event](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Unsupported in mappings** · `LVL@CMP:locate-code//find-handler/basic` — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:join//trace-handler-write](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Offer missing steps after recording the first attempt.
- **Unsupported in mappings** · `LVL@CMP:locate-code//follow-calls/basic` — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:page//follow-results-handler](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Check the active account and closure state before interpreting the display.
- **Unknown order** · `LVL@CMP:reconcile-metric//recompute-metric/basic` — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:page//compare-displayed-counts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Check the active account and closure state before interpreting the display.
  - Order unknown — Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//predict-faulty-counts](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the grouping query and replay.
    Ask for predictions before revealing output.<br>Practice · [W7 lab · OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Ask for a reason to revise the preferred explanation.
- **Unknown order** · `LVL@CMP:reconcile-metric//recompute-metric/basic` — Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//predict-faulty-counts](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the grouping query and replay.
  Ask for predictions before revealing output.
  - Order unknown — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:page//compare-displayed-counts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Check the active account and closure state before interpreting the display.
- **Earlier in week** · `LVL@CMP:trace-behavior//match-events/basic` — Check · [W7 lab checkpoint · OP@LAB-07//EX-02//CHECK:filter-demo//match-switch](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Earlier weeks — Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//match-control-event](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.<br>Practice · [W4 lab · OP@LAB-04//EX-03//ACT:retest//match-events](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided · If the VM can now use its assigned IP but the laptop still fails, check the laptop’s network path and access rules.
    The results alone cannot identify a particular firewall or VPN fault.<br>Check · [W4 lab checkpoint · OP@LAB-04//EX-03//CHECK:route-demo//match-event](../../../../labs/lab-04/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:join//match-request-id](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Offer missing steps after recording the first attempt.
- **Earlier in week** · `LVL@CMP:inspect-stored-state//compare-rows/basic` — Check · [W7 lab checkpoint · OP@LAB-07//EX-02//CHECK:filter-demo//compare-choices](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Earlier weeks — Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//restart-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//replace-postgresql](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · changed case · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Provide the staging procedure.
    Compare mount source and destination before and after replacement.
    The patch cannot restore discarded data.
  - Earlier this week — Introduction · [W7 lecture · OP@PLAN-07//ACT:lookup//rerun-after-switch](../../../../lectures/lecture-07/session.ncl) · planned · Leave a copy of this lookup available for the lab.
    Show how to refresh after a committed change.<br>Practice · [W7 lab · OP@LAB-07//EX-02//ACT:join//join-accounts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Offer missing steps after recording the first attempt.
- **Earlier in week** · `TOOL@TOPIC:database//psql` — Check · [W7 lab checkpoint · OP@LAB-07//EX-02//CHECK:filter-demo//compare-choices](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//adapt-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · changed case · Supply the two-column lookup for Ben in poll 17 and ask for Ana’s row.<br>Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//save-choices](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · Attempt individually.
    Record progress at ten minutes or the first hint.<br>Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//repeat-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · Attempt individually.
    Record progress at ten minutes or the first hint.<br>Practice · [W7 lab · OP@LAB-07//EX-02//ACT:join//join-accounts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · Offer missing steps after recording the first attempt.
  - Order unknown — Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//group-filtered-choices](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the grouping query and replay.
    Ask for predictions before revealing output.<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-03//CHECK:replay-demo//compare-inputs](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Earlier in week** · `TOOL@TOPIC:database//psql` — Check · [W7 lab checkpoint · OP@LAB-07//EX-03//CHECK:replay-demo//compare-inputs](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//group-filtered-choices](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the grouping query and replay.
    Ask for predictions before revealing output.
  - Order unknown — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//adapt-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · changed case · Supply the two-column lookup for Ben in poll 17 and ask for Ana’s row.<br>Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//save-choices](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · Attempt individually.
    Record progress at ten minutes or the first hint.<br>Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//repeat-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · Attempt individually.
    Record progress at ten minutes or the first hint.<br>Practice · [W7 lab · OP@LAB-07//EX-02//ACT:join//join-accounts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · Offer missing steps after recording the first attempt.<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-02//CHECK:filter-demo//compare-choices](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **Unknown earlier action** · `PRIN@TOPIC:database//latest-accepted-update` · explain — Check · [W7 lab checkpoint · OP@LAB-07//EX-02//CHECK:filter-demo//explain-counts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided
  - Action unknown — Practice · [W7 lecture · ACT@PLAN-07//history](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.
- **Earlier in week** · `PRIN@TOPIC:database//latest-accepted-update` · apply — Requirement · [W7 lab · OP@LAB-07//EX-03//ACT:predict//identify-latest](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · Collect the competing predictions before the replay.
  - Earlier weeks — Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.<br>Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Collect the trace before revealing the worked output.<br>Check · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.
  - Earlier this week — Practice · [W7 lecture · OP@PLAN-07//ACT:history//tally-updates-separately](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.
  - Order unknown — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · Attempt individually.
    Record progress at ten minutes or the first hint.
- **Unsupported in mappings** · `LVL@CMP:diagnose-discrepancy//compare-causes/basic` — Practice · [W7 lab · OP@LAB-07//EX-03//ACT:predict//predict-stored-choice](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · independent · Collect the competing predictions before the replay.
- **Unknown order** · `TOOL@TOPIC:database//psql` — Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//group-filtered-choices](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · procedure · Supply the grouping query and replay.
  Ask for predictions before revealing output.
  - Order unknown — Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//adapt-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · changed case · Supply the two-column lookup for Ben in poll 17 and ask for Ana’s row.<br>Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//save-choices](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · Attempt individually.
    Record progress at ten minutes or the first hint.<br>Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//repeat-lookup](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent · procedure · Attempt individually.
    Record progress at ten minutes or the first hint.<br>Practice · [W7 lab · OP@LAB-07//EX-02//ACT:join//join-accounts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided · procedure · Offer missing steps after recording the first attempt.<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-02//CHECK:filter-demo//compare-choices](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · guided
- **Earlier in week** · `LVL@CMP:reconcile-metric//match-population/basic` — Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//group-filtered-choices](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the grouping query and replay.
  Ask for predictions before revealing output.
  - Earlier this week — Introduction · [W7 lecture · OP@PLAN-07//ACT:group//group-before-after](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.
- **Prior weeks** · `LVL@CMP:trace-behavior//compare-trace/basic` — Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//record-replay-inputs](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the grouping query and replay.
  Ask for predictions before revealing output.
  - Earlier weeks — Introduction · [W2 lecture · OP@PLAN-02//ACT:trace-link//trace-link](../../../../lectures/lecture-02/session.ncl) · planned · Highlight the mapping and tally independently.<br>Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided · Point to LINKS and the latest assignment.<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-02//CHECK:trace//show](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W4 lab · OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip](../../../../labs/lab-04/lab/exercises/exercise-02/exercise.ncl) · planned · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
    If the control event is missing, check the stream, filters, time window and ingestion delay.
    Repeat the successful control before interpreting silence.
- **Unsupported in mappings** · `LVL@CMP:diagnose-discrepancy//challenge-explanation/basic` — Practice · [W7 lab · OP@LAB-07//EX-03//ACT:explain//compare-live-with-replay](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Ask for a reason to revise the preferred explanation.
- **Earlier in week** · `LVL@CMP:reconcile-metric//match-population/basic` — Check · [W7 lab checkpoint · OP@LAB-07//EX-03//CHECK:replay-demo//compare-inputs](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier this week — Introduction · [W7 lecture · OP@PLAN-07//ACT:group//group-before-after](../../../../lectures/lecture-07/session.ncl) · planned · Keep the contributing IDs visible beside the aggregate.
    Ask which records would settle a dispute about an earlier vote.<br>Practice · [W7 lab · OP@LAB-07//EX-03//ACT:compare//group-filtered-choices](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the grouping query and replay.
    Ask for predictions before revealing output.
- **Earlier in week** · `LVL@CMP:diagnose-discrepancy//explain-mechanism/basic` — Check · [W7 lab checkpoint · OP@LAB-07//EX-03//CHECK:replay-demo//compare-tallies](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier weeks — Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Supply the replacement command.
    Ask why a successful restart test concealed the missing mount.<br>Check · [W3 lab checkpoint · OP@LAB-03//EX-04//CHECK:mount-demo//inspect-mount](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//trace-divergence](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lab · OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided · Ask for a reason to revise the preferred explanation.
- **Prior weeks** · `TOOL@TOPIC:python//python-interpreter` — Check · [W7 lab checkpoint · OP@LAB-07//EX-03//CHECK:replay-demo//compare-tallies](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided
  - Earlier weeks — Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/README.md#start-here) · planned · guided · procedure · Verify the selected executable and version and invoke the first case. · Use the platform guide and TA installation help.<br>Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
  - Order unknown — Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:repeat-demo//compare-candidates](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Prior weeks** · `TOOL@TOPIC:python//python-interpreter` — Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:repeat-demo//compare-candidates](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Earlier weeks — Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Demonstration · [W1 lecture · OP@PLAN-01//ACT:shell-versus-host//shell-versus-host](../../../../lectures/lecture-01/session.ncl) · planned · Project both paths and the status immediately after each command.<br>Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//checkout](../../../../labs/lab-01/README.md#start-here) · planned · guided · procedure · Verify the selected executable and version and invoke the first case. · Use the platform guide and TA installation help.<br>Demonstration · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned
  - Order unknown — Check · [W7 lab checkpoint · OP@LAB-07//EX-03//CHECK:replay-demo//compare-tallies](../../../../labs/lab-07/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Earlier in week** · `PRIN@TOPIC:database//moving-preserves-total` · apply — Requirement · [W7 lab · OP@LAB-07//EX-04//ACT:choose//fix-total](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · Record whether the two-B example supplied the decision.
  - Earlier this week — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **Earlier in week** · `CONCEPT@TOPIC:testing//test-oracle` · apply — Practice · [W7 lab · OP@LAB-07//EX-04//ACT:choose//choose-pair-predict](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Record whether the two-B example supplied the decision.
  - Earlier this week — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case](../../../../lectures/lecture-07/session.ncl) · planned · independent · changed case · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **Unsupported in mappings** · `LVL@CMP:evaluate-repairs//predict-patches/basic` — Practice · [W7 lab · OP@LAB-07//EX-04//ACT:choose//choose-pair-predict](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Record whether the two-B example supplied the decision.
- **Earlier in week** · `CONCEPT@TOPIC:testing//test-oracle` · apply — Requirement · [W7 lab · OP@LAB-07//EX-04//ACT:judge//set-oracle](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · Ask for a verdict against the rule for each candidate.
  - Earlier this week — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case](../../../../lectures/lecture-07/session.ncl) · planned · independent · changed case · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lab · OP@LAB-07//EX-04//ACT:choose//choose-pair-predict](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Record whether the two-B example supplied the decision.
- **Unsupported in mappings** · `LVL@CMP:evaluate-repairs//compare-runs/basic` — Practice · [W7 lab · OP@LAB-07//EX-04//ACT:judge//run-both-functions](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Ask for a verdict against the rule for each candidate.
- **Unsupported in mappings** · `LVL@CMP:evaluate-repairs//judge-criteria/basic` — Practice · [W7 lab · OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Ask for a verdict against the rule for each candidate.
- **Unsupported in mappings** · `LVL@CMP:judge-compliance//judge-observations/basic` — Practice · [W7 lab · OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Ask for a verdict against the rule for each candidate.
- **Unsupported in mappings** · `LVL@CMP:evaluate-check//strengthen-check/basic` — Practice · [W7 lab · OP@LAB-07//EX-04//ACT:vary//predict-partner-output](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Record any suggestion that supplied the check.
- **Earlier in week** · `CONCEPT@TOPIC:testing//test-oracle` · apply — Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:repeat-demo//predict-counts](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case](../../../../lectures/lecture-07/session.ncl) · planned · independent · changed case · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lab · OP@LAB-07//EX-04//ACT:choose//choose-pair-predict](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided · Record whether the two-B example supplied the decision.
- **Earlier in week** · `LVL@CMP:evaluate-check//find-escape/basic` — Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:repeat-demo//compare-candidates](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided
  - Earlier this week — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case](../../../../lectures/lecture-07/session.ncl) · planned · independent · changed case · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.
- **Unknown guidance** · `CONCEPT@TOPIC:testing//test-oracle` · explain — Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:claim//bound-claim](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guidance unknown
- **Unknown guidance** · `LVL@CMP:evaluate-check//find-escape/basic` — Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:claim//bound-claim](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guidance unknown
  - Earlier this week — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case](../../../../lectures/lecture-07/session.ncl) · planned · independent · changed case · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.

## Curriculum inventory

Local Lecture Polls, PostgreSQL, browser, psql and locked Python environment.
Locked dependencies and a seeded database.
Read-only SQL and the account join.
Grouping query, two patches and a read-only Python replay.
Faulty tally, two candidate patches, the original 1/1 result and a worked two-B case.
Leave a copy of this lookup available for the lab.
Show how to refresh after a committed change.
After the first attempt, offer lab hints, a partner or TA help.

## Weekly learning outcomes

These actions come from scheduled student practice.
The levels describe the task with the available help.
See [course progression](../../../curriculum/progression.md) for introductions, prerequisites and checks.

| Performance                                                                                              | Level        | Support     | What students practise                                                                                                                                                                                                                                                           |
| -------------------------------------------------------------------------------------------------------- | ------------ | ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Explain the mechanism](../../../competencies/cmp/diagnose-discrepancy.md)                               | Basic        | Guided      | Trace stored choices through tally input and output to the API response.<br>Compare the two recorded tallies for poll 17 with the SQL rows.                                                                                                                                      |
| [Show how a violation can pass](../../../competencies/cmp/evaluate-check.md)                             | Basic        | Independent | Judge the switch-back case alone against total-only and per-choice oracles.                                                                                                                                                                                                      |
| [Compare stored state around an action](../../../competencies/cmp/inspect-stored-state.md)               | Intermediate | Independent | Adapt the lookup to isolate Ana’s vote before the switch.<br>Repeat the lookup with the same filters.                                                                                                                                                                            |
| [Compare stored state around an action](../../../competencies/cmp/inspect-stored-state.md)               | Basic        | Guided      | Join the choices to accounts and compare with the saved rows from before the switch.                                                                                                                                                                                             |
| [Match observations across a boundary](../../../competencies/cmp/trace-behavior.md)                      | Basic        | Guided      | Match the vote response’s X-Request-ID to the server event.                                                                                                                                                                                                                      |
| [Find the handler for an action](../../../competencies/cmp/locate-code.md)                               | Basic        | Guided      | Trace the event to the write in the handler.                                                                                                                                                                                                                                     |
| [Follow calls to the rule implementation](../../../competencies/cmp/locate-code.md)                      | Basic        | Guided      | Follow the results handler to the poll filter and tally.                                                                                                                                                                                                                         |
| [Recompute and explain the reported value](../../../competencies/cmp/reconcile-metric.md)                | Basic        | Guided      | Refresh poll 17, identify the response that supplied the displayed counts and compare both sets of counts with the prediction.<br>Predict both faulty counts and the working tally before running the script.<br>Compare the two recorded tallies for poll 17 with the SQL rows. |
| [Explain why two causes fit the symptom](../../../competencies/cmp/diagnose-discrepancy.md)              | Basic        | Independent | Predict Ana’s stored choice under each explanation.                                                                                                                                                                                                                              |
| [Match source records to the claim](../../../competencies/cmp/reconcile-metric.md)                       | Basic        | Guided      | Group the choices with and without the poll filter.                                                                                                                                                                                                                              |
| [Identify agreement or divergence in a trace](../../../competencies/cmp/trace-behavior.md)               | Basic        | Guided      | Record the inputs and counts for the change, candidate A and the restored baseline.                                                                                                                                                                                              |
| [Identify evidence against the preferred explanation](../../../competencies/cmp/diagnose-discrepancy.md) | Basic        | Guided      | Refresh as Ana and compare the live results response with the replay.                                                                                                                                                                                                            |
| [Predict each patch’s behavior](../../../competencies/cmp/evaluate-repairs.md)                           | Basic        | Guided      | Choose a pair and predict the required counts and both candidates’ outputs.                                                                                                                                                                                                      |
| [Test competing patches under comparable conditions](../../../competencies/cmp/evaluate-repairs.md)      | Basic        | Guided      | Run both functions on identical inputs and compare totals and per-choice counts.                                                                                                                                                                                                 |
| [Justify each patch’s result against mandatory criteria](../../../competencies/cmp/evaluate-repairs.md)  | Basic        | Guided      | Give a verdict for each function and rerun the chosen function on both cases.                                                                                                                                                                                                    |
| [Judge each criterion from a run](../../../competencies/cmp/judge-compliance.md)                         | Basic        | Guided      | Give a verdict for each function and rerun the chosen function on both cases.                                                                                                                                                                                                    |
| [Revise and verify a check](../../../competencies/cmp/evaluate-check.md)                                 | Basic        | Guided      | Predict their outputs for the partner’s input and run the revised check.                                                                                                                                                                                                         |

| Knowledge                                                                                                        | Action         | Support     | What students practise                                                                                                                                                                                       |
| ---------------------------------------------------------------------------------------------------------------- | -------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Composite key](../../../../wiki/database.md#composite-key)                                                      | Unknown        | Guided      | Mark the row that would change if voter 8 switches in poll 41.                                                                                                                                               |
| [Composite key](../../../../wiki/database.md#composite-key)                                                      | apply, explain | Guided      | Mark the row affected by the switch.                                                                                                                                                                         |
| [Current state and event history](../../../../wiki/database.md#current-state-and-event-history)                  | Unknown        | Guided      | Derive the current choices from the order of accepted replacements. Predict A/B for both history and current choices in poll 41.                                                                             |
| [The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update) | Unknown        | Guided      | Derive the current choices from the order of accepted replacements. Predict A/B for both history and current choices in poll 41.                                                                             |
| [Current state and event history](../../../../wiki/database.md#current-state-and-event-history)                  | apply          | Guided      | Tally the ordered updates and the current rows separately.                                                                                                                                                   |
| [The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update) | apply          | Guided      | Tally the ordered updates and the current rows separately.                                                                                                                                                   |
| [Test oracle](../../../../wiki/testing.md#test-oracle)                                                           | Unknown        | Guided      | Now voter 9 also switches to A in 41. Predict the groups before the reveal and judge a response of 1/1. Then judge an unseen switch-back case alone and recap the identify-latest-group-oracle-locate chain. |
| [Moving one item between groups preserves the total](../../../../wiki/database.md#moving-preserves-total)        | Unknown        | Guided      | Now voter 9 also switches to A in 41. Predict the groups before the reveal and judge a response of 1/1. Then judge an unseen switch-back case alone and recap the identify-latest-group-oracle-locate chain. |
| [Test oracle](../../../../wiki/testing.md#test-oracle)                                                           | apply          | Guided      | Predict the groups after voter 9 switches to A.                                                                                                                                                              |
| [Moving one item between groups preserves the total](../../../../wiki/database.md#moving-preserves-total)        | apply          | Guided      | Predict the groups after voter 9 switches to A.                                                                                                                                                              |
| [Test oracle](../../../../wiki/testing.md#test-oracle)                                                           | apply          | Independent | Judge the switch-back case alone against total-only and per-choice oracles.                                                                                                                                  |
| [The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update) | apply          | Independent | Predict the counts after Ana’s switch in poll 17.                                                                                                                                                            |
| [Test oracle](../../../../wiki/testing.md#test-oracle)                                                           | apply          | Guided      | Choose a pair and predict the required counts and both candidates’ outputs.                                                                                                                                  |

## Instructor guide

[Finding the vote handler](../../../curriculum/week-7.md#finding-the-vote-handler) is required on the first attempt.
Earlier practice remains unverified.
Run Lecture Polls locally and verify the starting state.
Attempt individually.
Record progress at ten minutes or the first hint.
Stop if the working comparison fails.
Separate observations from predictions and supplied decisions.
The 180-minute lab includes 100 minutes for the 4 exercises and 80 minutes for the shared routine.
Exercise budgets are estimates.
TASK-116 must time setup, resets, waiting and help.
Serve due and overdue checks before early requests.

### Lecture activities · 90 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Support and pilot notes                                                                                                                                                                                                                                                                   |
| ------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|      12 | **Staff demonstration** · keys — Open with the wrong-split problem, state the four objectives, and collect ungraded baseline predictions without revealing answers. Then show how the application and pgAdmin read the same database. Trace a voter ID to its account. Explain how a composite key identifies one row when neither column suffices.<br>**Student decisions** · None<br>**Expected results** · Objectives stated and baseline predictions collected. A voter ID identifies an account. The pair of poll and voter IDs identifies a current choice.                                                                              | Use polls 41 and 42 throughout the lecture. Ask students to explain how the same rule applies to the lab polls. Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>**Supplied choices** · Schema and read-only current choices view |
|       8 | **Student practice** · identify — Mark the row that would change if voter 8 switches in poll 41.<br>After keys<br>**Student decisions** · Which columns rule out each other row?<br>**Expected results** · Only (41, 8) changes. Neither the name nor either ID alone isolates it.                                                                                                                                                                                                                                                                                                                                                             | Show two accounts with the same display name. Ask for a reason before revealing the key.<br>**Supplied choices** · Rows (41, 8, B), (41, 9, B) and (42, 8, A)                                                                                                                             |
|      15 | **Student practice** · history — Derive the current choices from the order of accepted replacements. Predict A/B for both history and current choices in poll 41.<br>After identify<br>**Student decisions** · Which earlier choice is superseded? Which row belongs to another poll?<br>**Expected results** · History in 41 gives 1/2. Latest choices give 1/1. Without ordering, use the current view.                                                                                                                                                                                                                                      | Collect predictions before displaying the current view. Ask what information would be missing without the order.<br>**Supplied choices** · Voters 8 and 9 chose B in 41, then 8 chose A in 41. Voter 8 also chose A in 42.                                                                |
|      20 | **Staff demonstration** · lookup — Model SELECT and WHERE for voter 8 in poll 41, then join accounts by voter ID and show the name beside each ID.<br>After history<br>**Student decisions** · None<br>**Expected results** · The filter returns one choice. The join adds a label without changing its identity.                                                                                                                                                                                                                                                                                                                              | Leave a copy of this lookup available for the lab. Show how to refresh after a committed change.<br>**Supplied choices** · Read-only SQL and the account join                                                                                                                             |
|      15 | **Staff demonstration** · group — Show WHERE before GROUP BY choice and COUNT(*). Compare totals across polls and within 41. Explain why a switch preserves the total. Compare storing current choices with keeping a history.<br>After lookup<br>**Student decisions** · None<br>**Expected results** · Both polls together give 2/1. Filtering to 41 removes the unrelated A.                                                                                                                                                                                                                                                                | Keep the contributing IDs visible beside the aggregate. Ask which records would settle a dispute about an earlier vote.<br>**Supplied choices** · Grouped query and current rows                                                                                                          |
|      20 | **Student practice** · forecast-counts — Now voter 9 also switches to A in 41. Predict the groups before the reveal and judge a response of 1/1. Then judge an unseen switch-back case alone and recap the identify-latest-group-oracle-locate chain.<br>After group<br>**Student decisions** · What counts should the API return? Could checking only the total catch this error?<br>**Expected results** · SQL returns one A group of two, so A/B is 2/0. Compare the service input and output because both totals are two. The same reported 1/1 is correct after voter 9 switches back, so judge the case shown, not the previous verdict. | Ask pairs to name the next values to inspect if the total agrees. Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>**Supplied choices** · Same current view and query restricted to 41                                                       |

### 1. Run and verify the application · 10 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                           | Support and pilot notes                                                                                |
| ------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
|      10 | **Student practice** · [EX@LAB-07//EX-01 · 1. Run and verify the application](brief.md#exlab-07ex-01) · ACT@LAB-07//EX-01//start — Run Lecture Polls locally and verify the starting state.<br>**Student decisions** · Can the current run be used for the trace?<br>**Expected results** · Show both draft polls and a matching request ID and revision. | Supply startup and reset commands.<br>**Supplied choices** · Locked dependencies and a seeded database |

**Exercise criteria**

- Two draft polls and a request matched to the expected run

Accept an existing run that passes the checks.
Record setup delays separately.

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. Can you show both draft polls and match a page request to a log event for your recorded revision?

**Question 1**

**Demonstration** · CHECK@LAB-07//EX-01//baseline-check · Guidance · guided

**Expected outcome**

Show the two draft polls and match the page request to a log event for the recorded revision.

**TA instructions**

Check the working copy separately.

**Hint on request**

Look for an identifier shared by the browser response and the server log.

**Limitations**

The revision label is supplied at startup.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. Reload the page as Mira.
   Polls 17 and 18 are both in draft. · CMP:run-known-revision
2. Match the page response ID to the logged request and compare its revision with the recorded one.
   The event has the same request ID and the recorded revision. · CMP:trace-behavior

### 2. Change a vote · 35 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Support and pilot notes                                                                                                                                    |
| ------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
|      10 | **Student practice** · [EX@LAB-07//EX-02 · 2. Change a vote](brief.md#exlab-07ex-02) · ACT@LAB-07//EX-02//inspect — Predict the counts, save the starting rows, capture the switch and try to isolate the affected choice.<br>**Student decisions** · Which filters identify the same choice across the switch?<br>**Expected results** · Record the prediction, filters, elapsed time and last unaided step, including any unfinished work.                                                         | Attempt individually. Record progress at ten minutes or the first hint.<br>**Supplied choices** · Lookup for a different voter and the working application |
|      15 | **Student practice** · [EX@LAB-07//EX-02 · 2. Change a vote](brief.md#exlab-07ex-02) · ACT@LAB-07//EX-02//join — Complete the lookup and explain which accounts and rows contribute. Match the request to the event and locate the write.<br>After ACT@LAB-07//EX-02//inspect<br>**Student decisions** · Which IDs connect these observations? Which row is a control?<br>**Expected results** · Show Ana A then B in 17, Ben A and Ana A in 18 unchanged, and the event and handler for the switch. | Offer missing steps after recording the first attempt.<br>**Supplied choices** · Account join and trace hints                                              |
|      10 | **Student practice** · [EX@LAB-07//EX-02 · 2. Change a vote](brief.md#exlab-07ex-02) · ACT@LAB-07//EX-02//page — Compare the refreshed counts with the results response and the earlier prediction.<br>After ACT@LAB-07//EX-02//join<br>**Student decisions** · Which request supplied this page? Why does the other poll contribute nothing?<br>**Expected results** · Match the fresh 1/1 result to the selected choices. Record any discrepancy before continuing.                                | Check the active account and closure state before interpreting the display.<br>**Supplied choices** · Owner and voter roles                                |

**Exercise criteria**

- Show Ana moving from A to B in 17 while Ben and poll 18 stay unchanged.
  Justify 1/1 from the selected rows.

Record the unaided attempt before giving hints.

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. How do the request, the changed row and the refreshed counts fit together, and what does your control show?

**Question 1**

**Demonstration** · CHECK@LAB-07//EX-02//filter-demo · Guidance · guided

**Expected outcome**

Match the request, changed row and refreshed 1/1 result and explain the unchanged control.

**TA instructions**

Record any supplied lookup and ask how the changed row accounts for the refreshed counts.

**Hint on request**

Compare the poll and voter keys on the rows you saved before and after the change.

**Limitations**

A guided trace cannot establish independent selection.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. Match the response ID for Ana’s switch to its server event.
   The request for B in poll 17 and the event share an ID. · LVL@CMP:trace-behavior//match-events/basic
2. Compare the saved rows by poll and voter before and after the switch.
   Only Ana’s choice in poll 17 changes from A to B, while Ben’s choice and Ana’s poll 18 vote stay at A. · LVL@CMP:inspect-stored-state//compare-rows/basic
3. Explain the refreshed counts using the current choices and the control.
   The new B replaces Ana’s A in poll 17, so Ben’s A and Ana’s B give 1/1 without counting poll 18. · PRIN@TOPIC:database//latest-accepted-update (explain)

### 3. Explain two wrong results · 30 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Support and pilot notes                                                                                                                                                |
| ------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|       8 | **Student practice** · [EX@LAB-07//EX-03 · 3. Explain two wrong results](brief.md#exlab-07ex-03) · ACT@LAB-07//EX-03//predict — Predict the stored choice under two explanations for 2/0.<br>**Student decisions** · What observation would rule out each explanation?<br>**Expected results** · A lost switch predicts A. A tally error permits a stored B.                                                                                                                          | Collect the competing predictions before the replay.<br>**Supplied choices** · The reported 3/0 and 2/0 and an unchanged voter                                         |
|      12 | **Student practice** · [EX@LAB-07//EX-03 · 3. Explain two wrong results](brief.md#exlab-07ex-03) · ACT@LAB-07//EX-03//compare — Compare grouped SQL with the inputs to both faulty counts.<br>After ACT@LAB-07//EX-03//predict<br>**Student decisions** · Which row explains the extra vote?<br>**Expected results** · Poll 18 adds Ana’s A. Restricting to 17 changes 3/0 to 2/0 while retaining a B.                                                                                | Supply the grouping query and replay. Ask for predictions before revealing output.<br>**Supplied choices** · Grouping query, two patches and a read-only Python replay |
|      10 | **Student practice** · [EX@LAB-07//EX-03 · 3. Explain two wrong results](brief.md#exlab-07ex-03) · ACT@LAB-07//EX-03//explain — Reconcile the working result and the faulty output on identical choices.<br>After ACT@LAB-07//EX-03//compare<br>**Student decisions** · What can the replay establish about the live application?<br>**Expected results** · The faulty tally credits both votes to A. The working API and tally give 1/1. Identify which observations came from each. | Ask for a reason to revise the preferred explanation.<br>**Supplied choices** · Grouping query, two patches and a read-only Python replay                              |

**Exercise criteria**

- Identify the row from 18 and predict 3/0 across polls versus 2/0 within 17 under the faulty tally.
- Show that B persists and that the faulty replay gives 2/0 where SQL and the working tally give 1/1.

Distinguish the replay from a live incident.

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. What explains the extra row in the replay, and how does the faulty allocation differ from the working tally?

**Question 1**

**Demonstration** · CHECK@LAB-07//EX-03//replay-demo · Guidance · guided

**Expected outcome**

Explain the extra row and contrast the faulty allocation with the working tally.

**Hint on request**

Compare the rows entering each tally before you compare the outputs.

**Limitations**

A replay cannot demonstrate debugger use.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. Compare all current rows with those filtered to poll 17.
   Ana’s A from poll 18 supplies the extra row in the unfiltered replay. · LVL@CMP:reconcile-metric//match-population/basic
2. Replay both tallies on the same poll 17 rows.
   Filtering reduces 3/0 to 2/0 because the faulty function still credits both votes to A, while the working tally returns 1/1. · LVL@CMP:diagnose-discrepancy//explain-mechanism/basic

### 4. Compare two repairs · 25 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                     | Support and pilot notes                                                                                                                                                |
| ------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|       7 | **Student practice** · [EX@LAB-07//EX-04 · 4. Compare two repairs](brief.md#exlab-07ex-04) · ACT@LAB-07//EX-04//choose — Choose a pair that separates the candidates. Predict the rule and both outputs.<br>**Student decisions** · Which input exposes an even split that preserves the total?<br>**Expected results** · Either matching pair exposes the split. Record whether the student chose it or used the supplied case.                                    | Record whether the two-B example supplied the decision.<br>**Supplied choices** · Faulty tally, two candidate patches, the original 1/1 result and a worked two-B case |
|      10 | **Student practice** · [EX@LAB-07//EX-04 · 4. Compare two repairs](brief.md#exlab-07ex-04) · ACT@LAB-07//EX-04//judge — Compare observed and expected counts for each function and rerun the selected candidate.<br>After ACT@LAB-07//EX-04//choose<br>**Student decisions** · Which result passes the total check and fails the per-choice check?<br>**Expected results** · The even split fails on a matching pair. The working function passes the tested cases. | Ask for a verdict against the rule for each candidate.<br>**Supplied choices** · Supplied lab example                                                                  |
|       8 | **Student practice** · [EX@LAB-07//EX-04 · 4. Compare two repairs](brief.md#exlab-07ex-04) · ACT@LAB-07//EX-04//vary — Predict both outputs for a partner’s changed input and justify a check.<br>After ACT@LAB-07//EX-04//judge<br>**Student decisions** · What does another passing example leave open?<br>**Expected results** · Explain the observed counts and the limits of the sample. Exclude claims about API behavior.                                    | Record any suggestion that supplied the check.<br>**Supplied choices** · A partner-selected input                                                                      |

**Exercise criteria**

- Show a compliant count and a violation that preserves the total.
- Predict both outputs for a new pair, compare with the observations and explain what remains untested.

Record any supplied test input.

**Exercise checkpoint**

**Check your understanding**

A TA may ask any of these questions.

1. Can you show an input that distinguishes the candidates even when both totals pass?
2. Which claim about the candidates does your evidence support, and what remains uncertain?

**Question 1**

**Demonstration** · CHECK@LAB-07//EX-04//repeat-demo · Guidance · guided

**Expected outcome**

Show a pair on which both totals pass and only one candidate gives the required counts.

**TA instructions**

The visible example can supply the input.

**Hint on request**

Try predicting the per-choice counts before running either candidate.

**Limitations**

A supplied pair cannot establish independent input selection.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. Predict the counts for two B votes.
   The required counts are 0/2 and the total is two. · CONCEPT@TOPIC:testing//test-oracle (apply)
2. Run both candidates on the pair and compare the total and each count.
   Both totals are two, but the split candidate gives 1/1 and only the other gives 0/2. · LVL@CMP:evaluate-check//find-escape/basic

**Question 2**

**Written response** · CHECK@LAB-07//EX-04//claim · Guidance · unknown

**Expected outcome**

Explain how a total-only check can miss incorrect per-choice counts and limit the verdict to the tested behavior.

**TA instructions**

Review the saved explanation and test inputs as practice.

**Hint on request**

Which observations come from the function alone, and which would require a running service?

**Limitations**

Report completeness cannot establish sound judgment.

**One valid method**

Accept other methods, tools and orders that establish the expected outcome.

1. Use the saved input and counts to explain which candidate the check rules out.
   The total-only check misses a wrong allocation.
   The observed counts support a verdict for the tested inputs and leave API behavior unresolved. · CONCEPT@TOPIC:testing//test-oracle (explain) · LVL@CMP:evaluate-check//find-escape/basic

## Teaching links

Demonstrations show what a prompt asks for.
Actual performance and help received can vary.
Unlisted items have unknown coverage.

| Source                              | Role                       | Item                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ----------------------------------- | -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| keys                                | Exposure                   | [CONCEPT@TOPIC:database//composite-key · Composite key](../../../../wiki/database.md#composite-key)                                                                                                                                                                                                                                                                                                                                                                               |
| keys                                | 1. Exposure                | [CONCEPT@TOPIC:database//composite-key · Composite key](../../../../wiki/database.md#composite-key)                                                                                                                                                                                                                                                                                                                                                                               |
| identify                            | Guided practice            | [CONCEPT@TOPIC:database//composite-key · Composite key](../../../../wiki/database.md#composite-key)                                                                                                                                                                                                                                                                                                                                                                               |
| identify                            | 1. Guided practice         | [CONCEPT@TOPIC:database//composite-key · Composite key](../../../../wiki/database.md#composite-key)                                                                                                                                                                                                                                                                                                                                                                               |
| history                             | Guided practice            | [CONCEPT@TOPIC:database//current-state-and-event-history · Current state and event history](../../../../wiki/database.md#current-state-and-event-history)<br>[PRIN@TOPIC:database//latest-accepted-update · The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update)                                                                                                                                                       |
| history                             | 1. Guided practice         | [CONCEPT@TOPIC:database//current-state-and-event-history · Current state and event history](../../../../wiki/database.md#current-state-and-event-history)                                                                                                                                                                                                                                                                                                                         |
| history                             | 1. Guided practice         | [PRIN@TOPIC:database//latest-accepted-update · The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update)                                                                                                                                                                                                                                                                                                                    |
| lookup                              | Exposure                   | [CMP:inspect-stored-state · Inspect stored state for a specific case](../../../competencies/cmp/inspect-stored-state.md)                                                                                                                                                                                                                                                                                                                                                          |
| lookup                              | 1. Assumed prerequisite    | [CONCEPT@TOPIC:database//composite-key · Composite key](../../../../wiki/database.md#composite-key)                                                                                                                                                                                                                                                                                                                                                                               |
| lookup                              | 1. Exposure                | [LVL@CMP:inspect-stored-state//select-record/basic · Inspect stored state for a specific case (select-record/basic)](../../../competencies/cmp/inspect-stored-state.md)                                                                                                                                                                                                                                                                                                           |
| lookup                              | 2. Exposure                | [CMP:inspect-stored-state · Inspect stored state for a specific case](../../../competencies/cmp/inspect-stored-state.md)                                                                                                                                                                                                                                                                                                                                                          |
| lookup                              | 3. Exposure                | [LVL@CMP:inspect-stored-state//compare-rows/basic · Inspect stored state for a specific case (compare-rows/basic)](../../../competencies/cmp/inspect-stored-state.md)                                                                                                                                                                                                                                                                                                             |
| group                               | Exposure                   | [CMP:reconcile-metric · Reconcile a metric with its source records](../../../competencies/cmp/reconcile-metric.md)<br>[CONCEPT@TOPIC:database//current-state-and-event-history · Current state and event history](../../../../wiki/database.md#current-state-and-event-history)<br>[PRIN@TOPIC:database//moving-preserves-total · Moving one item between groups preserves the total](../../../../wiki/database.md#moving-preserves-total)                                        |
| group                               | 1. Exposure                | [LVL@CMP:reconcile-metric//match-population/basic · Reconcile a metric with its source records (match-population/basic)](../../../competencies/cmp/reconcile-metric.md)                                                                                                                                                                                                                                                                                                           |
| forecast-counts                     | Guided practice            | [CMP:diagnose-discrepancy · Diagnose the cause of a discrepancy](../../../competencies/cmp/diagnose-discrepancy.md)<br>[CONCEPT@TOPIC:testing//test-oracle · Test oracle](../../../../wiki/testing.md#test-oracle)<br>[PRIN@TOPIC:database//moving-preserves-total · Moving one item between groups preserves the total](../../../../wiki/database.md#moving-preserves-total)                                                                                                     |
| forecast-counts                     | 1. Guided practice         | [CONCEPT@TOPIC:testing//test-oracle · Test oracle](../../../../wiki/testing.md#test-oracle)                                                                                                                                                                                                                                                                                                                                                                                       |
| forecast-counts                     | 1. Guided practice         | [PRIN@TOPIC:database//moving-preserves-total · Moving one item between groups preserves the total](../../../../wiki/database.md#moving-preserves-total)                                                                                                                                                                                                                                                                                                                           |
| forecast-counts                     | 2. Guided practice         | [LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · Diagnose the cause of a discrepancy (explain-mechanism/basic)](../../../competencies/cmp/diagnose-discrepancy.md)                                                                                                                                                                                                                                                                                                        |
| forecast-counts                     | 3. Independent practice    | [CONCEPT@TOPIC:testing//test-oracle · Test oracle](../../../../wiki/testing.md#test-oracle)                                                                                                                                                                                                                                                                                                                                                                                       |
| forecast-counts                     | 3. Independent practice    | [LVL@CMP:evaluate-check//find-escape/basic · Judge whether a check can detect a violation (find-escape/basic)](../../../competencies/cmp/evaluate-check.md)                                                                                                                                                                                                                                                                                                                       |
| ACT@LAB-07//EX-01//start            | 1. Guided practice         | [CMP:run-known-revision · Run a known revision](../../../competencies/cmp/run-known-revision.md)                                                                                                                                                                                                                                                                                                                                                                                  |
| ACT@LAB-07//EX-01//start            | 2. Guided practice         | [CMP:run-known-revision · Run a known revision](../../../competencies/cmp/run-known-revision.md)                                                                                                                                                                                                                                                                                                                                                                                  |
| ACT@LAB-07//EX-01//start            | 2. Guided practice         | [CMP:trace-behavior · Trace system behavior](../../../competencies/cmp/trace-behavior.md)                                                                                                                                                                                                                                                                                                                                                                                         |
| ACT@LAB-07//EX-02//inspect          | Independent practice       | [CMP:inspect-stored-state · Inspect stored state for a specific case](../../../competencies/cmp/inspect-stored-state.md)                                                                                                                                                                                                                                                                                                                                                          |
| ACT@LAB-07//EX-02//inspect          | 1. Independent practice    | [PRIN@TOPIC:database//latest-accepted-update · The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update)                                                                                                                                                                                                                                                                                                                    |
| ACT@LAB-07//EX-02//inspect          | 2. Assumed prerequisite    | [CONCEPT@TOPIC:database//composite-key · Composite key](../../../../wiki/database.md#composite-key)                                                                                                                                                                                                                                                                                                                                                                               |
| ACT@LAB-07//EX-02//inspect          | 3. Independent practice    | [LVL@CMP:inspect-stored-state//compare-rows/intermediate · Inspect stored state for a specific case (compare-rows/intermediate)](../../../competencies/cmp/inspect-stored-state.md)                                                                                                                                                                                                                                                                                               |
| ACT@LAB-07//EX-02//inspect          | 6. Independent practice    | [LVL@CMP:inspect-stored-state//compare-rows/intermediate · Inspect stored state for a specific case (compare-rows/intermediate)](../../../competencies/cmp/inspect-stored-state.md)                                                                                                                                                                                                                                                                                               |
| ACT@LAB-07//EX-02//inspect          | 7. Assumed prerequisite    | [CMP:locate-code · Locate code by responsibility](../../../competencies/cmp/locate-code.md)                                                                                                                                                                                                                                                                                                                                                                                       |
| ACT@LAB-07//EX-02//join             | 1. Assumed prerequisite    | [CONCEPT@TOPIC:database//composite-key · Composite key](../../../../wiki/database.md#composite-key)                                                                                                                                                                                                                                                                                                                                                                               |
| ACT@LAB-07//EX-02//join             | 1. Guided practice         | [LVL@CMP:inspect-stored-state//compare-rows/basic · Inspect stored state for a specific case (compare-rows/basic)](../../../competencies/cmp/inspect-stored-state.md)                                                                                                                                                                                                                                                                                                             |
| ACT@LAB-07//EX-02//join             | 2. Guided practice         | [LVL@CMP:trace-behavior//match-events/basic · Trace system behavior (match-events/basic)](../../../competencies/cmp/trace-behavior.md)                                                                                                                                                                                                                                                                                                                                            |
| ACT@LAB-07//EX-02//join             | 3. Guided practice         | [LVL@CMP:locate-code//find-handler/basic · Locate code by responsibility (find-handler/basic)](../../../competencies/cmp/locate-code.md)                                                                                                                                                                                                                                                                                                                                          |
| ACT@LAB-07//EX-02//page             | 3. Guided practice         | [LVL@CMP:locate-code//follow-calls/basic · Locate code by responsibility (follow-calls/basic)](../../../competencies/cmp/locate-code.md)                                                                                                                                                                                                                                                                                                                                          |
| ACT@LAB-07//EX-02//page             | 4. Guided practice         | [LVL@CMP:reconcile-metric//recompute-metric/basic · Reconcile a metric with its source records (recompute-metric/basic)](../../../competencies/cmp/reconcile-metric.md)                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-07//EX-03//predict          | 1. Assumed prerequisite    | [PRIN@TOPIC:database//latest-accepted-update · The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update)                                                                                                                                                                                                                                                                                                                    |
| ACT@LAB-07//EX-03//predict          | 2. Independent practice    | [LVL@CMP:diagnose-discrepancy//compare-causes/basic · Diagnose the cause of a discrepancy (compare-causes/basic)](../../../competencies/cmp/diagnose-discrepancy.md)                                                                                                                                                                                                                                                                                                              |
| ACT@LAB-07//EX-03//compare          | 1. Assumed prerequisite    | [CONCEPT@TOPIC:database//composite-key · Composite key](../../../../wiki/database.md#composite-key)                                                                                                                                                                                                                                                                                                                                                                               |
| ACT@LAB-07//EX-03//compare          | 1. Guided practice         | [LVL@CMP:reconcile-metric//match-population/basic · Reconcile a metric with its source records (match-population/basic)](../../../competencies/cmp/reconcile-metric.md)                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-07//EX-03//compare          | 2. Guided practice         | [LVL@CMP:reconcile-metric//recompute-metric/basic · Reconcile a metric with its source records (recompute-metric/basic)](../../../competencies/cmp/reconcile-metric.md)                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-07//EX-03//compare          | 3. Guided practice         | [LVL@CMP:trace-behavior//compare-trace/basic · Trace system behavior (compare-trace/basic)](../../../competencies/cmp/trace-behavior.md)                                                                                                                                                                                                                                                                                                                                          |
| ACT@LAB-07//EX-03//explain          | 1. Guided practice         | [LVL@CMP:reconcile-metric//recompute-metric/basic · Reconcile a metric with its source records (recompute-metric/basic)](../../../competencies/cmp/reconcile-metric.md)                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-07//EX-03//explain          | 1. Guided practice         | [LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · Diagnose the cause of a discrepancy (explain-mechanism/basic)](../../../competencies/cmp/diagnose-discrepancy.md)                                                                                                                                                                                                                                                                                                        |
| ACT@LAB-07//EX-03//explain          | 2. Guided practice         | [LVL@CMP:diagnose-discrepancy//challenge-explanation/basic · Diagnose the cause of a discrepancy (challenge-explanation/basic)](../../../competencies/cmp/diagnose-discrepancy.md)                                                                                                                                                                                                                                                                                                |
| ACT@LAB-07//EX-04//choose           | 1. Assumed prerequisite    | [PRIN@TOPIC:database//moving-preserves-total · Moving one item between groups preserves the total](../../../../wiki/database.md#moving-preserves-total)                                                                                                                                                                                                                                                                                                                           |
| ACT@LAB-07//EX-04//choose           | 2. Guided practice         | [CONCEPT@TOPIC:testing//test-oracle · Test oracle](../../../../wiki/testing.md#test-oracle)                                                                                                                                                                                                                                                                                                                                                                                       |
| ACT@LAB-07//EX-04//choose           | 2. Guided practice         | [LVL@CMP:evaluate-repairs//predict-patches/basic · Evaluate competing repairs (predict-patches/basic)](../../../competencies/cmp/evaluate-repairs.md)                                                                                                                                                                                                                                                                                                                             |
| ACT@LAB-07//EX-04//judge            | 1. Assumed prerequisite    | [CONCEPT@TOPIC:testing//test-oracle · Test oracle](../../../../wiki/testing.md#test-oracle)                                                                                                                                                                                                                                                                                                                                                                                       |
| ACT@LAB-07//EX-04//judge            | 2. Guided practice         | [LVL@CMP:evaluate-repairs//compare-runs/basic · Evaluate competing repairs (compare-runs/basic)](../../../competencies/cmp/evaluate-repairs.md)                                                                                                                                                                                                                                                                                                                                   |
| ACT@LAB-07//EX-04//judge            | 3. Guided practice         | [LVL@CMP:evaluate-repairs//judge-criteria/basic · Evaluate competing repairs (judge-criteria/basic)](../../../competencies/cmp/evaluate-repairs.md)                                                                                                                                                                                                                                                                                                                               |
| ACT@LAB-07//EX-04//judge            | 3. Guided practice         | [LVL@CMP:judge-compliance//judge-observations/basic · Judge compliance with supplied quality criteria (judge-observations/basic)](../../../competencies/cmp/judge-compliance.md)                                                                                                                                                                                                                                                                                                  |
| ACT@LAB-07//EX-04//vary             | 1. Guided practice         | [LVL@CMP:evaluate-check//strengthen-check/basic · Judge whether a check can detect a violation (strengthen-check/basic)](../../../competencies/cmp/evaluate-check.md)                                                                                                                                                                                                                                                                                                             |
| CHECK@QUIZ-07//q1                   | Quiz (independent)         | [CMP:explain-transformation · Explain how code transforms an input](../../../competencies/cmp/explain-transformation.md)                                                                                                                                                                                                                                                                                                                                                          |
| CHECK@QUIZ-07//q2                   | Quiz (independent)         | [CMP:locate-code · Locate code by responsibility](../../../competencies/cmp/locate-code.md)                                                                                                                                                                                                                                                                                                                                                                                       |
| CHECK@QUIZ-07//q3                   | Quiz (independent)         | [CMP:trace-behavior · Trace system behavior](../../../competencies/cmp/trace-behavior.md)                                                                                                                                                                                                                                                                                                                                                                                         |
| CHECK@QUIZ-07//q4                   | Quiz (independent)         | [CMP:diagnose-discrepancy · Diagnose the cause of a discrepancy](../../../competencies/cmp/diagnose-discrepancy.md)                                                                                                                                                                                                                                                                                                                                                               |
| CHECK@QUIZ-07//q5                   | Quiz (independent)         | [CMP:verify-access-rule · Verify an access rule](../../../competencies/cmp/verify-access-rule.md)                                                                                                                                                                                                                                                                                                                                                                                 |
| CHECK@LAB-07//EX-01//baseline-check | Demonstration (guided)     | [CMP:run-known-revision · Run a known revision](../../../competencies/cmp/run-known-revision.md)<br>[CMP:trace-behavior · Trace system behavior](../../../competencies/cmp/trace-behavior.md)                                                                                                                                                                                                                                                                                     |
| CHECK@LAB-07//EX-02//filter-demo    | Demonstration (guided)     | [PRIN@TOPIC:database//latest-accepted-update · The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update)<br>[LVL@CMP:trace-behavior//match-events/basic · Trace system behavior (match-events/basic)](../../../competencies/cmp/trace-behavior.md)<br>[LVL@CMP:inspect-stored-state//compare-rows/basic · Inspect stored state for a specific case (compare-rows/basic)](../../../competencies/cmp/inspect-stored-state.md) |
| CHECK@LAB-07//EX-03//replay-demo    | Demonstration (guided)     | [LVL@CMP:reconcile-metric//match-population/basic · Reconcile a metric with its source records (match-population/basic)](../../../competencies/cmp/reconcile-metric.md)<br>[LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · Diagnose the cause of a discrepancy (explain-mechanism/basic)](../../../competencies/cmp/diagnose-discrepancy.md)                                                                                                                             |
| CHECK@LAB-07//EX-04//repeat-demo    | Demonstration (guided)     | [CONCEPT@TOPIC:testing//test-oracle · Test oracle](../../../../wiki/testing.md#test-oracle)<br>[LVL@CMP:evaluate-check//find-escape/basic · Judge whether a check can detect a violation (find-escape/basic)](../../../competencies/cmp/evaluate-check.md)                                                                                                                                                                                                                        |
| CHECK@LAB-07//EX-04//claim          | Written response (unknown) | [CONCEPT@TOPIC:testing//test-oracle · Test oracle](../../../../wiki/testing.md#test-oracle)<br>[LVL@CMP:evaluate-check//find-escape/basic · Judge whether a check can detect a violation (find-escape/basic)](../../../competencies/cmp/evaluate-check.md)                                                                                                                                                                                                                        |

## Operations and tools

Each row shows one expected path.
Students may take another path.
Results describe what to look for.
Only tools identified in the pilot or its linked instructions are named.

| Activity                   | Operations and tools                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| keys                       | OP@PLAN-07//ACT:keys//match-voter-account · Browse the choices and match a voter to an account. The poll and voter together identify a choice. (Exposure · [TOOL@TOPIC:database//pgadmin · pgAdmin](../../../../wiki/database.md#pgadmin))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| identify                   | OP@PLAN-07//ACT:identify//mark-affected-row · Mark the row affected by the switch. The marked row belongs to voter 8 in poll 41. (Guided practice · No tools)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| history                    | OP@PLAN-07//ACT:history//tally-updates-separately · Tally the ordered updates and the current rows separately. Poll 41 has A/B counts of 1/2 for events and 1/1 for current choices. (Guided practice · No tools)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| lookup                     | OP@PLAN-07//ACT:lookup//filter-choices · Identify the two key columns and filter the choices by poll and voter. The query returns B for voter 8 in poll 41. (Exposure · [TOOL@TOPIC:database//pgadmin · pgAdmin](../../../../wiki/database.md#pgadmin))<br>OP@PLAN-07//ACT:lookup//join-accounts · Join accounts by voter ID. Each returned ID has a matching name. (Exposure · [TOOL@TOPIC:database//pgadmin · pgAdmin](../../../../wiki/database.md#pgadmin))<br>OP@PLAN-07//ACT:lookup//rerun-after-switch · After voter 8 switches to A in poll 41, rerun the lookup in a separate session. The committed choice is A. Voter 9’s choice and the row in poll 42 are unchanged. (Exposure · [TOOL@TOPIC:database//pgadmin · pgAdmin](../../../../wiki/database.md#pgadmin))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| group                      | OP@PLAN-07//ACT:group//group-before-after · Group choices before and after filtering to poll 41. A/B changes from 2/1 across both polls to 1/1 in poll 41. (Exposure · [TOOL@TOPIC:database//pgadmin · pgAdmin](../../../../wiki/database.md#pgadmin))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| forecast-counts            | OP@PLAN-07//ACT:forecast-counts//predict-groups · Predict the groups after voter 9 switches to A. A/B should be 2/0. The reported 1/1 has the right total but the wrong distribution. (Guided practice · No tools)<br>OP@PLAN-07//ACT:forecast-counts//trace-divergence · Trace stored choices through tally input and output to the API response. The stage where the counts diverge is identified. (Guided practice · No tools)<br>OP@PLAN-07//ACT:forecast-counts//judge-unseen-case · Judge the switch-back case alone against total-only and per-choice oracles. The reported 1/1 is now correct per choice; the verdict follows the shown case, not the previous one. (Independent practice · No tools)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ACT@LAB-07//EX-01//start   | OP@LAB-07//EX-01//ACT:start//start-and-launch · Check the checkout, start the database, build the client and launch the server with the revision label. The local page loads from the labelled run. (Guided practice · [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../../../../wiki/containers/storage.md#docker-compose), [TOOL@TOPIC:python//uv · uv](../../../../wiki/python.md#uv), [TOOL@TOPIC:devshell//pnpm · pnpm](../../../../wiki/devshell.md#pnpm))<br>OP@LAB-07//EX-01//ACT:start//reload-and-match · Reload as Mira, check both polls and match the response ID to the logged request and revision. Polls 17 and 18 are in draft and the event identifies the expected revision. (Guided practice · [TOOL@TOPIC:browser//browser-devtools · Browser DevTools](../../../../wiki/browser.md#browser-devtools), [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| ACT@LAB-07//EX-02//inspect | OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts · Predict the counts after Ana’s switch in poll 17. The prediction assigns one vote to each choice. (Independent practice · No tools)<br>OP@LAB-07//EX-02//ACT:inspect//select-key · Identify the two filters for Ana’s vote in poll 17. The lookup needs both poll and voter. (Assumed prerequisite · No tools)<br>OP@LAB-07//EX-02//ACT:inspect//adapt-lookup · Adapt the lookup to isolate Ana’s vote before the switch. The selected row shows A in poll 17. (Independent practice · [TOOL@TOPIC:database//psql · psql](../../../../wiki/database.md#psql))<br>OP@LAB-07//EX-02//ACT:inspect//save-choices · Save the current choices for both polls before changing the vote. Poll 17 has two A votes and poll 18 has Ana’s A. (Independent practice · [TOOL@TOPIC:database//psql · psql](../../../../wiki/database.md#psql))<br>OP@LAB-07//EX-02//ACT:inspect//capture-switch · Preserve the Network log and capture Ana’s switch to B in poll 17. The vote request carries B and the response includes a request ID. (Assumed prerequisite · [TOOL@TOPIC:browser//browser · Browser](../../../../wiki/browser.md#browser), [TOOL@TOPIC:browser//browser-devtools · Browser DevTools](../../../../wiki/browser.md#browser-devtools))<br>OP@LAB-07//EX-02//ACT:inspect//repeat-lookup · Repeat the lookup with the same filters. The selected row now shows B. (Independent practice · [TOOL@TOPIC:database//psql · psql](../../../../wiki/database.md#psql))<br>OP@LAB-07//EX-02//ACT:inspect//locate-handler · Locate the vote handler in source. The handler matches the captured request. (Assumed prerequisite · [TOOL@TOPIC:devshell//vs-code · VS Code](../../../../wiki/devshell.md#vs-code)) |
| ACT@LAB-07//EX-02//join    | OP@LAB-07//EX-02//ACT:join//join-accounts · Join the choices to accounts and compare with the saved rows from before the switch. Ben’s choice and Ana’s vote in poll 18 stay unchanged. (Guided practice · [TOOL@TOPIC:database//psql · psql](../../../../wiki/database.md#psql))<br>OP@LAB-07//EX-02//ACT:join//match-request-id · Match the vote response’s X-Request-ID to the server event. The request ID links the event to the switch. The database lookup shows that Ana’s new choice was stored. (Guided practice · [TOOL@TOPIC:browser//browser-devtools · Browser DevTools](../../../../wiki/browser.md#browser-devtools), [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../../../../wiki/shell.md#terminal-and-shell))<br>OP@LAB-07//EX-02//ACT:join//trace-handler-write · Trace the event to the write in the handler. The write uses the matching poll and voter. (Guided practice · [TOOL@TOPIC:devshell//vs-code · VS Code](../../../../wiki/devshell.md#vs-code))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ACT@LAB-07//EX-02//page    | OP@LAB-07//EX-02//ACT:page//refresh-personal-choice · Refresh as Ana before closure and check her personal choice. Ana sees B in poll 17. (Assumed prerequisite · [TOOL@TOPIC:browser//browser · Browser](../../../../wiki/browser.md#browser))<br>OP@LAB-07//EX-02//ACT:page//close-and-switch-user · Close poll 17 as Mira and switch back to Ana. Poll 17 is closed and Ana can request results. (Assumed prerequisite · [TOOL@TOPIC:browser//browser · Browser](../../../../wiki/browser.md#browser))<br>OP@LAB-07//EX-02//ACT:page//follow-results-handler · Follow the results handler to the poll filter and tally. The query selects poll 17 and the tally counts each selected choice. (Guided practice · [TOOL@TOPIC:devshell//vs-code · VS Code](../../../../wiki/devshell.md#vs-code))<br>OP@LAB-07//EX-02//ACT:page//compare-displayed-counts · Refresh poll 17, identify the response that supplied the displayed counts and compare both sets of counts with the prediction. Both show 1/1 for the two current choices. (Guided practice · [TOOL@TOPIC:browser//browser · Browser](../../../../wiki/browser.md#browser), [TOOL@TOPIC:browser//browser-devtools · Browser DevTools](../../../../wiki/browser.md#browser-devtools))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ACT@LAB-07//EX-03//predict | OP@LAB-07//EX-03//ACT:predict//identify-latest · Identify the latest accepted choice for Ana in poll 17. The switch to B supersedes A. (Assumed prerequisite · No tools)<br>OP@LAB-07//EX-03//ACT:predict//predict-stored-choice · Predict Ana’s stored choice under each explanation. A lost switch predicts A. A counting error allows B. (Independent practice · No tools)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ACT@LAB-07//EX-03//compare | OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · Group the choices with and without the poll filter. Poll 18 adds one A. (Guided practice · [TOOL@TOPIC:database//psql · psql](../../../../wiki/database.md#psql))<br>OP@LAB-07//EX-03//ACT:compare//predict-faulty-counts · Predict both faulty counts and the working tally before running the script. The predictions are 3/0 across polls, 2/0 for poll 17 and 1/1 with the working tally. (Guided practice · No tools)<br>OP@LAB-07//EX-03//ACT:compare//record-replay-inputs · Record the inputs and counts for the change, candidate A and the restored baseline. Filtering removes one A but the faulty tally still reports 2/0. (Guided practice · [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:python//uv · uv](../../../../wiki/python.md#uv), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| ACT@LAB-07//EX-03//explain | OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows · Compare the two recorded tallies for poll 17 with the SQL rows. The faulty tally credits both votes to A while the working tally gives 1/1. (Guided practice · No tools)<br>OP@LAB-07//EX-03//ACT:explain//compare-live-with-replay · Refresh as Ana and compare the live results response with the replay. The API gives 1/1. The faulty outputs occurred only in the replay. (Guided practice · [TOOL@TOPIC:browser//browser · Browser](../../../../wiki/browser.md#browser), [TOOL@TOPIC:browser//browser-devtools · Browser DevTools](../../../../wiki/browser.md#browser-devtools))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| ACT@LAB-07//EX-04//choose  | OP@LAB-07//EX-04//ACT:choose//fix-total · Determine the total when a vote moves between choices. Changing a choice preserves the number of votes. (Assumed prerequisite · No tools)<br>OP@LAB-07//EX-04//ACT:choose//choose-pair-predict · Choose a pair and predict the required counts and both candidates’ outputs. Two A votes require 2/0 and two B votes require 0/2. The split returns 1/1 for either pair. (Guided practice · No tools)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ACT@LAB-07//EX-04//judge   | OP@LAB-07//EX-04//ACT:judge//set-oracle · Use the prediction as the reference for both runs. Both candidates are judged against the same expected counts. (Assumed prerequisite · No tools)<br>OP@LAB-07//EX-04//ACT:judge//run-both-functions · Run both functions on identical inputs and compare totals and per-choice counts. The split fails on a matching pair. The other candidate passes the sample. (Guided practice · [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:python//uv · uv](../../../../wiki/python.md#uv), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter))<br>OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · Give a verdict for each function and rerun the chosen function on both cases. The working tally passes both cases. The split preserves the total but violates the per-choice rule. (Guided practice · [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:python//uv · uv](../../../../wiki/python.md#uv), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ACT@LAB-07//EX-04//vary    | OP@LAB-07//EX-04//ACT:vary//predict-partner-output · Predict their outputs for the partner’s input and run the revised check. The observed counts support a verdict limited to the tested case. (Guided practice · [TOOL@TOPIC:integration//git · Git](../../../../wiki/integration.md#git), [TOOL@TOPIC:python//uv · uv](../../../../wiki/python.md#uv), [TOOL@TOPIC:python//python-interpreter · Python interpreter](../../../../wiki/python.md#python-interpreter))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

## Assessment coverage

Sample the working trace and the candidate verdicts.
The [grading cases](../../../assessment/assessment.md#week-7-counting-checks) require a separate submitted build and checker.
No points follow from a replay alone.

Levels describe what the prompt can reveal.
Individual attainment depends on the response and help received.

| Check                                               | What to check                                                                                                     | Guidance and limits                                                    | Indicator levels                                                                                                   |
| --------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Demonstration · CHECK@LAB-07//EX-01//baseline-check | Show the two draft polls and match the page request to a log event for the recorded revision.                     | guided · The revision label is supplied at startup.                    | Indicator levels unresolved                                                                                        |
| Demonstration · CHECK@LAB-07//EX-02//filter-demo    | Match the request, changed row and refreshed 1/1 result and explain the unchanged control.                        | guided · A guided trace cannot establish independent selection.        | Can assess LVL@CMP:trace-behavior//match-events/basic, LVL@CMP:inspect-stored-state//compare-rows/basic            |
| Demonstration · CHECK@LAB-07//EX-03//replay-demo    | Explain the extra row and contrast the faulty allocation with the working tally.                                  | guided · A replay cannot demonstrate debugger use.                     | Can assess LVL@CMP:reconcile-metric//match-population/basic, LVL@CMP:diagnose-discrepancy//explain-mechanism/basic |
| Demonstration · CHECK@LAB-07//EX-04//repeat-demo    | Show a pair on which both totals pass and only one candidate gives the required counts.                           | guided · A supplied pair cannot establish independent input selection. | Can assess LVL@CMP:evaluate-check//find-escape/basic                                                               |
| Written response · CHECK@LAB-07//EX-04//claim       | Explain how a total-only check can miss incorrect per-choice counts and limit the verdict to the tested behavior. | unknown · Report completeness cannot establish sound judgment.         | Can assess LVL@CMP:evaluate-check//find-escape/basic                                                               |
