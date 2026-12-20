# Eleven-session teaching plan

> This schedule covers the alternative project.
> Start with the [Lecture Polls pilot](../course-decisions/cdr/CDR-002.md) for new labs.
> See the [individual investigation and live defense](../assessment/exam.md) for the current direction.

The course follows Debugging Gym from first launch to evidence about its behavior on staging.
Each lab opens with a user-visible problem.
Lectures explain the relevant tool classes and why the project uses them.
The sequence, time estimates and bugs below are proposals to pilot.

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

Use a prepared instructor instance of the complete application.
A teacher asks how many students submitted an exercise.
Show two students making three submissions and ask the audience to predict the answer before revealing the incorrect count.
Show a recorded submission event in OpenObserve on the instructor instance.
Follow the same exercise ID from the screen to the HTTP response and a backend breakpoint.
Show the three database rows and ask whether any row is wrong.
Apply the patch and repeat the original check and a comparison case.
End by asking what evidence would convince the teacher that the deployed version is fixed.

Focus the narration on what each observation rules out.
Students will practice the mechanics in later weeks.
Use a separate prepared state for the demonstration so setup success in lab 1 is unambiguous.

### Week 1 instructor procedure

| Lab minutes | Activity |
| --- | --- |
| 0–15 | Group students by the first failing check. Demonstrate how to report the host, command and observed result. |
| 15–110 | Resolve installation and access problems. Students ready early can start the next steps in pairs. |
| 110–135 | Follow the guided fork and checkout, enter the project shell and launch the complete application locally. |
| 135–165 | Apply the supplied setup patch and follow the illustrated PR and approval steps. Teach the Git model in week 2. |
| 165–180 | Repeat the smoke check in a fresh terminal and record unresolved blockers for follow-up. |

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
Include reporting time in the investigation budget.
The course ends with [individual defenses](../assessment/assessment.md#submission-schedule) in session 11.
Each [graded lab](../assessment/assessment.md#evidence-for-each-component) allocates 90% to technical results and 10% to report completeness.
Use the following week's quiz for conceptual variants and observe practical work during the lab.
A passing automated check only establishes the behavior it tests.

| Week | Lecture question and decision | Lab starting problem and investigation | Individual evidence |
| --- | --- | --- | --- |
| 1 | Who uses the Gym and what does a successful submission look like? Demonstrate the teacher and student journeys. Compare project-local tooling with host installations. | [Setup](../delivery/lab-lifecycle.md) — Complete machine setup. Use a tool missing in a new terminal to demonstrate PATH and the project shell. Launch the complete application, check one user journey and practice the guided PR. | Apply — From a fresh terminal show where the tool comes from and run the local smoke check. |
| 2 | How does a change become a reviewed revision? Compare direct pushes and protected branches. Explain what a CI run can establish. | [Collaboration](../delivery/collaboration.md) — A teacher still sees the wrong instructions after a merge. Inspect the diff, PR and CI run, then deploy the merged revision and verify both links. | Apply — Identify the commit containing the fix and demonstrate the partner approval and resulting merge. |
| 3 | What survives replacing a container? Compare native processes, containers and VMs. | [Containers](../topics/containers.md) — A submission survives restart but disappears on replacement. Read Docker Compose logs, inspect mounts, patch the configuration and repeat with fresh data on staging. | Analyze — Predict which records will persist under a different mount configuration and verify the prediction. |
| 4 | How does a revision reach staging? Compare source deployment with distributing an image. Draw the network path through Caddy. | [Deployment](../topics/networking.md) — The VM responds on loopback but the laptop cannot reach it. Deploy over SSH, inspect the published address and verify the correction from both hosts. Use an SSH tunnel to compare OpenObserve events with each request before and after repair. | Analyze — Match the checkout to the intended revision and explain which connection the failed check tested. |
| 5 | What can the browser establish about an access failure? Compare session state with signed tokens. | [Web investigation](../topics/browser.md) — A teacher cannot open their own exercise. Inspect the page, request, session and response. Match the response ID to an OpenObserve event. Repeat via the documented API with the same identity. Run the supplied authorization tests. | Analyze — Distinguish missing authentication from denied access using a changed request and the API contract. |
| 6 | What happens after a request reaches FastAPI? Compare a single handler with separated responsibilities. | [Backend](../topics/backend.md) — A valid submission receives the wrong status. Trace a request through the handler and service, compare a branch with its staging log and run the supplied unit and regression tests. | Apply — Pause a second request and show its input and caller. Explain which value led to the observed result. |
| 7 | How do stored records become a displayed count? Explain schema, query and aggregation using a tiny dataset. Show [how the counting requirement changed](../topics/quality.md#instructor-example--a-requirement-changes). | [Database](../topics/database.md) — Trace the incorrect student count from screen to API, OpenObserve and stored rows. Run the integration test. Use the [patch review](../topics/quality.md#proposed-patch-review-exercise) to distinguish evidence from an overstated claim. | Analyze — Predict the result for another exercise, query it and identify what the first test left unverified. |
| 8 | What justifies a quality claim? Contrast static and dynamic evidence, coverage and requirements. | [Quality](../topics/testing.md) — CI passes despite a failed user journey. Inspect the workflow and test report, compare the browser test failure with staging logs and check a corrected workflow. | Evaluate — Choose the strongest justified claim for an unfamiliar green run and identify a missing case. |
| 9 | How can we investigate a running system without pausing it? Compare logs, aggregate measurements and traces. | [Observability](../topics/observability.md) — A submission remains in Checking. Match request IDs in OpenObserve and inspect dashboard filters. Interpret the supplied load test against its requirement. | Evaluate — Distinguish failed requests from duplicate log entries and judge whether the load report supports the stated claim. |
| 10 | Which engineering decisions would still make sense under changed constraints? Revisit one incident from the user's report to release evidence. | [Project workshop](../assessment/final.md#project-workshop-and-defense-schedule) — Take the final quiz, begin implementation and consult the TA during work. Feedback is advisory. Students who miss the consultation [complete it in writing](../assessment/final.md#if-you-miss-the-workshop-consultation). | Create — Design a reproducible defect and submit the recorded investigation 48 hours before session 11. |
| 11 | No lecture. | [Individual defense](../assessment/final.md) — The TA reviews the recording in advance and changes one observation. | Analyze — Reconsider the diagnosis and select a check that distinguishes competing explanations. |

## Investigation structure

Choose the number of investigations by estimated student time.
For labs 2–9, plan two substantial investigations by default or three when shorter cases fit.
Count chained faults separately when each needs its own diagnosis and verification.
Fold tool operations, evidence comparisons and conceptual questions into the investigation they support.
Keep extra cases optional and outside the graded checks.
See the [weekly allocations](scope.md#student-and-staff-time).
Mix independent cases with short chains where a repair reveals the next symptom.
The weekly table names the central problem.
Use separate schedules for setup, the workshop and defenses.
For each case, document the starting condition, symptom, evidence to collect, supplied repair, verification and any dependency on an earlier case.

A typical prepared student should finish all required lab work during the 180-minute session, including verification, automated submission where applicable and partner approval.
Keep the two hours of independent lab time available for catch-up and extra practice.
Lab 0 preparation shares this allowance in week 1.

The proposed weeks 2–9 schedule leaves 100 minutes for investigation, repair and verification.
Estimate each case from reading the symptom through checking the result.
Include looking up concepts, discussing evidence, applying a patch, waiting for restarts or tests and preparing the next starting state.
Count shared setup, review and quiz time once in the lab schedule.
Pilot with a first-year student and revise estimates using observed times.
If pilots regularly run over, shorten or defer a case while preserving time to verify each repair.
Check whether the delay comes from exercise difficulty, setup, waiting for a partner or the TA, or the automated checker.
When a common delay is avoidable, fix the workflow before cutting a learning activity.

### Week 7 example to pilot

Once the [fully working Debugging Gym is available](../topics/database.md#week-7-live-pilot-prerequisites), pilot the two counting investigations together (45 + 55 minutes).
See the [paper walkthrough and provisional outcomes](../topics/database.md#week-7-paper-walkthrough).
Walk through what the student sees, which evidence and hints they can use, what they record and how the checker and TA respond after each repair.
At the transition, test whether the student can explain why the first repair worked even though the displayed count is still wrong.
Include the simulated agent claim in the second investigation and leave the history join optional.

#### Student opening prompt

> A teacher reports that the dashboard shows four students for exercise X and suspects the count is too high.
> The dashboard should count each student who submitted to that exercise once, regardless of how many attempts they made.
> Inspect the stored submissions.
> What count should the dashboard show for X, and which records support your answer?

#### Inspect the submissions

1. Browse the submissions table in pgAdmin.
   Identify the rows for exercise X and count the students by hand.
2. Run the supplied `SELECT` query for all submissions.
   Compare the exercise and student IDs with the table view.
3. Adapt the supplied `WHERE` example to select exercise X.
   Check that the result contains the same submissions you identified by hand.
   Explain how you counted students from those rows.
4. Run the supplied `JOIN` for X to show the student’s name beside each submission.
   Which columns link the two tables?
   Compare submission IDs before and after the join.
   Why should you still count distinct student IDs if two students share a name?

#### Trace the first discrepancy

Reproduce the count for X and inspect the HTTP request and the matching application log.
Compare the submissions reaching the service with the rows you selected in pgAdmin.
Find the code responsible for the difference and explain how it produces the observed result before applying a patch.

<details>
<summary>Hint 1 — Which exercise did the browser request?</summary>

Open the browser’s Network panel and reload the dashboard for X.
Find the request that returned the displayed count.
Compare the exercise ID in the request with the one you used in SQL.

</details>

<details>
<summary>Hint 2 — Which submissions reached the service?</summary>

Copy the request ID from the response and use it in the supplied OpenObserve search.
Find the event where the service receives the repository result.
Compare the exercise IDs in those rows with the requested ID.
Which row would your SQL filter exclude?

</details>

<details>
<summary>Hint 3 — Where is the query built?</summary>

Search the backend for the log message.
Follow the repository call that supplies those rows.
Compare how the query uses the exercise ID with the filter you ran in pgAdmin.

</details>

#### Verify the first repair

1. Apply the exercise-filter patch and run the supplied repository integration test against the seeded database.
   Compare the returned submission IDs with the ones you selected for X in pgAdmin.
2. Deploy the same revision to staging and reload the dashboard for X.
   Use the new response’s request ID to find the repository result in OpenObserve.
   Which submissions reached the service on this request?
3. Compare the displayed count with your original prediction.
   Complete the [week 7 report entry](../assessment/assessment.md#week-7-report-after-the-first-repair) before investigating further.
   Include your hypothesis and the observation you predict.

> **Check your understanding**
>
> **Eligible for a practical check**
>
> If your check is due or you want to complete it early, select [Request TA check](../assessment/assessment.md#requesting-a-practical-check) on the SET site.
> Continue without waiting for a TA or writing another answer.
>
> Show me the evidence that the first repair worked.
> Why is the displayed count still wrong?

#### Test the hypothesis about the remaining discrepancy

1. Keep the exercise filter from your pgAdmin query for X.
   Predict the results of `COUNT(*)` and `COUNT(DISTINCT student_id)`, then run both on those rows.
   Which result answers the teacher’s question?
2. Start the [local debugger](../topics/backend.md#proposed-local-workflow) with the first patch applied and the same seeded submissions.
   Set a breakpoint in the service just before it computes the count and request X locally.
3. Compare the student IDs reaching the service with the rows you inspected in pgAdmin.
   Step through the calculation and compare its result with both SQL counts.
   Which operation explains the displayed value?
   Revisit your prediction before applying the service patch.

#### Verify the second repair

1. Apply the service patch and run the supplied regression and integration tests.
   Before running the two-exercise case, predict which claim the single-exercise test leaves untested.
   Reuse the two-exercise result for the [patch review](../topics/quality.md#proposed-patch-review-exercise).
2. Deploy the tested revision and verify that the dashboard shows two students for X and one for Y.
3. Keep the teacher dashboard open and use a separate browser profile for a student who already submitted to X.
   Submit one more attempt to X.
   Confirm in pgAdmin that X now has four submissions.
   Reload the dashboard and verify that X still shows two students and Y still shows one.

> **Check your understanding**
>
> **Eligible for a practical check**
>
> Show me how you verified that another submission was stored without increasing the student count.
>
> If you want a check here and have no pending request, select [Request TA check](../assessment/assessment.md#requesting-a-practical-check) before resetting the fixture.
> If you are still queued for the first repair, you can select **Update checkpoint** to switch to this demonstration without losing your place.
> No additional written answer is required.

Continue without waiting for a TA.
Use the supplied fixture reset and confirm that X is back to three submissions before repeating the investigation.

#### Instructor notes

Provide a repeatable reset limited to this investigation’s seeded data.
Include submission, refresh and reset time in the pilot.
If the TA arrives after reset, ask the student to repeat the submission and show the new row and unchanged counts, or choose another completed eligible checkpoint.
An unchanged dashboard alone could also mean that the new attempt was never stored.

Check that students can distinguish a matching SQL result from evidence of how the service computes its answer.
On X the SQL counts are three attempts and two students.
The debugger should show the service counting all three rows, including the repeated student ID.
Time the switch to local debugging within the 55 minutes for investigation, repair, verification and claim review.

Supply a way to match the request to the log and show the submission and exercise IDs of each returned row on the seeded dataset.
Give the exact log lookup and source navigation steps in the relevant expandable hints once the lab implementation is available.
Reuse the [request lookup from week 5](../topics/observability.md#introducing-openobserve) as an optional hint.
Keep the [complete repair sequence](../delivery/reference.md#help-at-the-point-of-failure) separately expandable.

Include the table inspection, SQL practice and a five-minute report allowance in the first 45 minutes.
Measure how much time remains for tracing and verifying the first repair.

Let students establish the expected result before applying a patch.
Keep the expected count, number of faults and affected layers out of the opening prompt.

Seed exercise X with three submissions from two students and exercise Y with one submission from a third student.
Give each submission exactly one matching student record so the join preserves all three submissions for X.
The requirement is to count distinct students per exercise.
Keep the two counting faults in separate code paths so their patches can be applied in sequence.

| Minutes including verification | Symptom | Investigation and completion check |
| --- | --- | --- |
| 45 | X shows four students. | Compare the request filter with the stored exercise IDs. The first patch scopes the repository query to X. Verify three rows reach the service and explain why the screen is still wrong. |
| 55 | X now shows three students. | Compare both SQL counts and step through the service calculation locally. Test and deploy the service patch. Verify X shows two and Y shows one before and after a repeat submission to X. Assess the simulated claim using the two-exercise result. |

The integration test must check that the repository returns exactly the three submissions for X, including both attempts by the same student.
Compare IDs including multiplicity, independent of row order.
The fresh log confirms what reached the service on staging.
Neither check verifies how the service counts those rows.
Expect the test to pass while the dashboard still shows three.
Use the [deployed API cases](../assessment/assessment.md#week-7-counting-checks) for official partial credit.

### Optional history join

A separate seeded account cannot see its own submission history.
Use a separate fixture to inspect the history endpoint, identify a join on the wrong key, apply the supplied patch and check both the owner and a second user.
Allow an estimated 25 minutes outside required work.
The required counting investigations provide no evidence of join repair.

## Timing assumptions

- Typical lecture — 10 minutes for the symptom, 30 for concepts, 20 for comparing decisions, 20 for a demonstration and 10 for a prediction and debrief.
- Week 1 lab — use the setup schedule above.
  Count Lab 0 and any follow-up together against the two hours of week 1 independent lab work.
  Measure actual installation time before making this estimate a prerequisite.
- Weeks 2–9 labs — 15 minutes for the [quiz](../assessment/assessment.md#quiz-weights), 20 for fork and setup, 65 for investigation, 35 for repair and verification, 25 for peer review and 20 for recovery and debrief.
  Schedule [two required practical checks per student](../assessment/assessment.md#frequency) across these eight labs, one in each four-week period.
  Prioritize [missed checks](../assessment/assessment.md#missed-practical-checks) at the next opportunity.
  At two minutes per check, six or seven students per session take 12–14 TA minutes before transitions and follow-up.
  Use the [week 7 TA workload simulation](../pilots/week7/week7-workload.md) to plan measurements of help requests, practical checks and clustered early departures.
- Session 10 — 15 minutes for the last quiz, 15 for planning, 130 for implementation and TA feedback, then 20 for rehearsal.
  During the TA visit, use the running final project for any [outstanding practical checks](../assessment/assessment.md#missed-practical-checks).
- Session 11 — 25 six-minute individual defense slots including transitions and 30 minutes for overruns.
  Subject to university approval, [record the TA’s screen and audio](../assessment/final.md#evidence-from-the-live-defense) continuously for the group session.
  For the [three-minute recording pilot](../assessment/final.md#recording-and-defense-pilot), budget 125 minutes per group for advance review, or 250 minutes for two groups.

## Dependencies to pilot

- Pilot a cold start of the complete application on the supported laptop platforms.
  For the first smoke check, sign in with a seeded teacher account and open a known exercise.
  This checks one user journey and leaves submission execution to the release tests.
  Measure first-time installation separately, including downloads and platform-specific failures.
- Revisit CI in stages.
  Read a run and compare the deployed revision in week 2, trace the manual deployment in week 4 and analyze a misleading result in week 8.
  Run formatting, lint and type checks in the guided workflow before interpreting their limits in week 8.
- Introduce the final brief in week 4, practice designing a small cross-boundary defect in week 6 and allow five independent hours across the project.
  Publish the [dedicated final project repository](../assessment/final.md#starting-repository) with a shared tagged revision by week 6.
  Require only techniques already practiced by the submission deadline.
- For each lab decide whether evidence comes from the local instance, GitHub or staging.
  A VM-only checker cannot observe the local debugger, laptop setup or peer conversation.
  Use the [supplied deployment command](../course-decisions/cdr/CDR-001.md) in weeks 2–3 and 5–9.
  Deploy manually in week 4.
  Include startup in setup and redeployment in verification, even when the main investigation runs locally.
