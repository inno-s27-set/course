# Rehearsing the practice labs

These proposals support the [scheduled activities](../plans/README.md).
Compare the [workload review](../views/workload.md) with observed times before adopting them.

## Deployment and reporting

Measure both builds in [the revision lab](../delivery/verify-release.md#early-staging-exercises-proposal), including SSH login and cloning the public fork over HTTPS on a basic VM.
Students use a [supplied command](../course-decisions/cdr/deploy-from-source.md) in the revision and persistence labs, deploy manually in the staging lab and resume the command in subsequent practice labs.
Budget the starting deployment within setup where needed and the repaired version within verification.
Measure both on a VM still running the preceding lab before relying on these estimates.
In the staging lab, time the first [OpenObserve lookup](../delivery/evaluate-evidence.md#introducing-openobserve) alongside the network checks.
See the [counting plan](../plans/plan/PLAN-07/README.md) for the timed steps and assessment coverage.
See the [800-minute budget and pilot checkpoints](#practice-budget) for proposed cuts and timing risks.
In the telemetry lab, supply the dashboard filters if setup runs long.

Include reporting in the activity estimates.
Check whether five minutes per lab is enough.
Keep routine setup explicit while reducing diagnostic hints for familiar operations.
For individual checks, vary the case so students choose the operation and target and may look up syntax.

## Investigation structure

Use the [weekly allocations](../views/workload.md#student-minutes-by-week) to choose how many independent exercises fit.
Give each exercise its own starting condition, symptom or question, evidence to collect and verification step.
Include the revision, seed data and any supplied repairs needed to reproduce that state.
Students can follow the recommended order or start with any exercise.

Keep a short chain of faults within one exercise when a repair reveals the next symptom.
If the next diagnosis belongs to a separate exercise, supply a snapshot or reset procedure that reproduces the symptom without the earlier repair.
Include tool operations, evidence comparisons and conceptual questions in the exercise they support.
Keep extra cases optional and outside the graded checks.
Use separate schedules for setup, the supervised investigation and defenses.

A typical prepared student should finish all required lab work during the 180-minute session, including verification, automated submission where applicable and partner approval.
Keep the two hours of independent lab time available for catch-up and extra practice.
Optional preparation for Lab 1 shares this allowance in week 1.

The proposed weeks 2–9 schedule leaves 100 minutes for investigation, repair and verification.
Estimate each case from reading the symptom through checking the result.
Include looking up concepts, discussing evidence, applying a patch, waiting for restarts or tests and reproducing the exercise’s starting state.
Count shared setup, review and quiz time once in the lab schedule.
Time the work with a first-year student and revise estimates using observed times.
If students regularly run over, shorten or defer a case while preserving time to verify each repair.
Check whether the delay comes from exercise difficulty, setup, waiting for a partner or the TA, or the automated checker.
When a common delay is avoidable, fix the workflow before cutting a learning activity.

## Practice budget

Each row splits the 100 investigation minutes in the [weekly plans](../plans/README.md).
Adaptation includes changing a supplied input, filter or check.
Investigation includes reading, diagnosis and repair.
Count waits, report entries and scheduled visits within the relevant activity.
Keep routine setup, quiz, review and debrief in the other 80 minutes.
These estimates replace the earlier project timings for planning.

| Lab                    |   Adapt | Investigate |  Reset |  Verify | First cut if over time                          |
| ---------------------- | ------: | ----------: | -----: | ------: | ----------------------------------------------- |
| 2 · Python and release |      20 |          45 |      5 |      30 | Supply the branch history                       |
| 3 · Persistence        |      10 |          50 |     15 |      25 | Supply the mount inspection output              |
| 4 · Reachability       |      10 |          50 |     10 |      30 | Defer a second log search                       |
| 5 · Ownership          |      15 |          45 |     10 |      30 | Supply pre-authenticated profiles               |
| 6 · Vote handler       |      15 |          50 |     10 |      25 | Load the second defect from a prepared snapshot |
| 7 · Stored choices     |      10 |          50 |     10 |      30 | Supply the joined rows for interpretation       |
| 8 · Test adequacy      |      20 |          40 |     10 |      30 | Defer static report review                      |
| 9 · Service evidence   |      15 |          50 |     10 |      25 | Supply the dashboard filters                    |
| **800 minutes**        | **115** |     **380** | **80** | **225** |                                                 |

Time cold starts, deployments, resets, debugger startup, checker retries and TA waits separately.
Preserve predictions, an independent changed case and verification.
Retest after each cut.
The [TA workload study](../studies/ta-workload/README.md) cannot validate these estimates or TA capacity.

### Proposed three-period pilot

Keep the [two-check baseline](../assessment/assessment.md#frequency) until the staffing trial is complete.
For the three-period trial, schedule one investigation visit in labs 2–4, one debugger visit in 5–6 and one evaluation visit in 7–9.
In lecture 5, demonstrate a breakpoint, caller inspection and resume.
Everyone rehearses on a local session lookup before the first lab 5 visit.
In labs 5 and 6, give the student a changed request on a private local instance.
Ask them to choose a breakpoint, run to it, show the relevant value and caller, predict the response and resume to check it.
Reset the fixture before replaying a state-changing request.
Keep session secrets out of the evidence.
Time the first setup separately from each demonstration.
Guided participation earns no points and counts as a visit.

#### Check your understanding

A TA may ask any question below at the end of the corresponding exercise.
Publish the question with the lab task.
Students show the action live and explain the result.
Staff use the last two columns for follow-up and help.

| Lab and milestone        | Published question                                                        | Expected evidence and follow-up                                                                                                  | Hint                                  |
| ------------------------ | ------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------- |
| 2 · Merge                | Which build serves this results link?                                     | Compare merged and running IDs. What changes after deployment?                                                                   | Read the revision beside the URL.     |
| 3 · Replacement          | Did the same vote survive?                                                | Compare voter, poll and choice across container IDs. Would restart suffice?                                                      | Inspect the data mount.               |
| 4 · External probe       | Where does the request stop?                                              | Compare both hosts. What does a working tunnel leave untested?                                                                   | Check the published address.          |
| 5 · Close request        | Where would you pause to see whether another teacher can close this poll? | Compare the signed-in ID with the owner ID in the called function and show its caller. Did the denied request leave voting open? | Break before the comparison.          |
| 6 · Vote change          | Where would you pause to explain the status of a switch after closure?    | Show the caller and the open flag at the decision. What should happen to the stored choice?                                      | Inspect the argument before stepping. |
| 7 · Candidate comparison | Which candidate fails on your chosen pair?                                | Show the expected and observed counts. Why does a total check miss the error?                                                    | Group choices by hand.                |
| 8 · Test replay          | Which incorrect result passes the original check?                         | Run both assertions on 2/0. Does the stronger check accept 1/1?                                                                  | Inspect each choice separately.       |
| 9 · Load report          | Does this run meet the threshold?                                         | Count timely successes over all starts. What if timeouts were omitted?                                                           | Check the denominator.                |

## Timing assumptions

- Typical lecture — 10 minutes for the symptom, 30 for concepts, 20 for comparing decisions, 20 for a demonstration and 10 for a prediction and debrief.
- Week 1 lab — use the setup schedule above.
  Count optional preparation and any follow-up together against the two hours of week 1 independent lab work.
  Measure actual installation time before making this estimate a prerequisite.
- Weeks 2–9 labs — 15 minutes for the [quiz](../assessment/assessment.md#quiz-weights), 20 for fork and setup, 100 for the practice budget above, 25 for peer review and 20 for recovery and debrief.
  Schedule [two required checkpoint defenses per student](../assessment/assessment.md#frequency) across these eight labs, one in each four-week period.
  Prioritize [missed checks](../assessment/assessment.md#missed-checkpoint-defenses) at the next opportunity.
  At two minutes per check, six or seven students per session take 12–14 TA minutes before transitions and follow-up.
  Use the [TA workload study](../studies/ta-workload/README.md) to plan measurements of help requests, checkpoint defenses and clustered early departures.
- Session 10 — Allow 15 minutes for the last quiz and 165 for investigation, verification and submission.
  Test whether staff can supervise while handling early defenses and [outstanding checkpoint defenses](../assessment/assessment.md#missed-checkpoint-defenses).
- Session 11 — Time 25 six-minute slots including transitions and 30 minutes for overruns.
  [Check capacity](../assessment/exam.md#defense-capacity) without assuming any students pass early.

## Dependencies to check

- Test a cold start of the Python exercise on supported laptops.
  Run the tally check from a fresh terminal.
  Test the web application separately before week 2.
  Measure first-time installation separately, including downloads and platform-specific failures.
- Revisit CI in stages.
  Read a run and compare the deployed revision in week 2, trace the manual deployment in week 4 and analyze a misleading result in week 8.
  Run formatting, lint and type checks in the guided workflow before interpreting their limits in week 8.
- Introduce the exam format in week 4 and practice tracing a fault across a boundary in week 6.
  Test that students can compare [candidate patches](../course-decisions/cdr/release-changes-together.md) from the same starting state.
  Require only techniques already practiced by the submission deadline.
- For each lab decide whether evidence comes from the local instance, GitHub or staging.
  A VM-only checker cannot observe the local debugger, laptop setup or peer conversation.
  Use the [supplied deployment command](../course-decisions/cdr/deploy-from-source.md) in weeks 2–3 and 5–9.
  Deploy manually in week 4.
  Include startup in setup and redeployment in verification, even when the main investigation runs locally.
