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

The [course decision records](course-decisions/README.md) now cover the [decisions listed on 1 January 2027](https://github.com/inno-s27-set/course/blob/41a55d0001a4e49c21830c2183d8ea3127700e36/design/handoff.md#decisions-to-preserve).
Use the linked records to check which choices still need confirmation.

- For teaching, see [preparation for SWP](course-decisions/cdr/prepare-for-swp.md), [tutorials and lab problems](course-decisions/cdr/teach-through-problems.md) and [requirements and architecture records](course-decisions/cdr/maintain-course-documentation.md).
- For investigations, see [what staff supply](course-decisions/cdr/supply-lab-checks.md), [when to reduce guidance](course-decisions/cdr/design-investigations.md), [independent exercise starts](course-decisions/cdr/isolate-exercises.md) and [how much work fits in class](course-decisions/cdr/fit-practice-in-class.md).
- For lab releases, see [private sources](course-decisions/cdr/private-labs-repository.md), [self-contained labs](course-decisions/cdr/keep-labs-self-contained.md), [pinned dependencies](course-decisions/cdr/pin-lab-dependencies.md) and [release of changes](course-decisions/cdr/release-changes-together.md).
- For student setup, see [Windows options](course-decisions/cdr/support-windows-users.md), the [Nix shell](course-decisions/cdr/support-laptop-setup.md), [practice forks](course-decisions/cdr/use-practice-forks.md) and [peer review](course-decisions/cdr/review-in-pairs.md).
- For staging, see [deployment](course-decisions/cdr/deploy-from-source.md), [HTTP](course-decisions/cdr/use-http-on-staging.md), [deployed evidence](course-decisions/cdr/verify-deployed-work.md) and [VM cleanup](course-decisions/cdr/discard-staging-state.md).
- For scheduling, see [student workload](constraints/con/course-workload.md), [group staffing](constraints/con/group-staffing.md), [lab 1 setup and the proposed diagnostic](course-decisions/cdr/allocate-lab-time.md) and the [weekly schedule](views/schedule.md).
- For quizzes, see [question format](course-decisions/cdr/assess-concepts-on-paper.md) and [timing](course-decisions/cdr/schedule-opening-quizzes.md).
- For grading, see [component and overall minimums](course-decisions/cdr/combine-assessments.md), [practical checks](course-decisions/cdr/require-practical-checks.md), [lab scores](course-decisions/cdr/grade-lab-results.md) and [checker retries](course-decisions/cdr/allow-checker-retries.md).
- For the exam, see [incident selection](course-decisions/cdr/staff-prepared-incident.md), [repair evaluation](course-decisions/cdr/evaluate-supplied-repairs.md), [supervision](course-decisions/cdr/supervised-investigation.md), the [report](course-decisions/cdr/submit-exam-report.md) and [live defense](course-decisions/cdr/live-defense.md).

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

## Open decisions with consequences

### Grading details

Course grading has 3 components: quizzes, labs, practical checks.

Course - 100 points.

- 10 quizzes: 40 points.
- 10 labs: 40 points.
  - technical solutions: 24 points
  - reports: 16 points
- 3 practical checks: 20 points
  - 2 checks before week 10: each 5 points
  - 1 check during weeks 10-11: 10 points

Components have a passing threshold at 70%:
- labs: 28 points
- quizzes: 28 points
- practical checks: 14 points

Course pass is at 70 points.

No individual lab, quiz, practical check has a passing threshold.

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

## Decisions to preserve

### Q49 · Independent operation selection

Students solve tasks on their own.
Students are provided with guidance in tasks where necessary.
Students choose operations necessary for solving a task on their own.
Students can look up syntax in the wiki or on the Internet.
Students should avoid using LLMs to solve tasks.
Guided tasks may include runnable commands inline.

#### Q50 · Fading guidance

Guidance fades both within and across labs.
The amount of guidance depends on competencies required for solving an exercise - whether they were taught/checked before.
Guide new operations even in later weeks.
Routine setup is explicit (what to clone, which rules to apply on GitHub).

#### Q51 · Troubleshooting support

Provide troubleshooting instructions at likely failure points.
Provide optional progressive hints about exercises to make them solvable.

#### Q52 · Technical credit

Automatically check deployed behavior and configuration (what's deployed matches what's on GitHub).

#### Q56 · Lab reports

Students write a report - answer checkpoint questions in given sections.
Completeness (sections non-empty) is checked automatically by the autochecker.

After the deadline, submissions are sampled (initially - 10% of the course) and checked using an LLM.
An exercise may be annulled if its report is inadequate.

#### Q57 · Lab scoring

Allocate 60% of each graded lab to technical results and 30% to report completeness and 10% to participation.

Each exercise in a lab will be worth the same percentage of the lab grade.

90 divided by 2, 3, 4, 5, 6 produces a terminating decimal so we'll be able to distribute percents equally if we have 2 to 6 exercises.

Participation for a partner of a student - partner approves all PRs that student requested to approve during the lab time.

#### Q72 · Best complete attempt

As a grade for the lab, use a completed attempt with the highest total (grade for the technical implementation + report).

#### Q73 · Partial credit

No partial credit for an exercise unless the problem is on staff side.
If the problem is on the staff side, give full grade for an exercise (technical implementation, report) automatically.
Don't redistribute percents between valid exercises.

#### Q74 · Public checks and private infrastructure

Publish all graded checks, source, cases, expected results and scoring rules (publish course portal implementation).
Official runs use a course-controlled copy and keep infrastructure, credentials and grades private.

#### Q75 · Official checker interface

Create a course portal for students and instructors.
Students can authenticate, specify the VM address, request checks.
TAs can enter grades, see for which students to conduct a practical check today.
Host one component (executor) on the university VM.
Host another component (portal, DB, monitoring, alerting) on the public VM.
Provide HTTPS access to the public version.

#### Q76 · Receipt time and commit selection

Record the submission time on the server.
Record the commit on github at the request time.
Use the recorded time when deciding whether the submission arrived before the deadline.

#### Q77 · Running revision

Require the running revision on the VM to match the submitted commit.
Report mismatches in the autochecker feedback.

### Quiz design

#### Q81 · Quiz length

Use 10 multiple-choice questions for each quiz.

30 minutes for a quiz.

#### Q82 · Answer choices

Specify four options and exactly one correct answer per question.

#### Quiz variants

For each question, specify required competencies and knowledge.
Generate question variants that match these competencies and knowledge.

Create two quiz variants per time slot (some groups attend at the same time, some at a different time) so that the neighbor has a different variant and subsequent groups have different variants.

#### Q83 · Weekly coverage

8 questions are about the last week.

2 questions are about the weeks before the last one.

#### Q84 · Practice materials

Provide outcomes, wiki links and explained practice questions while keeping the graded question bank private.

#### Q85 · Electronic devices

Prohibit electronic devices during quizzes.

#### Q86 · Paper variants

Distribute equivalent paper variants across groups, with one per distinct start time as the working plan.

All questions are on one A4 page.

There shall be a grid for answers at the top of the page.

#### Q88 · TA grading

TAs grade quizzes when it's convenient for them.

TAs enter grades on the course portal.

The portal calculates grades.

#### Quiz 1

Quiz during the lab 1 is a placement test that is used to assess existing student's knowledge.

It gives them 100% automatically but still shows their errors in answers.

#### Q89 · Answer release

Release answers and explanations for each used variant after all groups finish their quiz.

#### Q91 · Student feedback

Show individual scores, the aggregate score, released answers and explanations (with references to competencies and knowledge).

#### Q92 · Course portal and Moodle

Course portal shall support exporting grades to Moodle.
Moodle shall store the official gradebook.
Grades shall be uploaded to Moodle weekly to not lose significant progress accidentally.

#### Course portal and BAAM

Course portal shall support uploads of attendance from BAAM.

#### Course coverage and planning materials

Don't provide exact quiz questions in the course repo.
Required competencies and knowledge are allowed.

#### Exercise checks

The portal shall allow students check individual exercises.
The portal shall allow students to specify the PR in their repository that contains the exercise solution.
The portal shall retain till the end of the course the information about each submission (not the snapshot; other relevant information like the PR link, branch, commit etc.)

### Grade records and thresholds

#### Q99 · Choice of reassessment component

Students who get minimum for each component pass the course.
There won't be any reassessment opportunity of any component (e.g. write an extra quiz or re-submit a lab after the deadline).

### Practical checks

#### Q110 · Question selection

TAs ask questions from a checkpoint.
They may ask follow-up questions.

#### Q111 · Check frequency

The first check is in weeks 2-5.
The second check is in weeks 6-9.
The third in weeks 10-11.
The check in week 11 is based on checkpoints in the lab 10.

#### Q112 · Published questions and private guidance

Publish checkpoint questions.
Keep expected responses and TA hints in the private labs repo.

#### Q113 · TA roster

The portal shall show to the TA for whom of the students a practical check is due today.
The portal shall let them enter the score and optional follow-up notes.

#### Q115 · Feedback

The TA shall give verbal feedback to finish the practical check.

## Unreviewed interview decisions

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

#### Q51 · Troubleshooting support

peer and TA help and a complete repair sequence available during the lab.
See [help at the point of failure](delivery/reference.md#help-at-the-point-of-failure).

#### Q52 · Technical credit

TA spot checks are formative.

#### Q53 · First scripted deployment

Schedule the first scripted deployment in week 2.

#### Q54 · Week 2 VM setup

Schedule both student deployments on a basic VM in week 2.
The shared Thursday deadline clarified during Q177 supersedes the original next-session deadline.

#### Q56 · Lab reports

Require [short reports](assessment/assessment.md#required-lab-reports) with occasional TA feedback.

#### Q58 · Week 1 technical credit

Require both passing local readiness results and GitHub workflow checks for full week 1 technical credit.
The nine graded labs close by session 10.

### Checker and lab weights

#### Q78 · Report-only changes

Allow different revisions when all differences are confined to designated report paths.

#### Q79 · Lab weights

Give lab 1 a 2% course weight and each of labs 2–9 a 3.5% weight.

### Quiz design

#### Q87 · Peer marking proposal

**Superseded by [Q88](#q88--ta-grading).**
The original proposal had students mark each other’s quizzes.

#### Q90 · Response entry and scoring

Assign response entry to TAs and automatic scoring by variant to the web interface.

### Practical checks

#### Q114 · Guided demonstrations

Count guided demonstrations as completed checks and flag them separately for follow-up when possible.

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
