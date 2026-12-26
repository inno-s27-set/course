# Week 7 pilot decisions

The [schedule](../plans/plan/PLAN-07/README.md) budgets 10 minutes for setup, 35 for the working trace, 30 for explaining the two errors and 25 for comparing candidates.
The 80-minute routine is separate.
These estimates await TASK-116.
The [implementation brief](../plans/plan/PLAN-07/brief.md) lists requirements.
Use the directories in the brief at the [course pin](../labs/lifecycle.md#instructor-checkout) for runnable instructions.

## Scheduled work

| Lab exercise                                                     | Decision and evidence                                                                                                                                                                                                       |
| ---------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [EX@LAB-07//EX-01](../plans/plan/PLAN-07/brief.md#exlab-07ex-01) | Verify the running revision, request log and two draft polls.                                                                                                                                                               |
| [EX@LAB-07//EX-02](../plans/plan/PLAN-07/brief.md#exlab-07ex-02) | Identify the changed row and account for both counts. Vary the voter to check filter selection. The [browser comparison](../plans/browser.md#proposal--compare-the-vote-exchange-with-the-results-page) shares this budget. |
| [EX@LAB-07//EX-03](../plans/plan/PLAN-07/brief.md#exlab-07ex-03) | Predict competing causes and isolate selection from allocation using a working snapshot. Ask which result changes without the unrelated choice.                                                                             |
| [EX@LAB-07//EX-04](../plans/plan/PLAN-07/brief.md#exlab-07ex-04) | Choose a distinguishing pair and judge each visible function on equivalent independent inputs. Vary the input after the first verdict.                                                                                      |

## Finding the vote handler

[Locate code by responsibility](../competencies/cmp/locate_code.md) already covers matching a route to a handler and following the calls to the decision.
The [Week 6 lab](../plans/plan/PLAN-06/README.md#lab--180-min) asks students to match the switch to a handler in its first investigation (draft `EX@LAB-06//EX-02`).
The lecture compares an inline rule with a service call.
The [worked example](../plans/backend.md#worked-example) starts after decoding, and the [check](../plans/plan/PLAN-06/README.md#check--apply) samples the input, caller and branch at a breakpoint.
None shows how students learn to match a concrete request to a parameterized route or whether they can find it unaided.

> **Example — Lecture Polls.**
> Match the response’s `X-Request-ID` to the log event, then match its `POST /polls/17/vote` to `@app.post("/polls/{poll_id}/vote")` in `backend/presentation/http.py`.
> The method and path identify the handler, with 17 bound to `poll_id`.
> Follow `Polls.vote` in `backend/application/use_cases.py` to `save_vote` in `backend/infrastructure/postgres.py`.
> The poll and voter identify the stored choice.
> The request ID identifies one exchange.

The [prerequisite report](prerequisites.md) therefore leaves earlier coverage unknown.
The [first attempt](../plans/plan/PLAN-07/README.md#operations-and-tools) assumes CMP:locate_code in `inspect` before guided practice in `join` and `page`.
The [filter demonstration](../plans/plan/PLAN-07/README.md#assessment-coverage) samples stored state.
For TASK-116, record whether students find the handler before seeing the component map or receiving a route hint, and time any help separately.

## What the pilot leaves open

The working application exposes the changed vote and a local request event.
The replay models 3/0 across polls, 2/0 after restricting the input and 1/1 with the working tally.
Only the last count is the working response for poll 17.
Exercise 4 compares a working tally with an even split.
Its supplied example can reveal a distinguishing case, so record who chose any new input.

The [earlier sequential investigation](../curriculum/weeks.md#week-7-example-to-pilot) remains a proposal.
It would require a faulty staging copy with both polls closed, a fresh request correlated to repository rows for each repair, a local breakpoint, separate patch tests and a verified serving revision after deployment.
Preserve the closed snapshot across repairs.
The unfiltered service gives 3/0 even for poll 18, whose stored A stays unchanged.
After restricting the query, 18 should return 1/0 and 17 still gives 2/0.
Compare the tally patch alone and both patches on fresh identical inputs.
Both give 1/1 in one poll, but adding the other poll’s A gives 2/1 versus 1/1.
Verify both polls after a fresh switch and record reset time, log latency and deployment waits before scheduling this work.
None of those deployment or debugger decisions earns practice coverage in this pilot.

The [lecture](../../lectures/lecture-07/lecture.ncl) owns the separate projected database for polls 41 and 42.
The [assessment](../assessment/assessment.md#week-7-counting-checks) owns independent API resets, both switch directions, the combined case and report completeness.
The working app and replays supply no faulty student submission, deployed checker or completed repair report.
Reconcile those gaps before using the grading scheme.
