# SET scope review · Ten lectures and eleven sessions

This review covers the earlier lab sequence.
See the [Lecture Polls pilot](../course-decisions/cdr/CDR-002.md) for current planning.

Students follow one system from a clean checkout through a customer incident.
The target is individual investigation in a familiar system using supplied tools, diagrams and patches.
The [2026 Software Project assignments](swp-evidence.md) motivate these problems.
They establish neither the 2027 requirements nor how often students struggled with each task.

## Decisions for review

- **How much administration and architecture can fit?**
  Keep both at the level needed to locate a failed request.
  Students inspect a deployment in week 4 and trace module calls in week 6.
  Staff supply infrastructure, diagrams and decision records.
- **What gives way if labs run long?**
  Measure both builds in [week 2](../topics/integration.md#early-staging-exercises-proposal), including SSH login and cloning the public fork over HTTPS on a basic VM.
  Students use a [supplied command](../course-decisions/cdr/CDR-001.md) in weeks 2–3, deploy manually in week 4 and resume the command in weeks 5–9.
  Budget the starting deployment within setup where needed and the repaired version within verification.
  Measure both on a VM still running the preceding lab before relying on these estimates.
  In week 4, time the first [OpenObserve lookup](../topics/observability.md#introducing-openobserve) alongside the network checks.
  See the [week 7 pilot](../pilots/week7/week7.md) for the timed steps and assessment coverage.
  Week 7 keeps the history join as [optional practice](weeks.md#optional-history-join).
  Required work no longer demonstrates that a student can repair a join.
  In week 9, the load report is the first candidate to defer if telemetry setup runs long.
- **How much can we verify individually?**
  Week 1 combines student-reported local readiness with GitHub workflow checks.
  A successful workflow verifies the runner’s environment.
  A checker can verify deployed behavior and configuration, while a quiz can probe reasoning about a changed case.
  Neither establishes who operated a debugger.
  At course start, the SET site publishes each student’s two [randomly assigned labs](../assessment/assessment.md#frequency), balanced within each group and period.
  Students [request a TA check](../assessment/assessment.md#requesting-a-practical-check) at an eligible checkpoint.
  Within each period, TAs serve scheduled and overdue requests before early requests.
  Students continue working while queued and the TA chooses a published question during the visit.
  Plan one [formative check](../assessment/assessment.md#frequency) per student in weeks 2–5 and another in weeks 6–9.
  TAs track both checks and any follow-up in the [web interface roster](../assessment/assessment.md#spot-check-roster), separate from grades.

## Student and staff time

Weeks 1–10 each have a 90-minute lecture and a 180-minute lab.
Session 11 reserves three hours per group for defenses only.
Weeks 2–9 share 80 lab minutes ({routine}).
Each bullet for weeks 2–9 represents one required investigation, including its evidence, report work and verification.
Plan two substantial investigations in 100 minutes or three when shorter cases fit.
Week 9 pilots three because the load report is a self-contained comparison using supplied results.
Weeks 1, 10 and 11 show the full session.
These are planning estimates awaiting a first-year pilot.

Of 81 clock hours, {contact_hours:g} are scheduled.
Allow 20 for setup and catch-up including Lab 0, 4.5 for nine quiz reviews and 5 for independent project work.
That leaves {reserve:g} hours in reserve.
By week 6, publish the [dedicated final project repository](../assessment/final.md#starting-repository) with a tested, tagged starting revision and no deliberate faults.

Students who miss the workshop must complete a [written TA consultation](../assessment/final.md#if-you-miss-the-workshop-consultation) before submitting their project.
Submit the recording and GitHub repository link in Moodle 48 hours before the group's defense session.
Keep technical documentation in GitHub.
Pilot a [three-minute demonstration](../assessment/final.md#recording-and-defense-pilot) with a timestamped summary verified by the TA and selective replay during the defense.
A TA may cover up to two groups of 25 students.
At three minutes of video and an estimated two minutes of marking and preparation per student, advance review takes 125 minutes per group or 250 minutes for two groups.
A TA covering two groups also needs two separate three-hour defense sessions.
Each student attends one six-minute slot including the transition.
Confirm that the extra three-hour session fits the timetable and staffing allocation.
Anyone who asked a partner to try the exercise mentions that request in the submission.

## How to read the weekly checks

Each week names one main outcome at its revised Bloom level.
Students can consult the wiki and discuss lab work in pairs.
[Guide new operations](../delivery/reference.md#reducing-guidance-within-and-across-labs) with inline commands, then vary the case within the lab.
In later labs, give fewer diagnostic hints for familiar operations while keeping routine setup explicit.
Students can use [step-specific troubleshooting, optional hints and the complete repair sequence](../delivery/reference.md#help-at-the-point-of-failure) during the lab without penalty.
For individual checks, vary the case so students choose the operation and target and may look up syntax.
For Friday and Saturday groups, [labs 1–9 are due](../assessment/assessment.md#submission-schedule) the following Thursday at 23:59.
Each student completes a [required report](../assessment/assessment.md#required-lab-reports) in their fork for each of these labs.
The final quiz opens the [project workshop](../assessment/final.md#project-workshop-and-defense-schedule) in session 10.
The course ends with the individual defense in session 11.
Include reporting in the existing activity estimates and pilot five minutes per lab.
[Lab 1 contributes 2% of the course grade and labs 2–9 contribute 3.5% each](../assessment/assessment.md#lab-weights).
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
The [grading model](../assessment/assessment.md) assigns 30% to labs, 40% to quizzes and 30% to the individual final.
The provisional [passing criteria](../assessment/assessment.md#passing-criteria) require 60/100 overall and all component minimums.
Confirm whether SET is pass/fail or awards a grade and whether the university permits this threshold.
[Passing the final](../assessment/final.md#passing-the-final) requires 5/10 overall, 2/3 for investigation and 1/2 for defense.
