# Preparation review for TASK-126

TASK-191.18 snapshot, 25 December 2026.
Read the [instructor report](../../views/preparation.md) alongside the [revision tables](../../../students/revision.md).
Under doc-9, **no curriculum gap is confirmed**.
The evidence also cannot certify readiness for independent assessment.

## Reconcile the weeks

Count each demand by its triggering week.
Indirect paths and unresolved endpoints are overlapping subsets of paths.
The final column lists evidence unavailable at the time of this snapshot.
Week links open the current plans.
Partial reviews also limit conclusions.

| Week                                     | Paths | Indirect | Unresolved | Unavailable                                                   |
| ---------------------------------------- | ----- | -------- | ---------- | ------------------------------------------------------------- |
| [1](../../plans/plan/PLAN-01/README.md)  | 34    | 3        | 4          | Lecture and reading, starter and commands                     |
| [2](../../plans/plan/PLAN-02/README.md)  | 38    | 5        | 12         | Quiz items, lecture and reading, starter, commands and checks |
| [3](../../plans/plan/PLAN-03/README.md)  | 89    | 14       | 28         | Quiz items, pilot implementation                              |
| [4](../../plans/plan/PLAN-04/README.md)  | 92    | 21       | 19         | Quiz items, starter and rehearsal                             |
| [5](../../plans/plan/PLAN-05/README.md)  | 36    | 6        | 13         | Quiz items, lecture, starter                                  |
| [6](../../plans/plan/PLAN-06/README.md)  | 32    | 4        | 12         | Quiz items, lecture, pilot                                    |
| [7](../../plans/plan/PLAN-07/README.md)  | 151   | 29       | 20         | Quiz items                                                    |
| [8](../../plans/plan/PLAN-08/README.md)  | 41    | 12       | 11         | Quiz items, lecture, CI and local pilots                      |
| [9](../../plans/plan/PLAN-09/README.md)  | 28    | 5        | 11         | Quiz items, lecture, pilot                                    |
| [10](../../plans/plan/PLAN-10/README.md) | 34    | 7        | 8          | Quiz items, lecture                                           |
| [11](../../plans/plan/PLAN-11/README.md) | 12    | 3        | 2          | Defense workspace                                             |
| Total                                    | 587   | 109      | 140        |                                                               |

## Why 586 paths remain unknown

The [analysis](../../helpers/course_coverage.py) compares strictly earlier opportunities within each evidence stream.
Of 169 review records, 140 are partial and 26 unavailable.
The three complete records cover the Week 1 quiz schedule and Week 11 format and participation.
None names an item reviewed from course start through use.
Consequently no path qualifies for a finding of missing or late introduction or insufficient preparation.

| Introduction | Preparation | Paths | Interpretation                                                                                     |
| ------------ | ----------- | ----- | -------------------------------------------------------------------------------------------------- |
| Unknown      | Unknown     | 140   | Unresolved identities prevent matching history. No cycles were found.                              |
| Unknown      | Unknown     | 347   | Known identity, neither positive judgement established                                             |
| Earlier      | Unknown     | 86    | 45 lack a performance target. For 41 no eligible earlier opportunity matched the action and scope. |
| Unknown      | Sufficient  | 13    | Practice can prepare an action without proving an explanation or demonstration.                    |
| Earlier      | Sufficient  | 1     | Authored Week 7 composite key application, EX-02 inspect operation 2                               |

The first four rows explain the total without a counting defect.
Across the 446 unknown paths with known identities, 169 lack a performance target.
Timing also matters.
Of 447 resolved paths, 127 lack a known position.
These counts overlap.
Do not turn an unordered link, Software Project expectation or diagnostic observation into earlier teaching.

## Assessment and follow-up

Of 147 direct checks, 46 are planned quiz records.
Sessions 2–10 have five blueprint checks each plus one Week 7 plan summary.
That summary adds no question.
[Quiz 1 covers Week 1 and subsequent quizzes mix four preceding-week questions with one earlier question](../../assessment/assessment.md).
The 66 quiz paths include indirect requirements.
Blueprints cannot establish actual item difficulty or support.

Weeks 3, 4 and 7 contribute 18 planned assessment checks.
Weeks 10 and 11 contribute 12 planned exam checks and Week 10 contributes seven authored exam checks.
Separate the optional early defense from the remaining students’ defense.
The remaining direct checks comprise two planned lecture, 26 planned lab and 36 authored lab checks.
All check paths remain unknown.
For TASK-126, verify where students independently select evidence and justify repairs before defense.
Supplied walkthroughs alone cannot establish changed-case practice.

TASK-192 tracks evidence verification, including two planned introduction-only warnings outside the demand counts.

- [Week 7 pgAdmin](../../plans/plan/PLAN-07/README.md) models lookup.
  The [local exercise uses psql](../../delivery/trace-vote.md#find-the-changed-row-and-explain-both-counts).
  Verify whether students must operate pgAdmin before requiring practice in that tool.
- Week 9’s “aggregate, log event and trace span” groups three forms of evidence under an unresolved label.
  [Dashboard reconciliation and request tracing](../../plans/plan/PLAN-09/README.md) use different identities.
  Verify which choices students make before crediting independent selection for frequency, occurrence or duration.
