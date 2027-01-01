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
- For grading, see [component and overall minimums](course-decisions/cdr/combine-assessments.md), [checkpoint defenses](course-decisions/cdr/require-checkpoint-defenses.md), [lab scores](course-decisions/cdr/grade-lab-results.md) and [checker retries](course-decisions/cdr/allow-checker-retries.md).
- For the exam, see [incident selection](course-decisions/cdr/staff-prepared-incident.md), [repair evaluation](course-decisions/cdr/evaluate-supplied-repairs.md), [supervision](course-decisions/cdr/supervised-investigation.md), the [report](course-decisions/cdr/submit-exam-report.md) and [live defense](course-decisions/cdr/live-defense.md).

## Editing workflow

Start with the [assessment design](assessment/assessment.md).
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

### Grading details

Course grading has 3 components: quizzes, labs, checkpoint defenses.

Course - 100 points.

- 10 quizzes: 40 points.
- 10 labs: 40 points.
  - technical solutions: 24 points
  - reports: 16 points
- 3 checkpoint defenses: 20 points
  - 2 checks before week 10: each 5 points
  - 1 check during weeks 10-11: 10 points

Components have a passing threshold at 70%:
- labs: 28 points
- quizzes: 28 points
- checkpoint defenses: 14 points

Course pass is at 70 points.

No individual lab, quiz, checkpoint defense has a passing threshold.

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
TAs can enter grades, see for which students to conduct a checkpoint defense today.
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

### Checkpoint defenses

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

The portal shall show to the TA for whom of the students a checkpoint defense is due today.
The portal shall let them enter the score and optional follow-up notes.

#### Q115 · Feedback

The TA shall give verbal feedback before finishing the checkpoint defense.

### Appeals

Appeal for a lab: if a student reports that an exercise is unsolvable and staff confirms that, all students get full points for that exercise regardless of their progress in that exercise.

Appeal for a quiz: if a student reports that there's no correct answer for a question and the staff confirms that, all students get full points for that question.

Appeal for a checkpoint defense: the student discusses their checkpoint report with the TA.
TA reviews the version available at the time of the defense.
It's closest to what the student answered during the defense.

#### Third checkpoint defense

TA may ask to defend any one checkpoint.

#### When to publish a lab

Students have labs at different slots.
If we publish a lab for one group, a group at a later slot may access it.
That later group may solve a lab before their slot starts.
To give groups equal chances, staff shall publish a lab as soon as the lab is ready.
Staff may retain a lab in a private repo before publishing where they can test things.

#### Practice merging

We can assume that for each exercise, the solution shall be known before the lab starts.
Therefore, we shouldn't hide it.
Students should practice merging branches from PRs.
To ensure mergeability, the patch for the next exercise should assume changes made in the previous exercise.
The patch for an exercise will reveal the solution to the previous exercise because it'll only be applicable when for the previous exercise, the change and the correct solution are applied.
The risk is that a broken exercise may prevent mergeability of subsequent patches.
Staff will try to avoid this risk by checking all exercises before publishing a lab.
If a broken exercise is published, staff will release a patch that fixes the exercise to make it mergeable.
If a broken exercise is reported during a slot, all groups that are working with a broken version get full points for that exercise and all subsequent exercises affected by this exercise. 
Groups that work with a correct exercise version don't automatically get full points for that exercise and subsequent exercises.
The staff should release a patch as soon as possible.

### Deadlines

The portal will show for each student when they can submit their lab.
The portal will let extend deadlines for multiple students.
Extending deadline for multiple students may be necessary in case the portal was unavailable.

The deadline for each student is determined based on their group slot.

The views for students shall provide information about appeal procedures, deadlines, and other course info.

#### Checkpoint defense

Around 6-7 minutes (depends on the checkpoint).

#### Attendance

No mandatory attendance.
However, the quiz and checkpoint defenses are offline only.

#### Checkpoint defense start

Conditions for starting a defense:
- The TA isn't busy
- The student hasn't yet defended in that checkpoint's period (weeks 2-5, weeks 6-9, or weeks 10-11)
- The student has committed and pushed the checkpoint report
- The exercise has been accepted by the portal

#### Checkpoint defense setup

At the start of the checkpoint, the student should prepare the state as it was at the start of the exercise.

#### PR review

Exercises are very sequential.
The partner may not be available when the student is ready with an exercise.

Student sets themselves as an assignee for a PR.

Students will practice more GitHub in SWP.
They'll need reviews when they have several people to contribute changes.

If a student doesn't depend on the partner, they can spare time not waiting for an approval.

### Participation points

None.

#### Work in pairs (discarded)

One idea was about working in pairs.
Participation for a partner of a student - partner approves all PRs that the student requested to approve during the lab time.
However, dependency on the partner may block the student so this idea was discarded.

#### Attendance is participation

Another idea - attendance=participation.
But there's no real point in enforcing attendance.
Sitting in a class may let students communicate faster.
But they can as well sit outside of the class and communicate.
So, this idea was also discarded.

#### When attendance is useful

Students should attend quizzes to be able to get a grade for them.
Students should attend the lab when they've completed a checkpoint and want to defend it.
They'll have a better chance to catch the TA when they're free if they sit at the lab.
Another reason to sit in a lab is that the student wants to get TA's or classmate's assistance.

### Checkpoint defense capacity and timetable

Students shall see on the portal that they should defend at a particular lab.
They should confirm before the lab that they're going to defend.
Otherwise, the TA is free to reorder the defenses order.
The TA will probably be able to conduct up to 8 defenses per lab.
Students should plan accordingly and not skip their slots.

### Assessment coverage

First method - the most trustworthy and uniform assessment method - is quizzes.
Each student answers the questions that touch the same set of competencies and knowledge.

Second method - third defense.
TAs assess the competencies in the hardest tasks.
Depending on the checkpoint, a different group of competencies is assessed.

Third method - first two defenses.
Students can be partitioned into groups based on which checkpoint they defend.
There is a large variability in the sets of competencies assessed because checkpoints come from different weeks.

Fourth method - sampling and assessing checkpoint reports.
The exercise may be annulled if the report is confirmed by the staff to be suspicious.
This random sampling might encourage students to write good reports and write them on their own.

### Annulling exercise result

If a suspicious checkpoint report is discovered, TA may ask the student to defend that checkpoint in a next lab.
If the student is unable to do that, the exercise result is annulled.

### Help for TAs

Each lab repo provides additional information for TA help.

### Help for students

See [help at the point of failure](delivery/reference.md#help-at-the-point-of-failure).

### Checkpoint defense grading

Defenses are graded.

### Week 1

The portal checks GitHub state and CI results.
And the reports readiness.

### Lab design

A lab consists of several exercises.

Each exercise has a canonical solution.

Each solution is a sequence of activities.

Activities are ordered to go through all candidate fix patches that address the problem introduced in the change patch.

Activities are usually abstract.
Completing an activity requires performing operations.
We assume there's a canonical sequence of operations.

We mostly let students think about the operations to use for each activity.
However, for operations that we want to teach, we may provide detailed instructions.

Other operations from the canonical sequence are only hinted at.
Such operations are guided.

Students aren't required to follow the canonical solution if they know another solution.
Students should be ready to defend any solution at the checkpoint.

### Labs complexity

We aim at giving students a chance to work independently.
Therefore, we're not going to write detailed instructions for each operations in the published labs.
However, we'll have them in the private version.

### Attendance

Attendance is tracked based on quizzes.

### Leaving early

We don't require students to stay till the end of the lab.
Students may leave early.
They shouldn't leave early if they need to defend today.
They can see that on the portal.
We don't require them to defend if they want to leave.
They don't need to ask for a permission to leave.

### Quiz attendance

Students may not leave during the quiz.

### Checkpoint defense

If it's student's slot today to defend, they can defend any checkpoint.
Whichever is more convenient when the TA is available to conduct a defense.

### Moodle gradebook

Gradebook has entries for
- defenses
- labs
- quizzes

### Portal export

Export matches moodle

### Checkpoint defense questions

TA asks all checkpoint questions and maybe follow-ups if time allows.

#### Q162 · Defense requests

Some students may want to defend ahead of time in the defense period.
They may ask the TA to defend if the TA isn't busy.
The portal shall let TAs mark them ahead of time.
The portal shall reschedule checks in subsequent labs for that group for that TA.
It's the duty of students to request defenses timely.
The TA shall not approach students and suggest a defense.

#### Group slots

Students can defend or write quiz only in their group's lab slot.
They may join other groups' slots otherwise, e.g. to work with friends.

#### Overdue defense

Not permitted unless the student has a legal excuse.
In this case, the defense is based on the labs for that defense' period.
Only in this case there can be two defenses during one lab.

#### Technical help

The TA shall balance unblocking students (helping them resolve technical problems) and defenses.

#### Q173 · Offline checkpoint defenses

Export and send to the course group the defenses schedule before labs start.
If the portal goes offline, TAs will be able to download the schedule and conduct defenses.

## Unreviewed interview decisions

### Lab helper scripts

Do we provide `./lab`?

What does it do?

Ideas:

- Full setup for an exercise
- Applying a change patch
- Applying a fix patch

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

### Checkpoint defenses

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

### Lab attendance

### Required participation

### Checkpoint defense questions and requests

### TA workload

#### Q169 · Week 7 workload simulation

<!-- TODO need a new simulation with live requests (without a queue on the portal) -->

The instructor approved a week 7 paper simulation for one TA and 25 students.
Run `uv run python design/helpers/simulate_workload.py --plan PLAN-07` to reproduce the [TA workload study](studies/ta-workload/README.md) scenarios.
Moving six visits earlier cleared the required queue in the late rush scenario.
The arrival times, service durations and service order across different kinds of requests are assumptions for the pilot.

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
