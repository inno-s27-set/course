# Week 7 pilot decisions

The [schedule](../plans/plan/PLAN-07/README.md) budgets 10 minutes for setup, 35 for the working trace, 30 for explaining the two errors and 25 for comparing candidates.
The 80-minute routine is separate.
These estimates await TASK-116.
The [implementation brief](../plans/plan/PLAN-07/brief.md) lists requirements.
Use the directories in the brief at the [course pin](../labs/lifecycle.md#instructor-checkout) for runnable instructions.

## Scheduled work

| Lab exercise                                                     | Decision and evidence                                                                                                                                                                                                   |
| ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [EX@LAB-07//EX-01](../plans/plan/PLAN-07/brief.md#exlab-07ex-01) | Verify the running revision, request log and two draft polls.                                                                                                                                                           |
| [EX@LAB-07//EX-02](../plans/plan/PLAN-07/brief.md#exlab-07ex-02) | Identify the changed row and account for both counts. Vary the voter to check filter selection. The [browser comparison](../delivery/trace-vote.md#compare-the-vote-exchange-with-the-results-page) shares this budget. |
| [EX@LAB-07//EX-03](../plans/plan/PLAN-07/brief.md#exlab-07ex-03) | Predict competing causes and isolate selection from allocation using a working snapshot. Ask which result changes without the unrelated choice.                                                                         |
| [EX@LAB-07//EX-04](../plans/plan/PLAN-07/brief.md#exlab-07ex-04) | Choose a distinguishing pair and judge each visible function on equivalent independent inputs. Vary the input after the first verdict.                                                                                  |

## Finding the vote handler

[Locate code by responsibility](../competencies/cmp/locate-code.md) already covers matching a route to a handler and following the calls to the decision.
The [Week 6 lab](../plans/plan/PLAN-06/README.md#lab--180-min) asks students to match the switch to a handler in its first investigation (draft `EX@LAB-06//EX-02`).
The lecture compares an inline rule with a service call.
The [worked example](../delivery/trace-vote.md#step-through-the-voting-rule) starts after decoding.
None shows how students learn to match a concrete request to a parameterized route or whether they can find it unaided.

> **Example — Lecture Polls.**
> Match the response’s `X-Request-ID` to the log event, then match its `POST /polls/17/vote` to `@app.post("/polls/{poll_id}/vote")` in `backend/presentation/http.py`.
> The method and path identify the handler, with 17 bound to `poll_id`.
> Follow `Polls.vote` in `backend/application/use_cases.py` to `save_vote` in `backend/infrastructure/postgres.py`.
> The poll and voter identify the stored choice.
> The request ID identifies one exchange.

The [prerequisite report](../views/preparation.md) therefore leaves earlier coverage unknown.
The [first attempt](../plans/plan/PLAN-07/evidence.md#operations-and-tools) assumes CMP:locate-code in `inspect` before guided practice in `join` and `page`.
The [filter demonstration](../plans/plan/PLAN-07/evidence.md#assessment-coverage) samples stored state.
For TASK-116, record whether students find the handler before seeing the component map or receiving a route hint, and time any help separately.

## What the pilot leaves open

The working application exposes the changed vote and a local request event.
The replay models 3/0 across polls, 2/0 after restricting the input and 1/1 with the working tally.
Only the last count is the working response for poll 17.
Exercise 4 compares a working tally with an even split.
Its supplied example can reveal a distinguishing case, so record who chose any new input.

The [earlier sequential investigation](../curriculum/week-7.md#week-7-example-to-pilot) remains a proposal.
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

## Earlier staged investigation

This proposal assumes two successive repairs.
The scheduled exercises have independent starting states.

### Week 7 example to pilot

This earlier sequential repair proposal remains unscheduled.
Use the [current pilot](../curriculum/week-7.md) for the working app and local replays.

Use the [paper walkthrough](../delivery/trace-vote.md#week-7-paper-walkthrough) and [timed guide](../plans/plan/PLAN-07/activities.md#activity-schedule).
Teach the SQL lookup on a different voter first.
Provide the working source, fault changes, repairs and reference lookup together.
Students may read every diff before the opening prompt.
Invite an individual trace.
Record the revision, time, prediction and steps completed, including which choices the materials, hints or a partner supplied.
Use the remaining steps as staff guidance.
Ask students to justify each observation even if they know the expected result.
Stop and fix any unexpected fault in the working version before using the teaching defects.

#### Student opening prompt

Ana and Ben chose A in open poll 17.
Predict both counts if Ana switches to B.
Record the current choices in poll 17 and Ana’s choice in closed poll 18.
Make the switch and repeat your lookup.
Show how the application decides which choice counts.
Follow the request to the stored choice for this voter and poll, then close as owner and check the refreshed result.

#### Inspect the votes

On the working build, inspect both current choices in pgAdmin.
Check Ana’s A in closed poll 18 as a control.
Capture Ana’s switch in the browser, match the request to its handler and adapt the [SQL lookup](../delivery/trace-vote.md#find-the-changed-row-and-explain-both-counts).
Compare the same poll and voter before and after the write.
Identify the code that replaces the old choice.
Verify that poll 18 did not change.
Run the supplied join to match voter IDs to names.
Close as owner and refresh.
Expect A=1 and B=1.

#### Trace the first discrepancy

Load the faulty copy with Ana on B and Ben on A in closed poll 17 and one A from Ana in closed poll 18.
Poll 17 now shows 3/0.
Match the results request ID to the repository event in OpenObserve.
Explain how the missing filter admits Ana’s A from 18 and why the tally counts her B as A.
Check that the stored control is still A even though requesting 18 also returns 3/0.
Test the filter repair.

#### Verify the first repair

Deploy the tested revision.
Repeat the request and verify that the event contains only Ana’s B and Ben’s A for 17.
Poll 17 still shows 2/0.
Request poll 18 again and record 1/0 instead of 3/0.
The filter selects only Ana’s unchanged A, so the tally has no B to miscount.
Complete the [report entry](../assessment/assessment.md#week-7-report-after-the-first-repair).

**Check your understanding**

What does the passing repository test establish, and what remains wrong?

#### Test the hypothesis about the remaining discrepancy

Considering 2/0 alone, predict Ana’s stored choice under a lost switch and under a tally error.
Which lookup distinguishes them?
Why does the total fail to do so?
Group the filtered rows by choice.
Compare the SQL result with the local service input on the same fixture.
Step through Ana’s B and locate the update that increments A.
Check the returned counts before inspecting the page.

#### Verify the second repair

Compare the tally patch alone with both patches in separate local copies of the same faulty revision.
Reset to the same seed for each run.
Why can both pass the [single-poll test](../delivery/evaluate-evidence.md#proposed-patch-review-exercise)?
Predict and test what adding Ana’s A in poll 18 does to poll 17.
Both give 1/1 with one poll.
With two polls the tally patch alone gives 2/1 and both repairs give 1/1.
Explain which result respects poll boundaries.
Deploy both repairs and verify the revision and closed counts.
Reset poll 17 to open with both voters on A.
Replay Ana’s switch, inspect the stored B, close and refresh.
Verify 1/1 for 17 and 1/0 for 18.
Save observations before resetting.
Evaluate the simulated claim against the two runs.

**Check your understanding**

How do you know the accepted change counted only in the intended poll?

### Optional history join

If a history fixture is available, join accepted changes to voters.
Compare all three events with the two current choices.
Use the documented order of accepted changes to select the latest per poll and voter.
