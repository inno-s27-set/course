<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-*/plan.ncl, design/studies/ta-workload/scenarios.ncl or their imports instead.
Regenerate with render_workload.py.
-->

# Can the course fit its time budget?

The [course constraint](../constraints/con/course-workload.md) gives 81 clock hours.
Ten lectures and eleven labs reserve 48 hours, leaving 33 for independent work.
Session budgets recorded so far total 48 hours against that reservation.
The budgets match.
Missing sessions remain reserved.
Check individual weeks for overruns even when the totals agree.

## Student minutes by week

Open a week to inspect the estimates.
The lab includes the routine and exercises.
The [shared routine](../curriculum/scope.md#student-and-staff-time) includes 15 for the quiz, 20 for fork and setup, 25 for peer review, 20 for recovery and debrief.
The quiz column shows time already inside the routine or the first Week 10 task.
Week 10 work excludes that quiz and includes submission in class.
Week 11 reserves the group session for [defenses](#defense-capacity).
Each eligible student has one slot.
Detailed activity minutes sit inside the exercise estimates.
Without detail only the task budgets are available.
The last column flags deviations from session lengths and lab allocations.
A fit covers the budget only.

| Week                                      | Lecture | Lab | Routine | Quiz | Exercises or defense                   | Setup and catch-up | Revision | Budget check |
| ----------------------------------------- | ------: | --: | ------: | ---: | -------------------------------------- | -----------------: | -------: | ------------ |
| [1](../plans/plan/PLAN-01/activities.md)  |      90 | 180 |       0 |    0 | 110 + 25 + 45 = 180 (180 detailed)     |                120 |        0 | Fits         |
| [2](../plans/plan/PLAN-02/activities.md)  |      90 | 180 |      80 |   15 | 10 + 25 + 35 + 30 = 100 (100 detailed) |                120 |       30 | Fits         |
| [3](../plans/plan/PLAN-03/activities.md)  |      90 | 180 |      80 |   15 | 5 + 10 + 35 + 50 = 100 (100 detailed)  |                120 |       30 | Fits         |
| [4](../plans/plan/PLAN-04/activities.md)  |      90 | 180 |      80 |   15 | 35 + 35 + 30 = 100 (100 detailed)      |                120 |       30 | Fits         |
| [5](../plans/plan/PLAN-05/activities.md)  |      90 | 180 |      80 |   15 | 10 + 20 + 30 + 40 = 100                |                120 |       30 | Fits         |
| [6](../plans/plan/PLAN-06/activities.md)  |      90 | 180 |      80 |   15 | 10 + 25 + 30 + 35 = 100                |                120 |       30 | Fits         |
| [7](../plans/plan/PLAN-07/activities.md)  |      90 | 180 |      80 |   15 | 10 + 35 + 30 + 25 = 100 (100 detailed) |                120 |       30 | Fits         |
| [8](../plans/plan/PLAN-08/activities.md)  |      90 | 180 |      80 |   15 | 10 + 20 + 35 + 35 = 100                |                120 |       30 | Fits         |
| [9](../plans/plan/PLAN-09/activities.md)  |      90 | 180 |      80 |   15 | 10 + 25 + 40 + 25 = 100                |                120 |       30 | Fits         |
| [10](../plans/plan/PLAN-10/activities.md) |      90 | 180 |       0 |   15 | 15 + 75 + 75 = 165                     |                120 |       30 | Fits         |
| [11](../plans/plan/PLAN-11/activities.md) |       0 | 180 |       0 |    0 | 150 + 30 (slots and buffer) = 180      |                  0 |        0 | Fits         |

The [independent allowance](../curriculum/weeks.md#timing-assumptions) reserves 20 hours for setup and catch-up, including [Lab 0](../curriculum/weeks.md#lab-0-and-the-first-meeting) in Week 1.
Splitting the [revision budget](../curriculum/scope.md#student-and-staff-time) equally gives 30 minutes before each of nine quizzes (4.5 hours).
That leaves 8.5 unallocated hours across the course.
No observed student durations are available here.
Time [setup and verification](../curriculum/weeks.md#practice-budget) with first-year students before relying on the estimates.

## Staff minutes per group

One TA covers [one group of 25](../constraints/con/group-staffing.md).
Staff setup, fixture preparation, quiz entry and [marking frozen work](../assessment/grading.md#pilot-before-setting-policy) need separate measurements.
Their durations are unavailable.
[Practical checks](../assessment/assessment.md#frequency) run alongside student work.
Six or seven two-minute visits would take 12–14 minutes before transitions and follow-up.
The [workload study](../studies/ta-workload/README.md) instead models 3-minute checks with help requests, optional checks and departure reviews.
Its [hypothetical arrivals](../studies/ta-workload/scenarios.ncl) leave 5 minutes for briefing after the quiz and 10 for closing.
Compare required visits served with requests.
Clustering can leave requests unanswered even when total minutes appear sufficient.

| Week | Scenario                                                        | Visit minutes requested | Visit minutes served | Required checks served |
| ---- | --------------------------------------------------------------- | ----------------------: | -------------------: | ---------------------: |
| 2    | Late rush                                                       |                      97 |                   70 |                    6/9 |
| 2    | Six earlier checks                                              |                      97 |                   80 |                    9/9 |
| 3    | Late rush                                                       |                      97 |                   70 |                    6/9 |
| 3    | Six earlier checks                                              |                      97 |                   80 |                    9/9 |
| 4    | Late rush                                                       |                      97 |                   70 |                    6/9 |
| 4    | Six earlier checks                                              |                      97 |                   80 |                    9/9 |
| 5    | Unavailable · needs timed activities with practical checkpoints |                       — |                    — |                      — |
| 6    | Unavailable · needs timed activities with practical checkpoints |                       — |                    — |                      — |
| 7    | Late rush                                                       |                      97 |                   70 |                    6/9 |
| 7    | Six earlier checks                                              |                      97 |                   80 |                    9/9 |
| 8    | Unavailable · needs timed activities with practical checkpoints |                       — |                    — |                      — |
| 9    | Unavailable · needs timed activities with practical checkpoints |                       — |                    — |                      — |

## Defense capacity

Plan for [the full group](../constraints/con/defense-capacity.md) even if some students pass early.
Use the [pilot slot](../assessment/competency-evidence.md#what-the-exam-can-establish) and the [Week 11 schedule](../plans/plan/PLAN-11/activities.md).
Allow 5 minutes live and 1 minute for scoring and transition per student. 25 slots need 150 minutes, including 25 for scoring and transitions.
Slot allocation of 150 minutes · fits.
With 180 minutes available, 30 minutes remain for delays.
A TA covering two groups needs separate sessions.
The [timetable](../constraints/con/exam-timetable.md) still needs confirmation.
