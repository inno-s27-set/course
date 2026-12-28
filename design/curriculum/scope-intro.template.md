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
  Measure both builds in [the revision lab](../delivery/verify-release.md#early-staging-exercises-proposal), including SSH login and cloning the public fork over HTTPS on a basic VM.
  Students use a [supplied command](../course-decisions/cdr/deploy-from-source.md) in the revision and persistence labs, deploy manually in the staging lab and resume the command in subsequent practice labs.
  Budget the starting deployment within setup where needed and the repaired version within verification.
  Measure both on a VM still running the preceding lab before relying on these estimates.
  In the staging lab, time the first [OpenObserve lookup](../delivery/evaluate-evidence.md#introducing-openobserve) alongside the network checks.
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
Labs marked for the shared routine reserve 80 minutes ({routine}).
Each bullet in those labs represents an exercise, including its evidence, report work and verification.
The exercises share 100 minutes.
Each has its own starting state and can be attempted independently.
Setup, investigation workshop and defense plans show the full session.
These are planning estimates awaiting timing data from first-year students.

Of 81 clock hours, {contact_hours:g} are scheduled.
Allow 20 for setup and catch-up including Lab 0 and 4.5 for nine quiz reviews.
That leaves {reserve:g} hours in reserve because the investigation and submission take place in class.

Check [defense capacity](../assessment/exam.md#defense-capacity) for 25 students per group without counting on volunteers.
A TA covering two groups needs two separate three-hour sessions.
Measure [marking and preparation time](../assessment/grading.md#pilot-before-setting-policy) separately.

## How to read the weekly checks

Each weekly summary gives the expected scope.
See the weekly plan for the actions students should perform with each knowledge item.
Exercise checkpoints and individual quiz questions define the checks.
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
