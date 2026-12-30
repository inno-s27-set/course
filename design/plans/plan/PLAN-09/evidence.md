<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-09/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-09 · Week 9 · Evidence

[Overview](README.md) · [Activities](activities.md) · [Evidence](evidence.md) · [Instructor brief](brief.md) · [Edit plan](plan.ncl)

## Weekly intent and evidence

Compare the [plan](plan.ncl) with mapped opportunities.
Only exact actions and levels match.
Assumptions and checks establish no individual attainment.
Missing checks invite review only.

### Assumed on entry

Undecided — knowledge, competencies, tools.

- Background · CMP:trace-behavior — Prior staging and handler work expected.
  Timeout correlation without a response remains unverified. ([design/plans/plan/PLAN-09/plan.ncl · requires](../../../../design/plans/plan/PLAN-09/plan.ncl)).
  Earlier weeks — Introduction · [W2 lecture · PLAN-02/lecture](../../../../lectures/lecture-02/session.ncl) · planned<br>Introduction · [W5 lecture · PLAN-05/lecture](../../../../lectures/lecture-05/session.ncl) · planned<br>Introduction · [W6 lecture · PLAN-06/lecture](../../../../lectures/lecture-06/session.ncl) · planned
- Background · TOOL@TOPIC:integration//git — Select a revision check only if evidence suggests stale deployment. ([design/delivery/evaluate-evidence.md#L202-L206](../../../../design/delivery/evaluate-evidence.md#L202-L206)).
  Earlier weeks — Demonstration · [W1 lecture · PLAN-01/lecture](../../../../lectures/lecture-01/session.ncl) · planned<br>Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · LVL@CMP:prepare-change//check-reversal/basic · guided<br>Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · LVL@CMP:prepare-change//stage-edits/basic · guided
- Background · TOOL@TOPIC:containers/storage//docker — Select a service check if evidence suggests a stopped service.
  No universal Docker requirement. ([design/delivery/evaluate-evidence.md#L202-L206](../../../../design/delivery/evaluate-evidence.md#L202-L206)).
  Earlier weeks — Practice · [W1 lab · OP@LAB-01//EX-01//ACT:checkout//docker-version](../../../../labs/lab-01/lab/exercises/exercise-01/exercise.ncl) · planned · LVL@CMP:run-known-revision//read-docker-version/basic · guided<br>Practice · [W3 lab · OP@LAB-03//EX-03//ACT:compare//compare-mount](../../../../labs/lab-03/lab/exercises/exercise-03/exercise.ncl) · planned · LVL@CMP:recover-service//inspect-mount/basic · guided<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//recreate-postgresql](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · LVL@CMP:recover-service//inspect-mount/basic · guided<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · LVL@CMP:recover-service//inspect-mount/basic · guided · changed case<br>Practice · [W3 lab · OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging](../../../../labs/lab-03/lab/exercises/exercise-04/exercise.ncl) · planned · LVL@CMP:recover-service//inspect-mount/basic · guided

### Expected and scheduled outcomes

Separate duplicate events from failed requests and judge the load report against the requirement.
Use staff instrumentation and seeded activity.
Defer alert configuration, tracing setup and load generation.

Introductions include demonstrations.
Incidental tool use earns no practice credit.

- **[Expected](plan.ncl)** · `CONCEPT@TOPIC:testing//measurement-boundary` · apply · No mapped practice or check
- **[Expected](plan.ncl)** · `LVL@CMP:reconcile-metric//group-records/basic` · No mapped introduction or practice or check
- **[Expected](plan.ncl)** · `TOOL@TOPIC:observability//openobserve` · No mapped practice or check
  - Demonstration · [W9 lecture · PLAN-09/lecture](../../../../lectures/lecture-09/session.ncl) · planned
- **Additional** · `CONCEPT@TOPIC:integration//ci-outcome` · apply
  - Check · [W9 quiz · OP@QUIZ-09//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply
- **Additional** · `CONCEPT@TOPIC:testing//test-oracle` · apply
  - Check · [W9 quiz · OP@QUIZ-09//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply
- **Additional** · `LVL@CMP:judge-compliance//judge-observations/basic`
  - Check · [W9 quiz · OP@QUIZ-09//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply
- **Additional** · `LVL@CMP:evaluate-repairs//judge-criteria/basic`
  - Check · [W9 quiz · OP@QUIZ-09//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply
- **Additional** · `PRIN@TOPIC:database//latest-accepted-update` · apply
  - Check · [W9 quiz · OP@QUIZ-09//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply
- **Exposure** · `CONCEPT@TOPIC:testing//measurement-boundary`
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
Missing evidence leaves [preparation](../../../views/preparation.md) unknown.

- **Unknown decision scope** · `CONCEPT@TOPIC:integration//ci-outcome` · apply — Check · [W9 quiz · OP@QUIZ-09//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply
  - Earlier weeks — Practice · [W2 lab · OP@LAB-02//EX-03//ACT:review//review](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided<br>Check · [W2 lab checkpoint · OP@LAB-02//EX-03//CHECK:review//show](../../../../labs/lab-02/lab/exercises/exercise-03/exercise.ncl) · planned · guided
- **Unknown decision scope** · `CONCEPT@TOPIC:testing//test-oracle` · apply — Check · [W9 quiz · OP@QUIZ-09//CHECK:q2//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply
  - Earlier weeks — Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//predict-groups](../../../../lectures/lecture-07/session.ncl) · planned · guided · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lecture · OP@PLAN-07//ACT:forecast-counts//judge-unseen-case](../../../../lectures/lecture-07/session.ncl) · planned · independent · changed case · Ask pairs to name the next values to inspect if the total agrees.
    Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>Practice · [W7 lab · OP@LAB-07//EX-04//ACT:choose//choose-pair-predict](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided<br>Check · [W7 lab checkpoint · OP@LAB-07//EX-04//CHECK:repeat-demo//predict-counts](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown decision scope** · `LVL@CMP:judge-compliance//judge-observations/basic` — Check · [W9 quiz · OP@QUIZ-09//CHECK:q3//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply
  - Earlier weeks — Practice · [W7 lab · OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown decision scope** · `LVL@CMP:evaluate-repairs//judge-criteria/basic` — Check · [W9 quiz · OP@QUIZ-09//CHECK:q4//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply
  - Earlier weeks — Practice · [W7 lab · OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun](../../../../labs/lab-07/lab/exercises/exercise-04/exercise.ncl) · planned · guided
- **Unknown decision scope** · `PRIN@TOPIC:database//latest-accepted-update` · apply — Check · [W9 quiz · OP@QUIZ-09//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply
  - Earlier weeks — Practice · [W1 lecture · OP@PLAN-01//ACT:dict-prediction//dict-prediction](../../../../lectures/lecture-01/session.ncl) · planned · guided · Supply the loop and blank trace rows.<br>Practice · [W1 lab · OP@LAB-01//EX-02//ACT:trace//trace](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Check · [W1 lab checkpoint · OP@LAB-01//EX-02//CHECK:overwrite//show](../../../../labs/lab-01/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W2 lab · OP@LAB-02//EX-02//ACT:trace//trace](../../../../labs/lab-02/lab/exercises/exercise-02/exercise.ncl) · planned · guided<br>Practice · [W7 lecture · OP@PLAN-07//ACT:history//tally-updates-separately](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.<br>Practice · [W7 lab · OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts](../../../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl) · planned · independent<br>Check · [W8 quiz · OP@QUIZ-08//CHECK:q1//select](../../../../assessment/quizzes/quiz/QUIZ-08.ncl) · quiz-start · planned · independent · apply
- **Unknown earlier action** · `CONCEPT@TOPIC:database//current-state-and-event-history` · explain — Check · [W9 quiz · OP@QUIZ-09//CHECK:q5//select](../../../../assessment/quizzes/quiz/QUIZ-09.ncl) · quiz-start · planned · independent · apply
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · [wiki/database.md#latest-accepted-update](../../../../wiki/database.md#latest-accepted-update)
  - Action unknown — Practice · [W7 lecture · ACT@PLAN-07//history](../../../../lectures/lecture-07/session.ncl) · planned · guided · Collect predictions before displaying the current view.
    Ask what information would be missing without the order.
- **Unknown mapping** · `Identify the counting unit and group its records by ID` — Introduction · [W9 lecture · PLAN-09/lecture](../../../../lectures/lecture-09/session.ncl) · planned
  - [Prerequisite](../../../curriculum/prerequisites.ncl) · Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · [design/competencies/cmp/reconcile-metric.md#L12-L18](../../../../design/competencies/cmp/reconcile-metric.md#L12-L18)

## Teaching links

Demonstrations show what a prompt asks for.
Actual performance and help received can vary.
Unlisted items have unknown coverage.

| Source            | Role               | Item                                                                                                                                                                                                                                                                                                                                      |
| ----------------- | ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Lecture           | Exposure           | [CONCEPT@TOPIC:testing//measurement-boundary · Measurement boundary](../../../../wiki/testing.md#measurement-boundary)<br>[CMP:reconcile-metric · Reconcile a metric with its source records](../../../competencies/cmp/reconcile-metric.md)<br>[CMP:trace-behavior · Trace system behavior](../../../competencies/cmp/trace-behavior.md) |
| CHECK@QUIZ-09//q1 | Quiz (independent) | [CONCEPT@TOPIC:integration//ci-outcome · CI check outcome](../../../../wiki/integration.md#ci-outcome)                                                                                                                                                                                                                                    |
| CHECK@QUIZ-09//q2 | Quiz (independent) | [CONCEPT@TOPIC:testing//test-oracle · Test oracle](../../../../wiki/testing.md#test-oracle)                                                                                                                                                                                                                                               |
| CHECK@QUIZ-09//q3 | Quiz (independent) | [LVL@CMP:judge-compliance//judge-observations/basic · Judge compliance with supplied quality criteria (judge-observations/basic)](../../../competencies/cmp/judge-compliance.md)                                                                                                                                                          |
| CHECK@QUIZ-09//q4 | Quiz (independent) | [LVL@CMP:evaluate-repairs//judge-criteria/basic · Evaluate competing repairs (judge-criteria/basic)](../../../competencies/cmp/evaluate-repairs.md)                                                                                                                                                                                       |
| CHECK@QUIZ-09//q5 | Quiz (independent) | [PRIN@TOPIC:database//latest-accepted-update · The latest accepted update determines a replacement value](../../../../wiki/database.md#latest-accepted-update)                                                                                                                                                                            |
