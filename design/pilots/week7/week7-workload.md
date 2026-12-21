# Week 7 · Can one TA cover 25 students?

In the late rush scenario, moving six required checks to the first repair lets the TA finish all nine required checks and handle eight of fourteen early departures.
With the same workload concentrated near the end, one required check carries over and only one student gets early departure.
Try offering visits at the first eligible checkpoint during the live pilot.

This is a paper simulation with invented request times and service durations.
It tests scheduling choices and does not establish that one TA is sufficient.

## Three scenarios

Run `python3 design/pilots/week7/simulate_week7.py` from the repository root.
The [script](simulate_week7.py) lists every request time and prints the results.
Counts show completed requests out of requests received.
Waits measure minutes from request to start of service for students served.
A student can continue working while queued, so waiting time need not equal lost work time.

| Scenario | TA minutes used / requested | Technical help | Required checks | Optional checks | Departure reviews | Longest help wait | Longest required check wait |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Normal | 75 / 75 | 8/8 | 7/7 | 2/2 | 8/8 | 2 | 3 |
| Busy | 131 / 131 | 18/18 | 9/9 | 2/2 | 8/8 | 28 | 30 |
| Late rush | 75 / 97 | 10/10 | 8/9 | 0/2 | 1/14 | 10 | 14 |

- **Normal** — The seven scheduled checks arrive in two waves around the repairs.
  Eight students finish early at different times.
- **Busy** — Seven help requests arrive within four minutes during database inspection.
  Another six arrive around the first repair.
  The TA eventually handles every request, but a blocked student could lose 28 minutes and an optional check waits 65 minutes.
- **Late rush** — The first required request arrives at minute 130.
  From minute 130 to 170, nine required checks and three help requests alone need 42 minutes.
  Fourteen students request early departure at minute 160.
  Earlier idle time cannot absorb that demand.

## How to run the exercise

Use the [week 7 walkthrough](../../plans/PLAN-007/README.md#instructor-guide) and the [ordinary lab timetable](../../curriculum/weeks.md#timing-assumptions).
Students and the TA work in parallel.

| Elapsed minutes | Students | TA |
| --- | --- | --- |
| 0–15 | Paper quiz | Supervise and collect papers. |
| 15–35 | Fork and setup | Announce checks and brief the group for five minutes, then start individual support. |
| 35–80 | Filter and verify the first repair | Help with inspection and request correlation. Accept requests as students reach the checkpoint. |
| 80–135 | Diagnose and verify the service calculation | Visit students at either eligible checkpoint. |
| 135–160 | Peer review | Continue visits and review early departures as students finish. |
| 160–170 | Recovery | Finish individual requests that fit. |
| 170–180 | Debrief and attendance | Debrief and display the university QR code at the end. |

The five-minute briefing and ten-minute closing block are simulation assumptions.
They leave 150 minutes for individual work.
Students progress at different speeds and may reach a checkpoint before or after the times above.

- Allow five minutes per technical question, three per demonstration including one minute for movement and recording, and one per departure including manual attendance.
- Model seven scheduled checks in every scenario, plus two overdue checks in the busy and late scenarios.
  Two other students request optional checks.
  In the late rush, the fourteen departure requests come from the remaining students, all otherwise eligible.
  Students can also ask for technical help.
- Finish the current visit before starting another.
  For this exercise, serve technical help and required checks in arrival order, then departures, then optional checks.
  Break simultaneous ties in favor of required checks.
  If a visit cannot finish before the closing block, try the next request that fits.
  This order across different kinds of work is a modeling choice.
  In class, [TAs use judgment](../../assessment/assessment.md#balancing-help-and-practical-checks) and prioritize students who cannot continue.
- Apply the [queue rules](../../assessment/assessment.md#requesting-a-practical-check) afterward.
  Carry overdue work forward, retain original assignments for unserved optional requests and use the normal end-of-lab scan for students still present.

## Change one assumption at a time

| Change to the late rush | Required checks | Departure reviews |
| --- | ---: | ---: |
| Original assumptions | 8/9 | 1/14 |
| Move six checks to minutes 80–90 | 9/9 | 8/14 |
| Allow two minutes per departure | 8/9 | 0/14 |
| Allow four minutes per practical check | 6/9 | 1/14 |
| Start the closing block five minutes later | 9/9 | 3/14 |
| Move six checks earlier and allow two minutes per departure | 9/9 | 4/14 |

Even with no competing work, only ten one-minute reviews fit between minute 160 and the closing block.
A faster queue interface cannot guarantee early departure for every student who finishes together.

## What to measure in the live pilot

Record when students reach the first eligible checkpoint, when they request help or a check, and when the TA starts and finishes each visit.
Measure the time to review the SET roster and mark attendance in the university system together.
Count outstanding required checks, unserved early departures and students unable to continue while waiting.
Compare these observations with the assumptions before changing staffing or the timetable.

The model holds arrival times fixed even when help is delayed.
It omits return visits, absences, shared explanations and infrastructure incidents.
In particular, the earlier-check scenario depends on six students having eligible work ready by minute 90.
