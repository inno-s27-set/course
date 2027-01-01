# SET design handoff · 16 December 2026

The [original interview](https://github.com/inno-s27-set/course/blob/3e46d9baaa0e092ac6fab47a2fdf0ad1e7608cce/design/handoff.md) preserves the recorded project and the week 7 submission-counting pilot.
Each Q number identifies a question in that interview.
Gaps in the numbering reflect questions omitted from this handoff.
For current plans, see the [Lecture Polls evaluation](course-decisions/cdr/evaluate-lecture-polls.md) and the [individual exam](assessment/exam.md).

## Q179 · Open question about outages across time bands

The instructor answered through question 178.
Question 179 was asked and remains unanswered.
Resume with the same example before moving to another topic.

> **Example.**
> A continuous checker outage runs from Thursday 22:50 to 23:10.
> Should the lowest threshold reached during the outage apply to its entire duration?

The proposed rule would grant an extension because 20 minutes exceeds the 15-minute threshold reached at 23:00.
Using the 30-minute threshold at the start or counting each time band separately would give no extension.
The instructor has not chosen a rule yet.
Once decided, update [submission outages](assessment/assessment.md#submission-outages) and the decision log below.

Under the Friday and Saturday timetable, [labs 1–9 are due](assessment/assessment.md#submission-schedule) the following Thursday at 23:59 for all groups.
The agreed submission safeguard starts at 23:55 and includes the deadline.
Keep these explicit times, which are four minutes apart.
The checker alone remains subject to the duration thresholds.

The instructor will clarify the appeal procedure separately.
Leave that question open until the instructor reports back.
Continue the interview one material decision at a time.
Explain tradeoffs, recommend an option, wait for the instructor’s choice and record it in the relevant design files.
The goal is a first-year spring course another instructor can teach with minimal consultation.

## Current course references

- For lab preparation and delivery, see [repository layout](course-decisions/cdr/private-labs-repository.md), [release of changes](course-decisions/cdr/release-changes-together.md) and [staging deployment](course-decisions/cdr/deploy-from-source.md).
- For scheduling, see [lab time allocation](course-decisions/cdr/allocate-lab-time.md) and the [weekly schedule](views/schedule.md).
- For the exam, see [incident selection](course-decisions/cdr/staff-prepared-incident.md), [repair evaluation](course-decisions/cdr/evaluate-supplied-repairs.md), [supervised investigation](course-decisions/cdr/supervised-investigation.md) and [live defense](course-decisions/cdr/live-defense.md).

## Editing workflow

Start with the [assessment design](assessment/assessment.md) and [interview decisions](#interview-decisions).
Follow the [design editing guide](AGENTS.md) for source files, regeneration and checks.

Run `uv run python design/helpers/simulate_workload.py --all` to review the workload scenarios across teaching plans.
If the model changes, reconcile the results with the [TA workload study](studies/ta-workload/README.md).

## Reading order

1. [Course design](README.md), [eleven-session plan](curriculum/scenarios.md), [assessment](assessment/assessment.md) and [exam](assessment/exam.md).
2. [SWP evidence](curriculum/swp-evidence.md) and the [December planning report](../meetings/meetings/14-12-26/report.md).
   Colleagues need a concrete inventory of problems, topics, depth, integrations, tradeoffs and estimated hours.
   The [November report](../meetings/meetings/30-11-26/report.md) explains earlier decisions.
3. [Draft syllabus](../syllabus.md) for rationale and candidate skills.
   Later interview decisions supersede conflicting draft choices.
   See the [weekly plans](plans/README.md) for scheduled work and the [investigation cases](README.md#teaching-and-assessment-materials) for pilot ideas.
4. See [historical sources](external.md) for the 2026 Software Project requirements, technology inventory and earlier Toolkit examples.
   The 2026 evidence does not establish the 2027 rules or which skills students struggled with.

## Decisions to preserve

### Course outcomes and the boundary with SWP

SET prepares every student to perform routine operations and investigate common failures in a familiar system.
SWP teams later build customer products without routine technical guidance.
Use revised Bloom levels per observable outcome.
Teach students to explain decisions and compare supplied alternatives using given criteria.
Independent technology selection belongs to SWP.

### Teaching materials and course structure

Use tutorials rather than purely theoretical lectures.
Teach concepts, principles, tradeoffs in tutorials.
Organize labs around problems that motivate exercises.
Provide a wiki with course terms from day one.
Course documentation is authoritative.
Flag any deliberately questionable artifact explicitly.

### Pinned dependencies

Keep dependencies pinned.

### Investigation design

Reduce guidance over time for what was taught.
Mix independent and chained failures.
Plan exercises to be doable during the lab.
Choose an appropriate number of exercises

### Peer review and access to agents

Students protect main to not push commits without a PR.
Students open and approve a PR for each exercise.
Students get an approve for PRs from their neighbor.
The PR template provides minimum acceptance criteria.

Students complete tasks without agents.
There's no free agent that we can provide them.

### Class size and staffing

Ten lectures and eleven three-hour (astronomic hour) sessions, 250 students in ten groups, one TA per group.
Each TA may cover up to two groups (50 students).
Each group comes in their slot.
One TA's groups come in different slots.

### Quiz format and timing

Quizzes are closed-book and conceptual.
Quizzes are at the start of the lab.
Typical prepared students should finish in class.
There's a quiz in the first lab like a placement test that checks Python knowledge.

### Student workload

Three credits (allocated for this course) give 108 academic hours (or 81 astronomic hours).

### Laptop setup

Linux or macOS laptops, dual boot recommended for Windows users, WSL allowed.
WSL slows down processes.

Provided Nix devShell supplies package managers.
Using Nix devshell on student's machines is optional.
Unless we set up a Cache that students can use.

### Staging environment

Each student has a NixOS staging VM with 4 GB RAM and two CPUs.
In some labs, staging uses HTTP through Caddy on the university network by IP and port.
No HTTPS in university network.
Staging uses disposable credentials.
VM artifacts are disposable after assessment.
SET has no production environment.

### Staff-provided tools and tests

Staff provide instrumentation, tests and configuration.
Required work does not involve executing peers' submissions.

### Grades and passing requirements

Labs 30%, quizzes 40%, final 30%.
Passing requires overall and component minimums.
For checks, TA asks checkpoint questions.

### Checker retries and evidence

Unlimited autochecker retries before the deadline.
Autocheck deployed state and configuration.
Peer reviews affect the grade (participation). 
CI activity doesn't affect grading.
VM checks cannot certify individual reasoning or local tool operation.

### Requirements and architecture documentation

Students see a requirements lifecycle example in lab repos.
Students do not maintain requirements or architecture documentation.

## Open decisions with consequences

### Grading details

Passing labs requires 80% across weighted labs and two completed practical checks during labs.
No individual lab has a score minimum.
The quiz floor is 50% across the best eight quizzes.

### Appeals and record retention

The instructor will clarify university appeal procedures, deadlines and rules for recording, retention and deletion.

### Grading and reassessment rules

Confirm institutional pass and reassessment rules.
Confirm whether SET is pass/fail or awards a grade and whether the provisional 60% overall minimum applies.

### TA observation time

How much time can TAs spend observing practical work?
Pilot the time needed for two formative checks per student and clustered early departure requests.

### Peer review verification

Test GitHub review discovery with replacements, a report-only update and a later source change.

### Defense capacity and timetable

Verify [defense capacity](assessment/exam.md#defense-capacity) and confirm the timetable.

### Assessment coverage and independent review

Check whether any practical skill is assessed solely by a conceptual quiz.
Ask a second instructor to teach or grade from the materials.

### Weekly sequence and optional tools

Confirm weekly ordering.
Lab activation scripts, submodules, advanced Git recovery and the exact wiki delivery method are conditional ideas.

## Interview decisions

### Labs and deployment

#### Q46 · Scope review

Review the full course scope before running a detailed pilot.

#### Q47 · Deployment after week 3

Students deploy manually in week 4 and run a deployment command each week thereafter.

#### Q48 · Deployment cleanup and recovery

Assign routine cleanup to the deployment script.
Stop the previous project on switch and retain its data until assessment is confirmed.
See the [proposed recovery cases](delivery/lab-lifecycle.md#repeatable-staging-deployment-proposal).
Week 3 proposes targeted service recovery with a forced-stop demonstration.

#### Q49 · Independent operation selection

Students choose the operation and target independently with syntax lookup allowed.
Guided tasks include runnable commands inline.

#### Q50 · Fading guidance

Guidance fades both within and across labs.
Guide new operations even in later weeks and keep routine setup explicit.

#### Q51 · Troubleshooting support

Adopt troubleshooting at likely failure points, optional progressive hints, peer and TA help and a complete repair sequence available during the lab.
See [help at the point of failure](delivery/reference.md#help-at-the-point-of-failure).

#### Q52 · Technical credit

Assign technical credit to verified behavior and configuration.
TA spot checks are formative.

#### Q53 · First scripted deployment

Schedule the first scripted deployment in week 2.

#### Q54 · Week 2 VM setup

Schedule both student deployments on a basic VM in week 2.
The shared Thursday deadline clarified during Q177 supersedes the original next-session deadline.

#### Q56 · Lab reports

Require [short reports](assessment/assessment.md#required-lab-reports) with automatic completeness checks and occasional TA feedback.

#### Q57 · Lab scoring

Allocate 90% of each graded lab to technical results and 10% to report completeness.

#### Q58 · Week 1 technical credit

Require both passing local readiness results and GitHub workflow checks for full week 1 technical credit.
The nine graded labs close by session 10.

### Checker and lab weights

#### Q72 · Best complete attempt

Keep the highest total from one completed lab attempt, including the report.

#### Q73 · Partial credit

Weight investigations and award partial credit for individual observable requirements.

#### Q74 · Public checks and private infrastructure

Publish all graded checks, source, cases, expected results and scoring rules.
Official runs use a course-controlled copy and keep infrastructure, credentials and grades private.

#### Q75 · Official checker interface

Choose a [web interface](assessment/assessment.md#lab-submission-web-interface) for official lab checks and feedback.

#### Q76 · Receipt time and commit selection

Make the server receipt time decisive for deadline eligibility and pin the submitted commit at request time.

#### Q77 · Running revision

Require the running revision to match the submitted commit and report mismatches.

#### Q78 · Report-only changes

Allow different revisions when all differences are confined to designated report paths.

#### Q79 · Lab weights

Give lab 1 a 2% course weight and each of labs 2–9 a 3.5% weight.

### Quiz design

#### Q80 · Quiz weights

Count the best eight of nine quiz percentages at 5% each, with missed quizzes entered as zero.

#### Q81 · Quiz length

Use five one-point questions per quiz.

#### Q82 · Answer choices

Specify four options and exactly one correct answer per question.

#### Q83 · Weekly coverage

Assign all five questions to week 1 in session 2, then four to the previous week and one to an earlier week in sessions 3–10.

#### Q84 · Practice materials

Provide outcomes, wiki links and explained practice questions while keeping the graded question bank private.

#### Q85 · Electronic devices

Prohibit electronic devices during quizzes.

#### Q86 · Paper variants

Distribute equivalent paper variants across groups, with one per distinct start time as the working plan.

#### Q87 · Peer marking proposal

**Superseded by [Q88](#q88--ta-grading).**
The original proposal had students mark each other’s quizzes.

#### Q88 · TA grading

TAs grade quizzes after class.

#### Q89 · Answer release

Release answers and explanations for each used variant after all groups finish the quiz.

#### Q90 · Response entry and scoring

Assign response entry to TAs and automatic scoring by variant to the web interface.

#### Q91 · Student feedback

Show individual scores, the aggregate score, released answers and explanations.
The proposal for revision suggestions by learning outcome was deferred in [Q92](#q92--assessment-interface-and-official-gradebook).

### Grade records and thresholds

#### Q92 · Assessment interface and official gradebook

Limit the custom interface to lab and quiz assessment with grade export to Moodle.
Moodle holds the official gradebook.
Defer the learning outcome dashboard from question 91.

#### Q93 · Moodle marks after shutdown

Keep all 18 lab and quiz marks in Moodle.

#### Q94 · Retained lab evidence

Retain [all lab attempt results](assessment/assessment.md#evidence-to-retain-after-shutdown) and submitted materials for the highest-scoring eligible complete attempt only.
Confirm archive ownership, access and institutional retention rules.

#### Q95 · Weighted lab minimum

Set the weighted lab minimum at 80% (24/30).

#### Q96 · Individual lab scores

Make the [weighted lab minimum](assessment/assessment.md#lab-weights) the only lab score requirement.

#### Q97 · Quiz minimum

Set the [quiz minimum](assessment/assessment.md#quiz-weights) at 50% across the best eight of nine quizzes (20/40).

#### Q98 · Provisional overall minimum

Provisionally set the overall pass mark at 60% in addition to all component minimums.
The official grading format remains open.

#### Q99 · Choice of reassessment component

Let students who meet every component minimum but fall short overall [choose one component for reassessment](assessment/assessment.md#reassessment-for-an-overall-shortfall), subject to university rules.

#### Q100 · Score after reassessment

Keep the higher passing component score when reassessing an overall shortfall.

#### Q101 · Extra quiz for an overall shortfall

Give students choosing [quiz reassessment for an overall shortfall](assessment/assessment.md#extra-quiz-for-an-overall-shortfall) one additional cumulative five-question quiz and count the best eight of ten.

#### Q102 · Lab resubmissions for an overall shortfall

Allow [resubmission of up to two labs](assessment/assessment.md#lab-resubmissions-for-an-overall-shortfall) of the student’s choice for an overall shortfall, retaining the best complete attempt per lab.

#### Q104 · Reassessment below the lab minimum

Reopen all nine labs for [students below 24/30](assessment/assessment.md#reassessment-below-the-lab-minimum) during a designated window.
Students choose which labs to improve under the original checks and scoring rules.

#### Q105 · Reassessment below the quiz minimum

Adopt a [60-minute cumulative closed-book paper test](assessment/assessment.md#reassessment-below-the-quiz-minimum) for students below 20/40 on quizzes.
Scale 20 questions to 40 points and require at least 10 correct answers.

#### Q106 · Passing cumulative test

Count the full scaled score for a passing cumulative test.
The scaled score replaces the original quiz contribution without a cap at 20/40.

#### Q107 · Failed cumulative test

Keep the higher of the original quiz contribution and the scaled cumulative test score if both fall below 20/40.
The quiz component remains failed.

#### Q108 · Remaining overall shortfall

Allow the [overall shortfall procedure](assessment/assessment.md#reassessment-for-an-overall-shortfall) in the same round once reassessment brings every component up to its minimum, subject to university rules.

#### Q109 · Extra quiz after a passing cumulative test

Award exactly one additional course point for at least 3/5 on the [extra quiz](assessment/assessment.md#extra-quiz-for-an-overall-shortfall) after a passing cumulative test.
A lower score leaves the contribution unchanged.

### Practical checks

#### Q110 · Question selection

Adopt a [staff question bank organized by milestone](assessment/assessment.md#choosing-a-question).
Ask about a completed step, falling back to a previous lab or returning later if needed.

#### Q111 · Check frequency

Schedule [two formative checks](assessment/assessment.md#frequency) per student, one in weeks 2–5 and one in weeks 6–9.

#### Q112 · Published questions and private guidance

Publish [exact spot-check questions](assessment/assessment.md#placement-in-lab-tasks) at the relevant checkpoints and keep expected responses and TA hints in the instructor guide.

#### Q113 · TA roster

Put the [group roster](assessment/assessment.md#spot-check-roster) in the assessment web interface with check status, observed milestone and optional follow-up notes, separate from grades.

#### Q114 · Guided demonstrations

Count guided demonstrations as completed checks and flag them separately for follow-up when possible.

#### Q115 · Feedback

Make [verbal feedback](assessment/assessment.md#giving-feedback) standard and allow an optional written practice suggestion visible to the student.
TAs can record a check without typing.

### Earlier observability practice

#### Q129 · OpenObserve progression

Introduce [hands-on OpenObserve use](delivery/evaluate-evidence.md#introducing-openobserve) in week 4 over an SSH tunnel after a week 1 demonstration and week 3 Compose logs.
Introduce request correlation in week 5 and reuse it in week 7.
Keep dashboard evaluation, traces and load evidence in week 9.

#### Q130 · Connection diagnosis

Adopt a [guided comparison](delivery/verify-release.md#locate-a-failed-connection-from-the-laptop) of VM and laptop requests with application logs before and after repair.
Use a successful request to check log visibility and inspect the published address to explain the failure.

### Investigation workload

#### Q135 · Investigations per lab

Plan [two or three required investigations](delivery/rehearsal.md#investigation-structure) for labs 2–9.
The proposed schedule groups existing work into two per lab except week 9, which has three.

### Database scope

#### Q136 · Join authoring and repair

Keep independent join authoring and repair outside the required scope.

### Lab attendance

#### Q144 · Permission to leave early

Require students to stay until the session ends or [ask the TA to verify completion on the assessment site](assessment/assessment.md#attendance-and-early-departure) before leaving early.
Include peer review and any scheduled formative check.
Guided checks count and missed checks receive priority at the next opportunity.

#### Q145 · Completion evidence for early departure

Require all technical checks to pass and the report to be complete in one official attempt for early departure.
TAs may make an exception for infrastructure failures or checker outages without changing grades.

#### Q146 · Replacement reviewers

Let students [arrange replacement reviews](delivery/collaboration.md#when-a-partner-is-absent-or-still-working) themselves when a partner is absent or still working.
Track approval received and approval given for the lab independently of the original pairing.

#### Q147 · Approval discovery

Adopt [automatic discovery and verification of approvals](assessment/assessment.md#automatic-peer-review-verification) across registered forks for each lab.
A student can supply a missed PR link for the same automated verification.

#### Q148 · Fresh approval after changes

Require fresh approval when the latest PR head differs from the approved revision outside the lab’s designated report paths.
Use the same file comparison as for deployment verification.

#### Q149 · Credit for the reviewer

Reviewers keep credit for their approval if the author later changes the PR.
Only the author needs to obtain fresh approval for changes outside designated report paths.

#### Q150 · Timestamped departure approval

**Superseded by [Q152](#q152--departure-status-on-the-roster).**
The original rule required timestamped TA approval on the SET site.

#### Q151 · Attendance recording

Adopt [end-of-lab QR attendance](assessment/assessment.md#recording-lab-attendance) for labs 1–9.
Students on a break must return for the scan.
The TA manually marks students present in the university system when granting early departure.

#### Q152 · Departure status on the roster

Retain only **In progress** and **Ready to leave** on the SET roster.
Remove the approval button, timestamp and permission record.
Only the TA can grant permission.

#### Q153 · Effect of absence

Keep attendance for university purposes only.
Absence adds no SET penalty, attendance threshold or make-up demonstration.
Existing deadlines, quiz scoring and formative follow-up still apply.

### Required participation

#### Q155 · Practical checks required to pass

Require [both practical checks](assessment/assessment.md#frequency) in addition to 24/30 for a lab pass.
Independent and guided demonstrations count equally.
Incorrect answers cost no points.
Offer [make-up opportunities](assessment/assessment.md#missed-practical-checks) for missed checks.
Attendance itself still carries no SET penalty.

#### Q156 · Make-up schedule

**Superseded.**
The original schedule offered make-up checks in later labs and at the week 10 project consultation.
Under the [current assessment rules](assessment/assessment.md#missed-practical-checks), offer pending checks at the next opportunity.
Any checks still outstanding go to formal reassessment, subject to university rules.

#### Q157 · Project-based make-up checks

**Superseded.**
The week 10 make-up used the running final project without reopening earlier labs.
See [Q156](#q156--make-up-schedule) for the current procedure.

#### Q158 · Practical check records in Moodle

Add [two student-visible, zero-weight items in Moodle](assessment/assessment.md#moodle-grade-export), one for each practical check period.
Keep detailed TA observations private and update the original period after a make-up.

#### Q159 · Weekly grade export

Include both practical check statuses in the weekly Moodle export alongside available lab and quiz scores.

### Practical check questions and requests

#### Q161 · Exercise checkpoints

The [exercise checkpoint policy](assessment/assessment.md#exercise-checkpoints) supersedes the original distinction in Q161.
Each exercise ends with one checkpoint.
A TA may ask any published question there.
The TA chooses the question and guided demonstrations count.

#### Q162 · Check requests

Adopt a [request queue on the SET site](assessment/assessment.md#requesting-a-practical-check).
Show students their scheduled lab, checkpoints, published questions and personal request and completion status.
Show TAs the queue and scheduled students who have yet to request a check.
Students keep working while queued.

#### Q163 · Switching checkpoints

Let students switch to another completed checkpoint without losing their queue position.
The TA can choose another completed checkpoint or ask the student to reproduce a relevant operation after finishing the lab.

#### Q164 · Breaks and missed calls

Let students cancel before a break and require the TA to remove a request if the student is away when called.
In either case the student rejoins at the back on return.
The check stays pending without a point deduction.

#### Q165 · Early requests

Permit early requests within the same four-week period.
Serve scheduled and overdue requests first.
Early completion satisfies that period and an unserved early request leaves the original schedule intact.

#### Q166 · Assignment of check dates

Automatically [assign one lab per student per period](assessment/assessment.md#frequency) using independent random draws balanced within each group.
Publish both assignments at course start and track actual completion separately.

#### Q167 · Two checks in one visit

Allow an overdue first-period check and a scheduled second-period check [during one visit](assessment/assessment.md#missed-practical-checks) in weeks 6–9.
Require two distinct demonstrations and record each completion separately.

#### Q168 · Checks before early departure

Require all practical checks due today or overdue for [early departure](assessment/assessment.md#attendance-and-early-departure).
Optional early requests do not block departure and pending checks can carry over at the scheduled end.

### TA workload

#### Q169 · Week 7 workload simulation

The instructor approved a week 7 paper simulation for one TA and 25 students.
Run `uv run python design/helpers/simulate_workload.py --plan PLAN-07` to reproduce the [TA workload study](studies/ta-workload/README.md) scenarios.
Moving six visits earlier cleared the required queue in the late rush scenario.
The arrival times, service durations and service order across different kinds of requests are assumptions for the pilot.

#### Q170 · TA-initiated checks

Allow [TA-initiated checks](assessment/assessment.md#ta-initiated-checks) when a TA notices a checkpoint during ordinary lab work.
The TA may record completion directly without requiring the student to join the queue first.

#### Q171 · Request channels

Keep all student requests for practical checks on the SET site.
Students may raise a hand for technical help.
TAs may initiate an unqueued check when both queue sections are empty.

#### Q172 · Balancing help and checks

Give TAs [discretion to balance help and practical checks](assessment/assessment.md#balancing-help-and-practical-checks).
Prioritize blocked students and revisit the queue regularly.

#### Q173 · Offline practical checks

Keep [practical checks running offline](assessment/assessment.md#offline-practical-checks) during a SET site outage.
TAs download the roster before class, record demonstrations manually and reconcile completions after recovery.

### Submission outages

#### Q174 · Who receives an extension

Extend the [lab deadline for all affected students](assessment/assessment.md#submission-outages) when an assessment site outage prevents submission near the deadline.
The server receipt rule still applies.

#### Q175 · Revised deadline

Set the revised deadline to the later of the original deadline and 24 hours after official submissions resume.

#### Q176 · Final 24-hour rule

**Superseded by [Q177](#q177--continuous-outage-monitoring).**
The original rule covered any submission outage in the final 24 hours.

#### Q177 · Continuous outage monitoring

Use [monitored continuous outage thresholds](assessment/assessment.md#submission-outages) for submissions and checker availability.

#### Q178 · Duration thresholds and submission safeguard

Set the continuous outage thresholds to 60 minutes before 22:00, 30 minutes from 22:00 and 15 minutes from 23:00.
Any confirmed submission outage from 23:55 through the 23:59 deadline qualifies regardless of duration.
This safeguard applies only to submissions.
Allow at least 24 hours after recovery.
