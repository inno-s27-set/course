# Eleven-session teaching plan

Follow the [Lecture Polls proposal](../course-decisions/cdr/evaluate-lecture-polls.md) from a Python function to a running system.
The [plan register](../plans/README.md) contains the editable plans and teaching order.
Test each [scheduled exercise](../helpers/README.md#schedule-an-exercise) on its pinned implementation and verify the lecture and assessment setups separately.
Time the activities with first-year students before adopting the estimates.

## Lab 0 and the first meeting

Publish setup instructions before the first lecture.
Ask students to start before class and bring the first unresolved error.
Reserve the first lab primarily for installation, troubleshooting and verification.
The same checklist continues in class so students who finish early can proceed without repeating setup.

### Proposed preparation checklist

1. Identify the development platform and consult the matching Linux, macOS or WSL instructions.
   Provide a separate installation guide for students choosing dual boot.
2. Check GitHub access, Git, an editor, Nix and Docker using the supplied platform guide.
3. Run a read-only prerequisite check from a terminal.
   It should distinguish missing commands, inaccessible services and missing project dependencies.
   Provide equivalent manual checks in the wiki so the script can be diagnosed too.
4. Bring the check results and a short description of any failure, excluding credentials.

### Lecture 1 opening demonstration (proposed 15 minutes)

Run a supplied Python function that replaces the previous choice for each voter in a dictionary.
Ana and Ben choose A.
Ask students to predict the dictionary and both counts after Ana switches to B.
Step through the update.
Ben still contributes A and Ana now contributes B.
Compare 1/1 with a faulty 2/0.
Ask which assertion distinguishes them and why a total of two cannot.
Return to the same switch once students have practised HTTP and SQL.

### Week 1 instructor procedure

| Lab minutes | Activity                                                                                                        |
| ----------- | --------------------------------------------------------------------------------------------------------------- |
| 0–15        | Group students by the first failing check. Demonstrate how to report the host, command and observed result.     |
| 15–110      | Resolve installation and access problems. Students ready early can start the next steps in pairs.               |
| 110–135     | Follow the guided fork and checkout, enter the project shell and run the Python vote counter locally.           |
| 135–165     | Apply the supplied setup patch and follow the illustrated PR and approval steps. Teach the Git model in week 2. |
| 165–180     | Repeat the smoke check in a fresh terminal and record unresolved blockers for follow-up.                        |

The proposed minimum readiness check is a local checkout with a working development shell and a passing local smoke check.
Require passing local readiness results and GitHub workflow checks for full technical credit.
Allow students to complete the guided PR by the start of session 2.
If a machine remains blocked, let the student follow the demonstration with a partner and record which individual check remains outstanding.
The partner's machine cannot establish individual readiness.
Skip a staging deployment in week 1.

For the week 2 quiz, use examples demonstrated to everyone.
For example, a tool works inside the project shell and is missing in a fresh terminal.
Ask which observation would distinguish a missing host installation from a project-specific tool.
Exclude troubleshooting details only some students encountered.

## Weekly plan

Each link gives the instructor more detail about the intended depth.
The last column describes evidence to seek from one student.
During ordinary labs, use these observations for feedback only.
In labs 1–9, students stay until the end and scan the university attendance QR code.
For [early departure](../assessment/assessment.md#recording-lab-attendance), the TA checks readiness on the SET site and manually marks attendance in the university system when granting permission.
In weeks 1–9 each student completes a [required report](../assessment/assessment.md#required-lab-reports) by the [shared Thursday deadline](../assessment/assessment.md#submission-schedule) at 23:59 for Friday and Saturday groups.
Include reporting time in the exercise budget.
The course ends with [individual defenses](../assessment/assessment.md#submission-schedule) in session 11.
Each [graded lab](../assessment/assessment.md#evidence-for-each-component) allocates 90% to technical results and 10% to report completeness.
Use the following week's quiz for conceptual variants and observe practical work during the lab.
A passing automated check only establishes the behavior it tests.

| Week | Lecture question and decision                                                                                                                                                                                                        | Lab starting problem and investigation                                                                                                                                                                                                                                                                                                                                                            | Individual evidence                                                                                                            |
| ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| 1    | Which choice counts after a switch? Trace the Python dictionary. Compare project-local tooling with host installations.                                                                                                              | [Setup](../delivery/lab-lifecycle.md) — Complete machine setup. Use a tool missing in a new terminal to demonstrate PATH and the project shell. Run the tally test and practice the guided PR.                                                                                                                                                                                                    | Apply — From a fresh terminal show where the tool comes from and run the local smoke check.                                    |
| 2    | How does a change become a reviewed revision? Compare direct pushes and protected branches. Explain what a CI run can establish.                                                                                                     | [Collaboration](../delivery/collaboration.md) — A teacher still sees the wrong poll results after a merge. Inspect the diff, PR and CI run, then deploy the merged revision and verify both links.                                                                                                                                                                                                | Apply — Identify the commit containing the fix and demonstrate the partner approval and resulting merge.                       |
| 3    | What survives replacing a container? Compare native processes, containers and VMs.                                                                                                                                                   | [Containers](../delivery/verify-release.md#check-what-survives-container-replacement) — A vote survives restart but disappears on replacement. Read Docker Compose logs, inspect mounts, patch the configuration and repeat with fresh data on staging.                                                                                                                                           | Analyze — Predict which records will persist under a different mount configuration and verify the prediction.                  |
| 4    | How does a revision reach staging? Compare source deployment with distributing an image. Draw the network path through Caddy.                                                                                                        | [Deployment](../delivery/verify-release.md#locate-a-failed-connection-from-the-laptop) — The VM responds on loopback but the laptop cannot reach it. Deploy over SSH, inspect the published address and verify the correction from both hosts. Use an SSH tunnel to compare OpenObserve events with each request before and after repair.                                                         | Analyze — Match the checkout to the intended revision and explain which connection the failed check tested.                    |
| 5    | What can the browser establish about an access failure? Compare session state with signed tokens.                                                                                                                                    | [Web investigation](../delivery/trace-vote.md#compare-the-response-with-the-rendered-page) — A teacher cannot close their own poll. Rehearse the debugger on a local session lookup before any visit. Inspect the page, request, session and response. Match the response ID to an OpenObserve event. Repeat via the documented API with the same identity. Run the supplied authorization tests. | Analyze — Distinguish missing authentication from denied access using a changed request and the API contract.                  |
| 6    | What happens after a request reaches FastAPI? Compare a single handler with separated responsibilities.                                                                                                                              | [Backend](../delivery/trace-vote.md#step-through-the-voting-rule) — A valid vote change receives the wrong status. Trace a request through the handler and service, compare a branch with its staging log and run the supplied unit and regression tests.                                                                                                                                         | Apply — Pause a second request and show its input and caller. Explain which value led to the observed result.                  |
| 7    | How do stored records become a displayed count? Explain schema, query and aggregation using a tiny dataset. Show [how the counting requirement changed](../delivery/evaluate-evidence.md#instructor-example--a-requirement-changes). | [Database](../delivery/trace-vote.md#find-the-changed-row-and-explain-both-counts) — Trace the incorrect vote tally from screen to API, OpenObserve and stored rows. Run the integration test. Use the [patch review](../delivery/evaluate-evidence.md#proposed-patch-review-exercise) to distinguish evidence from an overstated claim.                                                          | Analyze — Predict the result for another poll, query it and identify what the first test left unverified.                      |
| 8    | What justifies a quality claim? Contrast static and dynamic evidence, coverage and requirements.                                                                                                                                     | [Quality](../delivery/evaluate-evidence.md#expose-a-test-that-misses-a-vote-change) — CI passes despite a failed user journey. Inspect the workflow and test report, compare the browser failure with staging logs and check a corrected workflow. Test competing repairs on a reverse switch.                                                                                                    | Evaluate — Choose the strongest justified claim for a passing CI run and identify a missing case.                              |
| 9    | How can we investigate a running system without pausing it? Compare logs, aggregate measurements and traces.                                                                                                                         | [Observability](../delivery/evaluate-evidence.md#match-a-request-to-its-recorded-events) — Poll results time out. Match request IDs in OpenObserve and inspect dashboard filters. Interpret the supplied load test against its requirement.                                                                                                                                                       | Evaluate — Distinguish failed requests from duplicate log entries and judge whether the load report supports the stated claim. |
| 10   | Which engineering decisions would still make sense under changed constraints? Revisit one incident from the user's report to release evidence.                                                                                       | [Supervised investigation](../assessment/exam.md#lab-10) — Take the final quiz, diagnose the supplied incident and compare candidate patches.                                                                                                                                                                                                                                                     | Evaluate — Justify the choice and submit the report and verified repair before leaving.                                        |
| 11   | No lecture.                                                                                                                                                                                                                          | [Individual defense](../assessment/exam.md#individual-defense) — Reproduce decisive evidence with tools of your choice.                                                                                                                                                                                                                                                                           | Analyze — Predict how two repairs respond to a changed case and choose a discriminating check.                                 |

## Investigation structure

Use the [weekly allocations](scope.md#student-and-staff-time) to choose how many independent exercises fit.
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
Lab 0 preparation shares this allowance in week 1.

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

## Timing assumptions

- Typical lecture — 10 minutes for the symptom, 30 for concepts, 20 for comparing decisions, 20 for a demonstration and 10 for a prediction and debrief.
- Week 1 lab — use the setup schedule above.
  Count Lab 0 and any follow-up together against the two hours of week 1 independent lab work.
  Measure actual installation time before making this estimate a prerequisite.
- Weeks 2–9 labs — 15 minutes for the [quiz](../assessment/assessment.md#quiz-weights), 20 for fork and setup, 100 for the practice budget above, 25 for peer review and 20 for recovery and debrief.
  Schedule [two required practical checks per student](../assessment/assessment.md#frequency) across these eight labs, one in each four-week period.
  Prioritize [missed checks](../assessment/assessment.md#missed-practical-checks) at the next opportunity.
  At two minutes per check, six or seven students per session take 12–14 TA minutes before transitions and follow-up.
  Use the [TA workload study](../studies/ta-workload/README.md) to plan measurements of help requests, practical checks and clustered early departures.
- Session 10 — Allow 15 minutes for the last quiz and 165 for investigation, verification and submission.
  Test whether staff can supervise while handling early defenses and [outstanding practical checks](../assessment/assessment.md#missed-practical-checks).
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
