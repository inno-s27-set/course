<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-*/plan.ncl, design/curriculum/scope-intro.template.md or their imports instead.
Regenerate with render_scope.py.
-->

# SET scope review

This proposal starts with Python voting rules, traces a changed vote through HTTP and SQL, then asks students to explain a supplied incident and defend a repair on a changed case.
Students can inspect the [working source, fault changes and all repairs](../course-decisions/cdr/release-changes-together.md) throughout.
See the [plan register](../plans/README.md) for the teaching order and individual plans.
See the [Lecture Polls project](../course-decisions/cdr/evaluate-lecture-polls.md) for current planning.

Students follow one system from a clean checkout through a customer incident.
The target is individual investigation in a familiar system using supplied tools, diagrams and patches.
The [2026 Software Project assignments](swp-evidence.md) motivate these problems.
They establish neither the 2027 requirements nor how often students struggled with each task.

## Decisions for review

- **How much administration and architecture can fit?**
  Keep both at the level needed to locate a failed request.
  Students inspect a deployment in the staging lab and trace module calls in the handler lab.
  Staff supply infrastructure, diagrams and decision records.
- **What gives way if labs run long?**
  Measure both builds in [the revision lab](../plans/integration.md#early-staging-exercises-proposal), including SSH login and cloning the public fork over HTTPS on a basic VM.
  Students use a [supplied command](../course-decisions/cdr/deploy-from-source.md) in the revision and persistence labs, deploy manually in the staging lab and resume the command in subsequent practice labs.
  Budget the starting deployment within setup where needed and the repaired version within verification.
  Measure both on a VM still running the preceding lab before relying on these estimates.
  In the staging lab, time the first [OpenObserve lookup](../plans/observability.md#introducing-openobserve) alongside the network checks.
  See the [counting plan](../plans/plan/PLAN-07/README.md) for the timed steps and assessment coverage.
  See the [800-minute budget and pilot checkpoints](weeks.md#practice-budget) for proposed cuts and timing risks.
  In the telemetry lab, supply the dashboard filters if setup runs long.
- **How much can we verify individually?**
  The setup lab combines student-reported local readiness with GitHub workflow checks.
  A successful workflow verifies the runner’s environment.
  A checker can verify deployed behavior and configuration, while a quiz can probe reasoning about a changed case.
  Neither establishes who operated a debugger.
  At course start, the SET site publishes each student’s two [randomly assigned labs](../assessment/assessment.md#frequency), balanced within each group and period.
  Students [request a TA check](../assessment/assessment.md#requesting-a-practical-check) at a checkpoint.
  Within each period, TAs serve scheduled and overdue requests before early requests.
  Students continue working while queued and the TA chooses a published question during the visit.
  Plan one [formative check](../assessment/assessment.md#frequency) per student in weeks 2–5 and another in weeks 6–9.
  TAs track both checks and any follow-up in the [web interface roster](../assessment/assessment.md#spot-check-roster), separate from grades.

## Student and staff time

Each plan lists the time budget for each scheduled session.
Labs marked for the shared routine reserve 80 minutes (15 for the quiz, 20 for fork and setup, 25 for peer review, 20 for recovery and debrief).
Each bullet in those labs represents an exercise, including its evidence, report work and verification.
The exercises share 100 minutes.
Each has its own starting state and can be attempted independently.
Setup, investigation workshop and defense plans show the full session.
These are planning estimates awaiting timing data from first-year students.

Of 81 clock hours, 48 are scheduled.
Allow 20 for setup and catch-up including Lab 0 and 4.5 for nine quiz reviews.
That leaves 8.5 hours in reserve because the investigation and submission take place in class.

Check [defense capacity](../assessment/exam.md#defense-capacity) for 25 students per group without counting on volunteers.
A TA covering two groups needs two separate three-hour sessions.
Measure [marking and preparation time](../assessment/grading.md#pilot-before-setting-policy) separately.

## How to read the weekly checks

Each weekly summary names the main performance and its revised Bloom level.
Compare the [indicator progression](progression.md) from detailed plans with the [course expectations](expectations.md).
Students can consult the wiki and discuss lab work in pairs.
[Guide new operations](../delivery/reference.md#reducing-guidance-within-and-across-labs) with inline commands, then vary the case within the lab.
In later labs, give fewer diagnostic hints for familiar operations while keeping routine setup explicit.
Students can use [step-specific troubleshooting, optional hints and the complete repair sequence](../delivery/reference.md#help-at-the-point-of-failure) during the lab without penalty.
For individual checks, vary the case so students choose the operation and target and may look up syntax.
For Friday and Saturday groups, [labs 1–9 are due](../assessment/assessment.md#submission-schedule) the following Thursday at 23:59.
Each student completes a [required report](../assessment/assessment.md#required-lab-reports) in their fork for each of these labs.
The final quiz leaves 165 minutes for the [supervised investigation](../assessment/exam.md#lab-10) in session 10.
Students who pass an early voluntary defense are excused from session 11.
Include reporting in the existing activity estimates and check whether five minutes per lab is enough.
Under the working weights, [lab 1 contributes 2% of the course grade and labs 2–9 contribute 3.5% each](../assessment/assessment.md#lab-weights).
Passing the lab component requires at least 24/30 (80%) and [both individual practical checks](../assessment/assessment.md#frequency).
Guided demonstrations count and performance carries no points.
There is no minimum score for any individual lab.
Each graded lab awards 90% for technical results and 10% for report completeness.
Weight investigations by importance and award [partial credit](../assessment/assessment.md#technical-partial-credit) for individual observable requirements.
Publish [all graded checks](../assessment/assessment.md#checker-transparency), their source, test cases, expected results and point values.
Students request official checks and review results through the [submission web interface](../assessment/assessment.md#lab-submission-web-interface).
Requests [received before the deadline](../assessment/assessment.md#deadline-for-official-checks) count even when checks finish later.
For a [qualifying submission or checker outage](../assessment/assessment.md#submission-outages), give all affected students at least 24 hours after recovery.
Keep the original deadline if it is later.
Staging checks [allow differences only in designated report files](../assessment/assessment.md#matching-a-deployment-to-a-submission) between the deployed and submitted revisions.
The highest total from a single completed attempt counts, including both technical and report points.
An incomplete report leaves that attempt’s technical points intact.
TAs sample entries for feedback only.
Use the individual explanations and demonstrations below for formative feedback during labs.
Assess individual reasoning through quizzes and the final.
Students take closed-book quizzes on paper without electronic devices.
After class, TAs [enter the five responses](../assessment/assessment.md#marking-paper-quizzes) in the web interface, which scores them using the matching variant key.
Publish [answers and explanations](../assessment/assessment.md#releasing-quiz-feedback) after all groups finish the quiz.
The [weekly Moodle export](../assessment/assessment.md#moodle-grade-export) includes both practical check statuses alongside available scores for the nine labs and nine quizzes.
Students see a separate zero-weight completion item for each practical check period.
The [lab archive](../assessment/assessment.md#evidence-to-retain-after-shutdown) keeps all attempt results and the submitted files for the best eligible complete attempt per lab.
Review by learning outcome is a later enhancement.
Use one [equivalent variant](../assessment/assessment.md#equivalent-quiz-variants) per quiz time slot, shared by groups starting together.
The first quiz covers week 1 only.
Each subsequent quiz covers the previous week with four questions and revisits an earlier week with one.
[Quiz preparation](../assessment/assessment.md#quiz-preparation) includes learning outcomes, wiki links and representative questions with explanations.
Each 15-minute quiz has five one-point questions with four options and exactly one correct answer each.
The [best eight of nine quizzes](../assessment/assessment.md#quiz-weights) each contribute up to 5% of the course grade.
Passing the quiz component requires 50% across those eight quizzes (20/40).
The [working weights](../assessment/assessment.md#working-grading-model) of 30% labs, 40% quizzes and 30% exam remain provisional.
The provisional [passing criteria](../assessment/assessment.md#passing-criteria) require 60/100 overall and all component minimums.
Confirm whether SET is pass/fail or awards a grade and whether the university permits this threshold.
Keep exam minimums provisional pending [timing, TA agreement and institutional review](../assessment/grading.md#pilot-before-setting-policy).

## Week 1 — A teammate cannot start the application

[PLAN-01](../plans/plan/PLAN-01/README.md) · draft · Prerequisite weeks — none

**Implementation** · [Instructor brief](../plans/plan/PLAN-01/brief.md)

**Lab exercises** · [EX@LAB-01//EX-01 · 1.
Check your development environment](../plans/plan/PLAN-01/brief.md#exlab-01ex-01), [EX@LAB-01//EX-02 · 2.
Run the vote counter](../plans/plan/PLAN-01/brief.md#exlab-01ex-02), [EX@LAB-01//EX-03 · 3.
Review a patch and repeat the check](../plans/plan/PLAN-01/brief.md#exlab-01ex-03)

[Topic notes](../delivery/lab-lifecycle.md) · Runnable foundation

**Lecture · 90 min**

> **Problem.**
> A teammate clones Lecture Polls and tries to run the vote counter for one voter who switches from A to B.
> The counter is not available in a new terminal, or a host Python with different packages runs instead.
> The same pinned tools run the counter and predict that only the latest choice counts.
> Every later week builds on this checkout.
> An unreproducible start makes later faults impossible to compare.

Start the running poll-17 example in its smallest form: Ana votes A, then switches to B, and a Python dictionary keyed by voter predicts her latest choice.
Predict the latest choice for each voter in a Python dictionary.
A Nix shell pins project tools but requires activation in each new terminal.
Compare what a host installation makes available.
Finish by running a known revision from a fresh checkout and recording any step done only on a partner machine.

**Lab · 180 min**

- 110 min — 1.
  Check your development environment
- 25 min — 2.
  Run the vote counter
- 45 min — 3.
  Review a patch and repeat the check

**Apply** — Locate a tool inside the shell and run the Python tally check for a switch from A to B from a fresh checkout.
Record any step completed only on a partner’s machine.

**Depth limit** — Use the platform guide.
Defer Nix authoring and independent Git recovery.

## Week 2 — The teacher still sees the wrong poll results after a merge

[PLAN-02](../plans/plan/PLAN-02/README.md) · draft · Prerequisite weeks — 1

**Implementation** · [Instructor brief](../plans/plan/PLAN-02/brief.md)

**Lab exercises** · [EX@LAB-02//EX-01 · 1.
Run the local app](../plans/plan/PLAN-02/brief.md#exlab-02ex-01), [EX@LAB-02//EX-02 · 2.
Trace the wrong results link](../plans/plan/PLAN-02/brief.md#exlab-02ex-02), [EX@LAB-02//EX-03 · 3.
Review the link correction](../plans/plan/PLAN-02/brief.md#exlab-02ex-03), [EX@LAB-02//EX-04 · 4.
Verify the deployed revision](../plans/plan/PLAN-02/brief.md#exlab-02ex-04)

[Topic notes](../delivery/collaboration.md) · Individual contributions

**Lecture · 90 min**

> **Problem.**
> In poll 17 Ana switches from A to B.
> A partner merges a results-link correction and the class still sees the wrong poll results.
> The merged change is on the branch, but the deployed page still does not show the corrected destination.
> Both poll links work on staging for the merged revision, and the change that broke them is identifiable.
> A correct change that never reaches deployment looks like a counting fault.
> Revision identity separates the two.

Return to poll 17 with Ana switched from A to B and poll 18 as the untouched control.
Trace the wrong results link to the change that altered its destination, then verify the merged revision on staging.
Protected branches make review visible but add a dependency on a partner.
Compare a direct push using the same change.
Close by naming the running revision separately from the checkout that produced it.

**Lab · 180 min**

Allow 80 minutes for the [shared routine](scope.md#student-and-staff-time).

- 10 min — 1.
  Run the local app
- 25 min — 2.
  Trace the wrong results link
- 35 min — 3.
  Review the link correction
- 30 min — 4.
  Verify the deployed revision

**Apply** — Show the merged change and verify both poll links on staging.
Explain why the page was still wrong after the merge.

**Depth limit** — Read a supplied workflow.
Defer advanced history repair and grading written reviews.

## Week 3 — Votes disappear when a container is replaced

[PLAN-03](../plans/plan/PLAN-03/README.md) · draft · Prerequisite weeks — 1, 2

**Implementation** · [Instructor brief](../plans/plan/PLAN-03/brief.md)

**Lab exercises** · [EX@LAB-03//EX-01 · 1.
Start the recovery environment](../plans/plan/PLAN-03/brief.md#exlab-03ex-01), [EX@LAB-03//EX-02 · 2.
Recover a stalled save](../plans/plan/PLAN-03/brief.md#exlab-03ex-02), [EX@LAB-03//EX-03 · 3.
Compare restart and replacement](../plans/plan/PLAN-03/brief.md#exlab-03ex-03), [EX@LAB-03//EX-04 · 4.
Verify the storage repair](../plans/plan/PLAN-03/brief.md#exlab-03ex-04)

[Topic notes](../plans/containers.md) · Reproducible configuration

**Lecture · 90 min**

> **Problem.**
> A student saves a vote.
> The team restarts the database container, then replaces it with the same configuration.
> The vote is still there after the restart.
> After replacement, a lookup for the same poll and voter returns no choice.
> The student should be able to retrieve the vote after either operation.
> A deployment can erase customer work even when every service starts.

A volume preserves PostgreSQL data across replacement but complicates clean resets.
Compare the container’s writable layer.

**Lab · 180 min**

Allow 80 minutes for the [shared routine](scope.md#student-and-staff-time).

- 5 min — 1.
  Start the recovery environment
- 10 min — 2.
  Recover a stalled save
- 35 min — 3.
  Compare restart and replacement
- 50 min — 4.
  Verify the storage repair

**Analyze** — Given a changed mount, predict which record survives replacement and use the observed storage path to explain the result.

**Depth limit** — Inspect supplied images and mounts.
Explain automatic cleanup.
Defer full manual teardown, orchestration and backup administration.

## Week 4 — The service responds on the VM but the laptop cannot reach it

[PLAN-04](../plans/plan/PLAN-04/README.md) · draft · Prerequisite weeks — 2, 3

**Implementation** · [Instructor brief](../plans/plan/PLAN-04/brief.md)

**Lab exercises** · [EX@LAB-04//EX-01 · 1.
Verify the running build](../plans/plan/PLAN-04/brief.md#exlab-04ex-01), [EX@LAB-04//EX-02 · 2.
Trace the unreachable request](../plans/plan/PLAN-04/brief.md#exlab-04ex-02), [EX@LAB-04//EX-03 · 3.
Retest the route](../plans/plan/PLAN-04/brief.md#exlab-04ex-03)

[Topic notes](../plans/networking.md) · Release verification

**Lecture · 90 min**

> **Problem.**
> A developer tests the staging API on the VM.
> A teammate tries it from a laptop on the lab network.
> The API answers on VM loopback.
> The laptop cannot connect at the assigned VM address and port.
> Both hosts should reach the API while the administrative viewer stays private.
> The team needs to let a customer try the release without exposing administrative data.

Building from source makes the checkout visible but takes time and can diverge from CI.
Compare pulling a pinned image.
Trace a laptop request through a published VM port to Caddy and the application.
Predict which destinations a loopback-only mapping accepts.
Introduce the exam format.

**Lab · 180 min**

Allow 80 minutes for the [shared routine](scope.md#student-and-staff-time).

- 35 min — 1.
  Verify the running build
- 35 min — 2.
  Trace the unreachable request
- 30 min — 3.
  Retest the route

**Analyze** — Identify the failed hop and show that the declared route and external HTTP response meet the requirement.
Report checkout and running build separately.
Leave identity unresolved if the build identifier is missing.

**Depth limit** — Use the assigned IP and port.
Defer DNS administration, TLS provisioning and production operations.

## Week 5 — A teacher cannot close their own poll

[PLAN-05](../plans/plan/PLAN-05/README.md) · draft · Prerequisite weeks — 4

**Implementation** · [Instructor brief](../plans/plan/PLAN-05/brief.md)

**Lab exercises** · [EX@LAB-05//EX-01 · 1.
Start the local teacher session](../plans/plan/PLAN-05/brief.md#exlab-05ex-01), [EX@LAB-05//EX-02 · 2.
Trace a teacher session](../plans/plan/PLAN-05/brief.md#exlab-05ex-02), [EX@LAB-05//EX-03 · 3.
Inspect the ownership check](../plans/plan/PLAN-05/brief.md#exlab-05ex-03), [EX@LAB-05//EX-04 · 4.
Check both teachers](../plans/plan/PLAN-05/brief.md#exlab-05ex-04)

[Topic notes](../plans/browser.md) · Customer access

**Lecture · 90 min**

> **Problem.**
> Mira owns poll 17.
> Ana and Ben vote A, Ana switches to B, and Mira tries to close the poll so the class can see the result.
> Mira is refused when closing her own poll, although she signed in as a teacher.
> The owner can close poll 17, another teacher cannot, and a signed-out request is refused for a different reason.
> If authentication and ownership are conflated, the result in poll 17 is never revealed and every count is disputed.

Follow the Mira teacher session through one closing request for poll 17, with poll 18 owned by someone else as the control.
Demonstrate a breakpoint, caller inspection and resume in the session lookup.
Server sessions allow central revocation but require a lookup.
Compare a self-contained signed token before expiry.
Finish by changing one thing at a time -- no session, wrong teacher, right owner -- and predicting where the request stops.

**Lab · 180 min**

Allow 80 minutes for the [shared routine](scope.md#student-and-staff-time).

- 10 min — 1.
  Start the local teacher session
- 20 min — 2.
  Trace a teacher session
- 30 min — 3.
  Inspect the ownership check
- 40 min — 4.
  Check both teachers

**Analyze** — Use the API contract and a changed request to distinguish a missing session from an authenticated user lacking permission.

**Depth limit** — Inspect the browser and API with disposable accounts.
Defer frontend development and implementing authentication.

## Week 6 — A valid vote change gets the wrong status

[PLAN-06](../plans/plan/PLAN-06/README.md) · draft · Prerequisite weeks — 5

**Implementation** · [Instructor brief](../plans/plan/PLAN-06/brief.md)

**Lab exercises** · [EX@LAB-06//EX-01 · 1.
Prepare the vote change](../plans/plan/PLAN-06/brief.md#exlab-06ex-01), [EX@LAB-06//EX-02 · 2.
Trace a vote change](../plans/plan/PLAN-06/brief.md#exlab-06ex-02), [EX@LAB-06//EX-03 · 3.
Check the status repair](../plans/plan/PLAN-06/brief.md#exlab-06ex-03), [EX@LAB-06//EX-04 · 4.
Test a switch after closure](../plans/plan/PLAN-06/brief.md#exlab-06ex-04)

[Topic notes](../plans/backend.md) · Maintenance and architecture

**Lecture · 90 min**

> **Problem.**
> Poll 17 is open and the switch of Ana from A to B is a valid vote change.
> The API returns the wrong HTTP status for the valid switch, although the stored choice changes.
> A valid switch returns success, and a switch after closure is rejected, with the branch value visible at the decision point.
> A wrong status makes clients and logs disagree about an accepted vote, which later investigations must disentangle.

Pause a second request for the switch of Ana in poll 17 and show its input and caller, keeping the unchanged vote of Ben as the control.
Separating the FastAPI handler and service makes a rule easier to test in isolation but adds a call to trace.
Compare an inline rule.
Finish by naming the value that selected the branch and predicting the status for a switch after Mira closes the poll.

**Lab · 180 min**

Allow 80 minutes for the [shared routine](scope.md#student-and-staff-time).

- 10 min — 1.
  Prepare the vote change
- 25 min — 2.
  Trace a vote change
- 30 min — 3.
  Check the status repair
- 35 min — 4.
  Test a switch after closure

**Apply** — Pause a second request, show its input and caller and identify the value that selected the branch.
A passing test leaves debugger use unobserved.

**Depth limit** — Navigate supplied code and make a small change.
Defer designing a new architecture and writing ADRs.

## Week 7 — Why does Ana’s vote still count for A after the total is fixed?

[PLAN-07](../plans/plan/PLAN-07/README.md) · draft · Prerequisite weeks — 6, 3

**Implementation** · [Instructor brief](../plans/plan/PLAN-07/brief.md)

**Lab exercises** · [EX@LAB-07//EX-01 · 1.
Run and verify the application](../plans/plan/PLAN-07/brief.md#exlab-07ex-01), [EX@LAB-07//EX-02 · 2.
Change a vote](../plans/plan/PLAN-07/brief.md#exlab-07ex-02), [EX@LAB-07//EX-03 · 3.
Explain two wrong results](../plans/plan/PLAN-07/brief.md#exlab-07ex-03), [EX@LAB-07//EX-04 · 4.
Compare two repairs](../plans/plan/PLAN-07/brief.md#exlab-07ex-04)

[Topic notes](../plans/database.md) · Changed acceptance criteria

Can the total be right when the choices are wrong?

**Lecture · 90 min**

> **Problem.**
> In poll 41, voter 8 chose A and voter 9 chose B.
> Voter 9 switches to A and receives confirmation.
> The results still show one vote for A and one for B.
> Only the latest choice counts, so A should have two votes and B none.
> The teacher sees a tie instead of a unanimous result.
> Checking the total alone would miss the error.

Compare a history of accepted votes with a view of current choices.
Predict both counts before grouping by choice within one poll.

**Lab · 180 min**

Allow 80 minutes for the [shared routine](scope.md#student-and-staff-time).

- 10 min — 1.
  Run and verify the application
- 35 min — 2.
  Change a vote
- 30 min — 3.
  Explain two wrong results
- 25 min — 4.
  Compare two repairs

**Analyze** — Trace the switch by ID.
Explain 3/0, 2/0 and 1/1 from the replay.
Choose an input that separates the tally candidates and defend both verdicts.

**Depth limit** — Adapt supplied filters and interpret a supplied join.
Keep the replay local.
No patch deployment, debugger inspection or schema design is scheduled.

## Week 8 — CI passes while a changed vote counts for the wrong choice

[PLAN-08](../plans/plan/PLAN-08/README.md) · draft · Prerequisite weeks — 2, 7

**Implementation** · [Instructor brief](../plans/plan/PLAN-08/brief.md)

**Lab exercises** · [EX@LAB-08//EX-01 · 1.
Run the baseline tests](../plans/plan/PLAN-08/brief.md#exlab-08ex-01), [EX@LAB-08//EX-02 · 2.
Read the passing workflow](../plans/plan/PLAN-08/brief.md#exlab-08ex-02), [EX@LAB-08//EX-03 · 3.
Test each choice](../plans/plan/PLAN-08/brief.md#exlab-08ex-03), [EX@LAB-08//EX-04 · 4.
Compare the candidate repairs](../plans/plan/PLAN-08/brief.md#exlab-08ex-04)

[Topic notes](../plans/testing.md) · Release acceptance

**Lecture · 90 min**

> **Problem.**
> Poll 17 ends with Ana switched from A to B and Ben on A, so the expected result is one vote each.
> CI is green while a changed vote counts for the wrong choice, because the check compares only the total.
> A check that separates A and B fails on the faulty tally and passes on a correct one, including a zero count.
> A passing pipeline is evidence only for the journeys it ran.
> The class result needs a check that can see a wrong split.

Replay the poll-17 switch in both directions, Ana A to B and back, with the total fixed at two.
A unit check gives quick feedback on the rule.
A slower browser check also exercises integration and rendering.
Compare which failures each could reveal.
Use CI to name the strongest claim a green run supports and one concrete case it leaves untested, such as a single A vote counted as 1/1.

**Lab · 180 min**

Allow 80 minutes for the [shared routine](scope.md#student-and-staff-time).

- 10 min — 1.
  Run the baseline tests
- 20 min — 2.
  Read the passing workflow
- 35 min — 3.
  Test each choice
- 35 min — 4.
  Compare the candidate repairs

**Evaluate** — For a passing CI run, select the strongest claim supported by the executed checks and name a concrete untested case.

**Depth limit** — Run and critique supplied tests.
Defer building a test suite and designing CI from scratch.

## Week 9 — Poll results time out on staging

[PLAN-09](../plans/plan/PLAN-09/README.md) · draft · Prerequisite weeks — 4, 6, 8

**Implementation** · [Instructor brief](../plans/plan/PLAN-09/brief.md)

**Lab exercises** · [EX@LAB-09//EX-01 · 1.
Check the staging client](../plans/plan/PLAN-09/brief.md#exlab-09ex-01), [EX@LAB-09//EX-02 · 2.
Trace two requests](../plans/plan/PLAN-09/brief.md#exlab-09ex-02), [EX@LAB-09//EX-03 · 3.
Count failed requests](../plans/plan/PLAN-09/brief.md#exlab-09ex-03), [EX@LAB-09//EX-04 · 4.
Evaluate the results report](../plans/plan/PLAN-09/brief.md#exlab-09ex-04)

[Topic notes](../plans/observability.md) · Customer trial support

**Lecture · 90 min**

> **Problem.**
> On staging, requesting the closed poll 17 result succeeds once and times out on a later attempt.
> The dashboard counts failures, but repeated events for one timed-out request make the count hard to read.
> Each attempt is matched by request ID to its events, and failed requests are counted distinctly from log events.
> A verdict about the poll 17 result needs every attempt, including failures, inside a stated timing boundary.

Trace two requests for the same closed poll 17 result, one successful and one timed out, recording the ID the client saw before dispatch.
A dashboard summarizes frequency but can obscure repeated events for one request.
Compare the underlying logs and a trace of one attempt.
Reconcile the dashboard count with distinct failed requests grouped by ID, and state what a missing event can and cannot prove.

**Lab · 180 min**

Allow 80 minutes for the [shared routine](scope.md#student-and-staff-time).

- 10 min — 1.
  Check the staging client
- 25 min — 2.
  Trace two requests
- 40 min — 3.
  Count failed requests
- 25 min — 4.
  Evaluate the results report

**Evaluate** — Show matching events for a fresh request, explain the deduplicated failure count and justify the performance verdict using the tested workload, timing boundary and all attempts, including failures.

**Depth limit** — Use staff instrumentation and seeded activity.
Defer alert configuration, tracing setup and load generation.

## Week 10 — Investigate a fault and justify a repair

[PLAN-10](../plans/plan/PLAN-10/README.md) · draft · Prerequisite weeks — 6, 7, 8

**Implementation** · [Instructor brief](../plans/plan/PLAN-10/brief.md)

**Lab exercises** · [EX@LAB-10//EX-01 · 1.
Complete the final quiz](../plans/plan/PLAN-10/brief.md#exlab-10ex-01), [EX@LAB-10//EX-02 · 2.
Verify the exam workspace](../plans/plan/PLAN-10/brief.md#exlab-10ex-02), [EX@LAB-10//EX-03 · 3.
Investigate the failure](../plans/plan/PLAN-10/brief.md#exlab-10ex-03), [EX@LAB-10//EX-04 · 4.
Justify and submit a repair](../plans/plan/PLAN-10/brief.md#exlab-10ex-04)

[Topic notes](../assessment/exam.md) · Reproducible bug reports

**Lecture · 90 min**

> **Problem.**
> The familiar poll 17 case returns: Ana votes A, Ben votes A, Ana changes to B, Mira closes the poll, and poll 18 stays untouched.
> The result reports two A and zero B instead of one each, although the stored choices show the latest choice of Ana as B.
> Only the latest accepted choice per voter in poll 17 counts, so the result is one A and one B, zeros included.
> This is the Lab 10 investigation: separate a faulty tally from a lost switch, test both candidate repairs, and justify the choice.

Revisit one incident and compare two earlier choices under changed constraints.
Explain which benefit is lost and which cost remains.
Reproduce the failure and the single-A comparison case from the same faulty revision and seed, match the response to its log event by request ID, and predict what each candidate repair returns before running it.
Choose an input that distinguishes the candidates -- a lone A vote separates the correct tally from a repair that special-cases two votes -- then verify the chosen repair against FR-005 on both original cases and report predictions, observations and limits.

**Lab · 180 min**

- 15 min — 1.
  Complete the final quiz
- 15 min — 2.
  Verify the exam workspace
- 75 min — 3.
  Investigate the failure
- 75 min — 4.
  Justify and submit a repair

**Evaluate** — Match observations across a boundary and explain the fault.
Test two patches separately from the same starting state on an input that distinguishes them.
Verify the chosen repair on the original and comparison cases.

**Depth limit** — Work individually under supervision with working source, fault changes, both repairs, supplied references and conventional tools.
No AI assistance, peer help or sharing exam work.

## Week 11 — A maintainer challenges the explanation for a defect

[PLAN-11](../plans/plan/PLAN-11/README.md) · draft · Prerequisite weeks — 10

**Implementation** · [Instructor brief](../plans/plan/PLAN-11/brief.md)

**Lab exercises** · No exercises linked yet

[Topic notes](../assessment/exam.md) · Technical handover

**Defense · 180 min**

Reproduce decisive evidence from the frozen submission.
Respond to a changed input, requirement or observation under the same independence rules as lab 10.

- 150 min — Time 25 individual slots of six minutes each, including scoring and transitions
- 30 min — Allow for delays and overruns

**Analyze** — Justify predictions for both repairs aloud before running the changed case.
Independently choose, run and interpret a check and explain what the possible results of the next check would mean.

**Depth limit** — Students may consult all diffs and choose their tools.
Students who pass early in lab 10 are excused.
Slot length remains provisional.
