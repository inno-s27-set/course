# SET design handoff · 16 December 2026

The [original interview](https://github.com/inno-s27-set/course/blob/3e46d9baaa0e092ac6fab47a2fdf0ad1e7608cce/design/handoff.md) preserves the recorded project and the week 7 submission-counting pilot.
Question numbers below follow that interview.
For current plans, see the [Lecture Polls evaluation](course-decisions/cdr/evaluate-lecture-polls.md) and the [individual exam](assessment/exam.md).

## Resume at question 179

The instructor answered through question 178.
Question 179 was asked and remains unanswered.
Resume with the same example before moving to another topic.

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

## Course decisions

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

- SET prepares every student to perform routine operations and investigate common failures in a familiar system.
  SWP teams later build customer products without routine technical guidance.
  Use revised Bloom levels per observable outcome.
  Teach students to explain decisions and compare supplied alternatives using given criteria.
  Independent technology selection belongs to SWP.
- Follow the system across weeks, organize labs around problems, teach concepts and tradeoffs in lectures, and provide a linked wiki from day one.
  The wiki interface remains open.
  Course documentation is authoritative.
  Flag any deliberately questionable artifact explicitly.
- Keep dependencies pinned.
  Reduce diagnostic guidance over time.
  Mix independent and chained failures.
  Default to two substantial investigations in labs 2–9, or three when shorter cases fit.
  Students protect main, discuss in pairs, open and approve PRs.
  Keep descriptions optional.
  No agent access is assumed.
- Ten lectures and eleven three-hour sessions, 250 students in ten groups, one TA per group.
  Each TA may cover up to two groups (50 students).
  Quizzes are closed-book and conceptual.
  Typical prepared students should finish in class.
  Three credits give 81 clock hours including 48 scheduled hours.
  The earlier independent budget allowed 20 hours for setup and catch-up, 4.5 for quiz review and 3.5 in reserve.
- Linux or macOS laptops, dual boot recommended for Windows users, WSL allowed.
  Provided Nix devShell supplies package managers.
  Each student has a NixOS staging VM with 4 GB RAM and two CPUs.
  Staging uses HTTP through Caddy on the university network by IP and port with disposable credentials.
  VM artifacts are disposable after assessment.
  SET has no production environment.
- Staff provide instrumentation, tests and configuration.
  Required work does not involve executing peers' submissions.
- Labs 30%, quizzes 40%, final 30%.
  Passing requires overall and component minimums.
  Passing labs requires 80% across weighted labs and two completed practical checks.
  No individual lab has a score minimum.
  The quiz floor is 50% across the best eight quizzes.
  Unlimited checker retries before the deadline.
  Prioritize deployed state and configuration.
  Peer review history and CI activity are secondary.
  VM checks cannot certify individual reasoning or local tool operation.
- Students see a requirements lifecycle example.
  They do not maintain requirements or architecture documentation.

## Open decisions with consequences

- The instructor will clarify university appeal procedures, deadlines and rules for recording, retention and deletion.
- Confirm institutional pass and reassessment rules.
  Confirm whether SET is pass/fail or awards a grade and whether the provisional 60% overall minimum applies.
- How much time can TAs spend observing practical work?
  Pilot the time needed for two formative checks per student and clustered early departure requests.
  Test GitHub review discovery with replacements, a report-only update and a later source change.
- Verify [defense capacity](assessment/exam.md#defense-capacity) and confirm the timetable.
- Check whether any practical skill is assessed solely by a conceptual quiz.
  Ask a second instructor to teach or grade from the materials.
- Confirm weekly ordering.
  Lab activation scripts, submodules, advanced Git recovery and the exact wiki delivery method are conditional ideas.

## Interview decisions

### Labs and deployment · Questions 46–58

Question 46 chose a broad scope review before a detailed pilot.
Questions 47 and 53 scheduled the first scripted deployment in week 2, manual deployment in week 4 and a student-run command each week thereafter.
Question 48 assigned routine cleanup to the deployment script.
Stop the previous project on switch and retain its data until assessment is confirmed.
See the [proposed recovery cases](delivery/lab-lifecycle.md#repeatable-staging-deployment-proposal).
Week 3 proposes targeted service recovery with a forced-stop demonstration.
Question 49 established that students choose the operation and target independently with syntax lookup allowed.
Guided tasks include runnable commands inline.
Question 50 established that guidance fades both within and across labs.
Guide new operations even in later weeks and keep routine setup explicit.
Question 51 adopted troubleshooting at likely failure points, optional progressive hints, peer and TA help and a complete repair sequence available during the lab.
See [help at the point of failure](delivery/reference.md#help-at-the-point-of-failure).
Question 52 assigned technical credit to verified behavior and configuration.
TA spot checks are formative.
Question 54 scheduled both student deployments on a basic VM in week 2.
The shared Thursday deadline clarified during question 177 supersedes the original next-session deadline.
Question 56 requires [short reports](assessment/assessment.md#required-lab-reports) with automatic completeness checks and occasional TA feedback.
Question 57 allocates 90% of each graded lab to technical results and 10% to report completeness.
Question 58 requires both passing local readiness results and GitHub workflow checks for full week 1 technical credit.
The nine graded labs close by session 10.

### Checker and lab weights · Questions 72–79

Question 72 keeps the highest total from one completed lab attempt, including the report.
Question 73 weights investigations and awards partial credit for individual observable requirements.
Question 74 publishes all graded checks, source, cases, expected results and scoring rules.
Official runs use a course-controlled copy and keep infrastructure, credentials and grades private.
Question 75 chose a [web interface](assessment/assessment.md#lab-submission-web-interface) for official lab checks and feedback.
Question 76 makes the server receipt time decisive for deadline eligibility and pins the submitted commit at request time.
Question 77 requires the running revision to match the submitted commit and reports mismatches.
Question 78 allows different revisions when all differences are confined to designated report paths.
Question 79 gives lab 1 a 2% course weight and each of labs 2–9 a 3.5% weight.

### Quiz design · Questions 80–91

Question 80 counts the best eight of nine quiz percentages at 5% each, with missed quizzes entered as zero.
Question 81 sets five one-point questions per quiz.
Question 82 specifies four options and exactly one correct answer per question.
Question 83 assigns all five questions to week 1 in session 2, then four to the previous week and one to an earlier week in sessions 3–10.
Question 84 provides outcomes, wiki links and explained practice questions while keeping the graded question bank private.
Question 85 prohibits electronic devices during quizzes.
Question 86 distributes equivalent paper variants across groups, with one per distinct start time as the working plan.
Question 88 replaced question 87’s peer marking proposal with TA grading after class.
Question 89 releases answers and explanations for each used variant after all groups finish the quiz.
Question 90 assigns response entry to TAs and automatic scoring by variant to the web interface.
Question 91 adds individual scores, aggregate, released answers and explanations, and revision suggestions by learning outcome.

### Grade records and thresholds · Questions 92–109

Question 92 limits the custom interface to lab and quiz assessment with grade export to Moodle.
Moodle holds the official gradebook.
Defer the learning outcome dashboard from question 91.
Question 93 revised after considering shutdown.
Keep all 18 lab and quiz marks in Moodle.
Question 94 retains [all lab attempt results](assessment/assessment.md#evidence-to-retain-after-shutdown) and submitted materials for the highest-scoring eligible complete attempt only.
Confirm archive ownership, access and institutional retention rules.
Question 95 sets the weighted lab minimum at 80% (24/30).
Question 96 makes the [weighted lab minimum](assessment/assessment.md#lab-weights) the only lab score requirement.
Question 97 sets the [quiz minimum](assessment/assessment.md#quiz-weights) at 50% across the best eight of nine quizzes (20/40).
Question 98 provisionally sets the overall pass mark at 60% in addition to all component minimums.
The official grading format remains open.
Question 99 lets students who meet every component minimum but fall short overall [choose one component for reassessment](assessment/assessment.md#reassessment-for-an-overall-shortfall), subject to university rules.
Question 100 keeps the higher passing component score when reassessing an overall shortfall.
Question 101 gives students choosing [quiz reassessment for an overall shortfall](assessment/assessment.md#extra-quiz-for-an-overall-shortfall) one additional cumulative five-question quiz and counts the best eight of ten.
Question 102 allows [resubmission of up to two labs](assessment/assessment.md#lab-resubmissions-for-an-overall-shortfall) of the student’s choice for an overall shortfall, retaining the best complete attempt per lab.
Question 104 reopens all nine labs for [students below 24/30](assessment/assessment.md#reassessment-below-the-lab-minimum) during a designated window.
Students choose which labs to improve under the original checks and scoring rules.
Question 105 adopts a [60-minute cumulative closed-book paper test](assessment/assessment.md#reassessment-below-the-quiz-minimum) for students below 20/40 on quizzes.
Scale 20 questions to 40 points and require at least 10 correct answers.
Question 106 awards full credit for a passing cumulative test.
The scaled score replaces the original quiz contribution without a cap at 20/40.
Question 107 keeps the higher of the original quiz contribution and the scaled cumulative test score if both fall below 20/40.
The quiz component remains failed.
Question 108 allows the [overall shortfall procedure](assessment/assessment.md#reassessment-for-an-overall-shortfall) in the same round once reassessment brings every component up to its minimum, subject to university rules.
Question 109 awards exactly one additional course point for at least 3/5 on the [extra quiz](assessment/assessment.md#extra-quiz-for-an-overall-shortfall) after a passing cumulative test.
A lower score leaves the contribution unchanged.

### Practical checks · Questions 110–115

Question 110 adopts a [staff question bank organized by milestone](assessment/assessment.md#choosing-a-question).
Ask about a completed step, falling back to a previous lab or returning later if needed.
Question 111 sets [two formative checks](assessment/assessment.md#frequency) per student, one in weeks 2–5 and one in weeks 6–9.
Question 112 publishes [exact spot-check questions](assessment/assessment.md#placement-in-lab-tasks) at the relevant checkpoints and keeps expected responses and TA hints in the instructor guide.
Question 113 puts the [group roster](assessment/assessment.md#spot-check-roster) in the assessment web interface with check status, observed milestone and optional follow-up notes, separate from grades.
Question 114 counts guided demonstrations as completed checks and flags them separately for follow-up when possible.
Question 115 makes [verbal feedback](assessment/assessment.md#giving-feedback) standard and allows an optional written practice suggestion visible to the student.
TAs can record a check without typing.

### Earlier observability practice · Questions 129–130

Question 129 introduces [hands-on OpenObserve use](delivery/evaluate-evidence.md#introducing-openobserve) in week 4 over an SSH tunnel after a week 1 demonstration and week 3 Compose logs.
Introduce request correlation in week 5 and reuse it in week 7.
Keep dashboard evaluation, traces and load evidence in week 9.
Question 130 adopts a [guided comparison](delivery/verify-release.md#locate-a-failed-connection-from-the-laptop) of VM and laptop requests with application logs before and after repair.
Use a successful request to check log visibility and inspect the published address to explain the failure.

### Investigation workload · Question 135

Question 135 sets [two or three required investigations](delivery/rehearsal.md#investigation-structure) for labs 2–9.
The proposed schedule groups existing work into two per lab except week 9, which has three.

### Database scope · Question 136

Question 136 keeps independent join authoring and repair outside the required scope.

### Lab attendance · Questions 144–153

Question 144 requires students to stay until the session ends or [ask the TA to verify completion on the assessment site](assessment/assessment.md#attendance-and-early-departure) before leaving early.
Include peer review and any scheduled formative check.
Guided checks count and missed checks receive priority at the next opportunity.
Question 145 requires all technical checks to pass and the report to be complete in one official attempt for early departure.
TAs may make an exception for infrastructure failures or checker outages without changing grades.
Question 146 lets students [arrange replacement reviews](delivery/collaboration.md#when-a-partner-is-absent-or-still-working) themselves when a partner is absent or still working.
Track approval received and approval given for the lab independently of the original pairing.
Question 147 adopts [automatic discovery and verification of approvals](assessment/assessment.md#automatic-peer-review-verification) across registered forks for each lab.
A student can supply a missed PR link for the same automated verification.
Question 148 requires fresh approval when the latest PR head differs from the approved revision outside the lab’s designated report paths.
Use the same file comparison as for deployment verification.
Question 149 keeps approval given complete for the reviewer when the author later changes the PR.
Only the author needs to obtain fresh approval for changes outside designated report paths.
Question 150 originally required a timestamped TA approval on the SET site, superseded by question 152.
Question 151 adopts [end-of-lab QR attendance](assessment/assessment.md#recording-lab-attendance) for labs 1–9.
Students on a break must return for the scan.
The TA manually marks students present in the university system when granting early departure.
Question 152 retains only **In progress** and **Ready to leave** on the SET roster.
Remove the approval button, timestamp and permission record.
Only the TA can grant permission.
Question 153 keeps attendance for university purposes only.
Absence adds no SET penalty, attendance threshold or make-up demonstration.
Existing deadlines, quiz scoring and formative follow-up still apply.

### Required participation · Questions 155–159

Question 155 requires [both practical checks](assessment/assessment.md#frequency) in addition to 24/30 for a lab pass.
Independent and guided demonstrations count equally.
Incorrect answers cost no points.
Offer [make-up opportunities](assessment/assessment.md#missed-practical-checks) for missed checks.
Attendance itself still carries no SET penalty.

The [current assessment rules](assessment/assessment.md#missed-practical-checks) replace the project arrangements in questions 156–157.
Offer pending checks at the next opportunity.
Any checks still outstanding go to formal reassessment, subject to university rules.
Question 158 adds [two student-visible, zero-weight items in Moodle](assessment/assessment.md#moodle-grade-export), one for each practical check period.
Keep detailed TA observations private and update the original period after a make-up.
Question 159 includes both practical check statuses in the weekly Moodle export alongside available lab and quiz scores.

### Practical check questions and requests · Questions 161–168

The [exercise checkpoint policy](assessment/assessment.md#exercise-checkpoints) supersedes the distinction in Question 161.
Each exercise ends with one checkpoint.
A TA may ask any published question there.
The TA chooses the question and guided demonstrations count.

Question 162 adopts a [request queue on the SET site](assessment/assessment.md#requesting-a-practical-check).
Show students their scheduled lab, checkpoints, published questions and personal request and completion status.
Show TAs the queue and scheduled students who have yet to request a check.
Students keep working while queued.
Question 163 lets students switch to another completed checkpoint without losing their queue position.
The TA can choose another completed checkpoint or ask the student to reproduce a relevant operation after finishing the lab.
Question 164 lets students cancel before a break and requires the TA to remove a request if the student is away when called.
In either case the student rejoins at the back on return.
The check stays pending without a point deduction.
Question 165 permits early requests within the same four-week period.
Serve scheduled and overdue requests first.
Early completion satisfies that period and an unserved early request leaves the original schedule intact.
Question 166 automatically [assigns one lab per student per period](assessment/assessment.md#frequency) using independent random draws balanced within each group.
Publish both assignments at course start and track actual completion separately.
Question 167 allows an overdue first-period check and a scheduled second-period check [during one visit](assessment/assessment.md#missed-practical-checks) in weeks 6–9.
Require two distinct demonstrations and record each completion separately.
Question 168 requires all practical checks due today or overdue for [early departure](assessment/assessment.md#attendance-and-early-departure).
Optional early requests do not block departure and pending checks can carry over at the scheduled end.

### TA workload · Questions 169–173

Question 169 authorized a week 7 paper simulation for one TA and 25 students.
Run `uv run python design/helpers/simulate_workload.py --plan PLAN-07` to reproduce the [TA workload study](studies/ta-workload/README.md) scenarios.
Moving six visits earlier cleared the required queue in the late rush scenario.
The arrival times, service durations and service order across different kinds of requests are assumptions for the pilot.

Question 170 allows [TA-initiated checks](assessment/assessment.md#ta-initiated-checks) when a TA notices a checkpoint during ordinary lab work.
The TA may record completion directly without requiring the student to join the queue first.
Question 171 keeps all student requests for practical checks on the SET site.
Students may raise a hand for technical help.
TAs may initiate an unqueued check when both queue sections are empty.
Question 172 gives TAs [discretion to balance help and practical checks](assessment/assessment.md#balancing-help-and-practical-checks).
Prioritize blocked students and revisit the queue regularly.
Question 173 keeps [practical checks running offline](assessment/assessment.md#offline-practical-checks) during a SET site outage.
TAs download the roster before class, record demonstrations manually and reconcile completions after recovery.

### Submission outages · Questions 174–178

Question 174 extends the [lab deadline for all affected students](assessment/assessment.md#submission-outages) when an assessment site outage prevents submission near the deadline.
The server receipt rule still applies.
Question 175 sets the revised deadline to the later of the original deadline and 24 hours after official submissions resume.
Question 176 originally covered any submission outage in the final 24 hours.
Question 177 supersedes that rule with [monitored continuous outage thresholds](assessment/assessment.md#submission-outages) for submissions and checker availability.
Question 178 revises the thresholds to 60 minutes before 22:00, 30 minutes from 22:00 and 15 minutes from 23:00.
Any confirmed submission outage from 23:55 through the 23:59 deadline qualifies regardless of duration.
This safeguard applies only to submissions.
Allow at least 24 hours after recovery.
