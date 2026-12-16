# Eleven-session teaching plan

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
In weeks 1–9 each student completes a [required report](assessment.md#required-lab-reports) by the start of the next lab.
Include reporting time in the investigation budget.
The course ends with [individual defenses](assessment.md#submission-schedule) in session 11.
Each [graded lab](assessment.md#evidence-for-each-component) allocates 90% to technical results and 10% to report completeness.
Use the following week's quiz for conceptual variants and observe practical work during the lab.
A passing automated check only establishes the behavior it tests.

| Week | Lecture question and decision | Lab starting problem and investigation | Individual evidence |
| --- | --- | --- | --- |
| 1 | Who uses the Gym and what does a successful submission look like? Demonstrate the teacher and student journeys. Compare project-local tooling with host installations. | [Setup](lab-lifecycle.md) — Complete machine setup. Use a tool missing in a new terminal to demonstrate PATH and the project shell. Launch the complete application, check one user journey and practice the guided PR. | Apply — From a fresh terminal show where the tool comes from and run the local smoke check. |
| 2 | How does a change become a reviewed revision? Compare direct pushes and protected branches. Explain what a CI run can establish. | [Collaboration](collaboration.md) — A teacher still sees the wrong instructions after a merge. Inspect the diff, PR and CI run, then deploy the merged revision and verify both links. | Apply — Identify the commit containing the fix and demonstrate the partner approval and resulting merge. |
| 3 | What survives replacing a container? Compare native processes, containers and VMs. | [Containers](containers.md) — A submission survives restart but disappears on replacement. Inspect mounts, patch the configuration and repeat with fresh data on staging. | Analyze — Predict which records will persist under a different mount configuration and verify the prediction. |
| 4 | How does a revision reach staging? Compare source deployment with distributing an image. Draw the network path through Caddy. | [Deployment](networking.md) — The VM responds on loopback but the laptop cannot reach it. Deploy over SSH, inspect the published address and verify the correction from both hosts. | Analyze — Match the checkout to the intended revision and explain which connection the failed check tested. |
| 5 | What can the browser establish about an access failure? Compare session state with signed tokens. | [Web investigation](browser.md) — A teacher cannot open their own exercise. Inspect the page, request, session and response. Repeat via the documented API with the same identity. Run the supplied authorization tests. | Analyze — Distinguish missing authentication from denied access using a changed request and the API contract. |
| 6 | What happens after a request reaches FastAPI? Compare a single handler with separated responsibilities. | [Backend](backend.md) — A valid submission receives the wrong status. Trace a request through the handler and service, inspect a branch and run the supplied unit and regression tests. | Apply — Pause a second request and show its input and caller. Explain which value led to the observed result. |
| 7 | How do stored records become a displayed count? Explain schema, query and aggregation using a tiny dataset. Show [how the counting requirement changed](quality.md#instructor-example--a-requirement-changes). | [Database](database.md) — Trace the incorrect student count from screen to API to stored rows. Run the integration test. Use the [patch review](quality.md#proposed-patch-review-exercise) to distinguish evidence from an overstated claim. | Analyze — Predict the result for another exercise, query it and identify what the first test left unverified. |
| 8 | What justifies a quality claim? Contrast static and dynamic evidence, coverage and requirements. | [Quality](testing.md) — CI passes despite a failed user journey. Inspect the workflow and test report, replay the supplied browser test and check a corrected workflow. | Evaluate — Choose the strongest justified claim for an unfamiliar green run and identify a missing case. |
| 9 | How can we investigate a running system without pausing it? Compare logs, aggregate measurements and traces. | [Observability](observability.md) — A submission remains in Checking. Match request IDs in OpenObserve and inspect dashboard filters. Interpret the supplied load test against its requirement. | Evaluate — Distinguish failed requests from duplicate log entries and judge whether the load report supports the stated claim. |
| 10 | Which engineering decisions would still make sense under changed constraints? Revisit one incident from the user's report to release evidence. | [Project workshop](final.md#project-workshop-and-defense-schedule) — Take the final quiz, begin implementation and consult the TA during work. Feedback is advisory. Students who miss the consultation [complete it in writing](final.md#if-you-miss-the-workshop-consultation). | Create — Design a reproducible defect and submit the recorded investigation 48 hours before session 11. |
| 11 | No lecture. | [Individual defense](final.md) — The TA reviews the recording in advance and changes one observation. | Analyze — Reconsider the diagnosis and select a check that distinguishes competing explanations. |

## Investigation structure

Choose the number of investigations by estimated student time.
Three or four is a starting estimate for a typical lab.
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

Seed exercise X with three submissions from two students and exercise Y with one submission from a third student.
The requirement is to count distinct students per exercise.
Keep the two counting faults in separate code paths so their patches can be applied in sequence.

| Minutes including verification | Symptom | Investigation and completion check |
| --- | --- | --- |
| 25 | X shows four students. | Compare the request filter with the stored exercise IDs. The first patch scopes the repository query to X. Verify three rows reach the service and explain why the screen is still wrong. |
| 30 | X now shows three students. | Compare row count and distinct student count. Apply the service patch and verify X shows two and Y shows one. |
| 25 | A separate seeded account cannot see its own submission history. | Inspect the history endpoint and supplied join using a separate fixture. Identify a join on the wrong key, apply its patch and check both the owner and a second user. This case can run first. |
| 20 | A simulated agent claims a single-exercise test proves isolation between exercises. | Use the supplied reports and choose the missing comparison. Run the two-exercise check on the repaired build. No additional patch is needed. |

For the first transition, provide a check that confirms the three correct records even while the headline count remains wrong.
If time is short, fold the final claim into the second investigation.
Pilot the independent case both before and after the counting repairs.

## Timing assumptions

- Typical lecture — 10 minutes for the symptom, 30 for concepts, 20 for comparing decisions, 20 for a demonstration and 10 for a prediction and debrief.
- Week 1 lab — use the setup schedule above.
  Count Lab 0 and any follow-up together against the two hours of week 1 independent lab work.
  Measure actual installation time before making this estimate a prerequisite.
- Weeks 2–9 labs — 15 minutes for the [quiz](assessment.md#quiz-weights), 20 for fork and setup, 65 for investigation, 35 for repair and verification, 25 for peer review and 20 for recovery and debrief.
  Plan [two formative checks per student](assessment.md#frequency) across these eight labs, one in each four-week period.
  At two minutes per check, six or seven students per session take 12–14 TA minutes before transitions and follow-up.
- Session 10 — 15 minutes for the last quiz, 15 for planning, 130 for implementation with TA feedback and 20 for rehearsal.
- Session 11 — 25 six-minute individual defense slots including transitions and 30 minutes for overruns.
  Subject to university approval, [record the TA’s screen and audio](final.md#evidence-from-the-live-defense) continuously for the group session.
  For the [three-minute recording pilot](final.md#recording-and-defense-pilot), budget 125 minutes per group for advance review, or 250 minutes for two groups.

## Dependencies to pilot

- Pilot a cold start of the complete application on the supported laptop platforms.
  For the first smoke check, sign in with a seeded teacher account and open a known exercise.
  This checks one user journey and leaves submission execution to the release tests.
  Measure first-time installation separately, including downloads and platform-specific failures.
- Revisit CI in stages.
  Read a run and compare the deployed revision in week 2, trace the manual deployment in week 4 and analyze a misleading result in week 8.
  Run formatting, lint and type checks in the guided workflow before interpreting their limits in week 8.
- Introduce the final brief in week 4, practice designing a small cross-boundary defect in week 6 and allow five independent hours across the project.
  Publish the [dedicated final project repository](final.md#starting-repository) with a shared tagged revision by week 6.
  Require only techniques already practiced by the submission deadline.
- For each lab decide whether evidence comes from the local instance, GitHub or staging.
  A VM-only checker cannot observe the local debugger, laptop setup or peer conversation.
  Use the [supplied deployment command](decisions/C001-staging.md) in weeks 2–3 and 5–9.
  Deploy manually in week 4.
  Include startup in setup and redeployment in verification, even when the main investigation runs locally.
