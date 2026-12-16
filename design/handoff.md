# SET design handoff · 16 December 2026

## Resume at question 151

The instructor answered through question 150 and stopped for a new session.
Question 151 has not been asked.
The instructor will clarify the appeal procedure separately.
Leave that question open until the instructor reports back.
Continue the interview one material decision at a time.
Explain tradeoffs, recommend an option, wait for the instructor’s choice and record it in the relevant design files.
The goal is a first-year spring course another instructor can teach with minimal consultation.

### Suggested next topic for question 151

Decide whether to record general lab attendance separately from [early departure permission](assessment.md#recording-early-departure).
TA approval establishes permission to leave early.
A missing approval does not distinguish an absent student from one who stayed until the end.
Quiz records cover sessions 2–10 and establish only quiz participation.
Discuss the purpose and TA workload before adding a register or consequences for absences.
After attendance, consider formalizing the [week 7 outcome inventory](#possible-follow-up-after-scope-review).

### Week 7 pilot

Review the [paper walkthrough and draft outcomes](database.md#week-7-paper-walkthrough) before expanding the inventory.
Pilot the proposed 45 and 55 minutes, including the report and simulated claim review.
The live pilot awaits a fully working Debugging Gym.
For the separate product session, start with [what SET needs from Debugging Gym](gym-requirements.md).
The instructor will discuss product requirements and build the full application separately.
The local Django reference in `external/team-OK-itpd/app/v2/debug_gym/` differs from the planned FastAPI application.

### Latest decisions

- Questions 144–150 set [attendance and early departure](assessment.md#attendance-and-early-departure) for labs 1–9.
  Students stay until the end or ask the TA to check the site and record permission.
  See [the decision log](#interview-decisions) for the review rules and infrastructure exception.
- Questions 141–143 produced the week 7 paper walkthrough, provisional outcomes and product discussion brief.
  No live trial has taken place.
- Questions 125–140 developed the [paired counting investigations](weeks.md#week-7-example-to-pilot), [scoring](assessment.md#week-7-counting-checks) and formative prompts.
  Labs 2–9 each have two or three investigations.
  Introduce [OpenObserve](observability.md#introducing-openobserve) hands-on in week 4.
- Questions 96–109 set [passing and reassessment rules](assessment.md#passing-criteria).
  All component minimums together yield 59/100, one point below the provisional course pass mark.
  Distinguish reassessment of a failed component from recovery of an overall shortfall.
- Questions 110–115 set [two formative checks](assessment.md#formative-practical-checks) per student.
  Publish the prompts inline and let TAs record completion without typing.
- Questions 116–124 define the [recording and defense pilot](final.md#recording-and-defense-pilot).
  For up to 50 students per TA, test a three-minute student video, a verified timestamped summary, a question prepared in advance and selective replay.
  The separate [continuous recording of each group’s live defenses](final.md#evidence-from-the-live-defense) requires university approval.

## Current state and editing workflow

Start with the [generated scope review](scope.md), [assessment design](assessment.md) and [question log](#interview-decisions).
The instructor chose breadth first.
The scope covers ten lectures and eleven three-hour sessions, including the project workshop in session 10 and defenses in session 11.
The 81-hour budget balances arithmetically.
Timings, marking procedures and the availability of the extra session still need validation.
The checker, web interface and deployment workflows are design decisions and proposals, not implementations delivered in this session.

- Run `git status --short` before editing.
  Preserve the existing index and unrelated local changes in `syllabus.md`, `meetings`, `lab-vms`, `TODO.md`, `external/` and `labs/`.
  At this handoff some design files have both staged and unstaged edits.
  Read the working tree, including the new untracked `design/gym-requirements.md`.
  Local external references may be absent in another checkout.
- Edit [scope.toml](scope.toml) for weekly records and [scope-intro.md](scope-intro.md) for the review introduction.
  Update the relevant handwritten notes alongside them.
  Regenerate [scope.md](scope.md) from the repository root with `python3 design/render_scope.py` using Python 3.11 or later.
  Keep the generated file with its inputs.
- Run `python3 design/render_scope.py --check` to validate references, prerequisites, scheduled minutes, the budget and output freshness.
  Use `.vscode/eslint/node_modules/.bin/eslint` on changed Markdown files when available.
  Check staged and unstaged changes separately.

## Reading order

1. [Course design](README.md), [eleven-session plan](weeks.md), [assessment](assessment.md) and [final](final.md).
2. [SWP evidence](swp-evidence.md) and the [December planning report](../meetings/meetings/14-12-26/report.md).
   Colleagues need a concrete inventory of problems, topics, depth, integrations, tradeoffs and estimated hours.
   The [November report](../meetings/meetings/30-11-26/report.md) explains earlier decisions.
3. [Draft syllabus](../syllabus.md) for rationale and candidate skills.
   Later interview decisions supersede conflicting draft choices.
   The topic notes linked from the course design contain the proposed labs, examples and assessment ideas.
4. The local `external/swp_26` describes 2026 assignments.
   The adjacent `external/swp-2026` contains a technology inventory for 47 teams.
   Neither establishes the 2027 rules or which skills students struggled with.
   Old linked wiki examples are in `external/inno-se-toolkit/se-toolkit-lab-8/wiki/`.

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
- Each of the nine graded labs has its own repository with a complete runnable Debugging Gym, pinned dependencies and visible patches.
  Reduce diagnostic guidance over time.
  Mix independent and chained failures.
  Default to two substantial investigations in labs 2–9, or three when shorter cases fit.
  Students fork each repo, protect main, discuss in pairs, open and approve PRs.
  Keep descriptions optional.
  No agent access is assumed.
- Ten lectures and eleven three-hour sessions, 250 students in ten groups, one TA per group.
  Each TA may cover up to two groups (50 students).
  Nine closed-book conceptual quizzes start labs 2–10.
  Typical prepared students should finish in class.
  Lab 0 is advance setup and lab 1 remains mainly setup.
  Three credits give 81 clock hours including 48 scheduled hours.
  The proposed independent budget is 20 hours for setup and catch-up, 4.5 for quiz review, 5 for the project and 3.5 reserve.
- Linux or macOS laptops, dual boot recommended for Windows users, WSL allowed.
  Provided Nix devShell supplies package managers.
  GitHub Actions builds and tests.
  Students deploy from their fork over SSH to individual NixOS staging VMs with 4 GB RAM and two CPUs.
  Staging uses HTTP through Caddy on the university network by IP and port with disposable credentials.
  VM artifacts are disposable after assessment.
  SET has no production environment.
- FastAPI modular monolith, cookie sessions, PostgreSQL, Docker Compose and OpenObserve.
  Staff provide instrumentation, tests, patches and configuration.
  Required work does not involve executing peers' submissions.
  The product should support a course under 300 students.
  Execution isolation and workload assumptions remain open.
- Labs 30%, quizzes 40%, final 30%.
  Passing requires overall and component minimums.
  The lab floor is 80% across weighted labs with no individual lab minimum.
  The quiz floor is 50% across the best eight quizzes.
  Unlimited checker retries before the deadline.
  Prioritize deployed state and configuration.
  Peer review history and CI activity are secondary.
  VM checks cannot certify individual reasoning or local tool operation.
- Each student designs a bug in Debugging Gym itself, records a reproducible investigation crossing an architectural boundary and answers a changed scenario in an individual defense.
  No peer solution required.
  The student must use evidence from both sides.
  Counting commands invites gaming.
- Course staff maintain product ADRs with the application and course decisions here.
  See [decision records](decisions/README.md).
  Students see a requirements lifecycle example.
  They do not maintain requirements or architecture documentation.

## Possible follow-up after scope review

1. Model outcomes, activities, checks and weeks with stable IDs.
   Capture the SWP problem, observable action, Bloom level, allowed help, depth limit, prerequisites, lecture decision, lab evidence, assessment and pass criterion.
   Mark proposed content explicitly.
2. Pilot [week 7](weeks.md#week-7-example-to-pilot) using the count discrepancy, [database practice](database.md) and [quality claim](quality.md#proposed-patch-review-exercise).
   A single investigation can support several outcomes.
   Store time on the shared activity and count it once.
   Separate student time from TA time and distinguish evidence of execution from evidence of judgment.
3. Generate a problem and outcome inventory, weekly instructor view and assessment coverage view.
   Keep source and deterministic Markdown in version control.
   Check duplicate IDs, missing references, uncovered outcomes, prerequisites, time totals and stale generated output.
   Follow repository Markdown conventions.
   Keep handwritten rationale separate from generated files.
4. Expand only after reviewing the pilot.
   Reconcile broad topic lists with the finite schedule.
   Identify any practical claim assessed solely by a conceptual quiz.
   Pilot timings with a first-year student and ask a second instructor to teach or grade from the material.

## Open decisions with consequences

- The instructor will clarify the university appeal procedure, deadlines and [live recording retention and deletion](final.md#evidence-from-the-live-defense).
- Confirm institutional pass and reassessment rules.
  Confirm whether SET is pass/fail or awards a grade and whether the provisional 60% overall minimum applies.
- How much time can TAs spend observing practical work?
  Pilot the time needed for two formative checks per student and clustered early departure requests.
  Test GitHub review discovery with replacements, a report-only update and a later source change.
  Pilot the defense schedule, the three-minute demonstration and the estimated two minutes of marking per submission.
- Confirm weekly ordering.
  Lab activation scripts, submodules, advanced Git recovery and the exact wiki delivery method are conditional ideas.

## Interview decisions

### Labs and deployment · Questions 46–58

Question 46 chose a broad scope review before a detailed pilot.
Question 47 established manual deployment in week 4 and a student-run command every week thereafter.
Question 53 brought the first scripted deployment forward to week 2.
Question 48 assigned routine cleanup to the deployment script.
Stop the previous project on switch and retain its data until assessment is confirmed.
See the [proposed recovery cases](lab-lifecycle.md#repeatable-staging-deployment-proposal).
Week 3 proposes targeted service recovery with a forced-stop demonstration.
Question 49 established that students choose the operation and target independently with syntax lookup allowed.
Guided tasks include runnable commands inline.
Question 50 established that guidance fades both within and across labs.
Guide new operations even in later weeks and keep routine setup explicit.
Question 51 adopted troubleshooting at likely failure points, optional progressive hints, peer and TA help and a complete repair sequence available during the lab.
See [help at the point of failure](reference.md#help-at-the-point-of-failure).
Question 52 assigned technical credit to verified behavior and configuration.
TA spot checks are formative.
Question 54 confirmed both student deployments in week 2 on a basic VM.
Students clone their own fork and run the commands.
Question 55 confirmed public lab forks and [HTTPS checkout on staging](integration.md#getting-the-script-onto-a-basic-vm) without GitHub credentials.
Students have one week for each graded lab, until the next session.
Question 56 requires [short reports](assessment.md#required-lab-reports) with automatic completeness checks and occasional TA feedback.
Question 57 allocates 90% of each graded lab to technical results and 10% to report completeness.
Question 58 requires both passing local readiness results and GitHub workflow checks for full week 1 technical credit.
The nine graded labs close by session 10.
### Project and defense · Questions 59–71

Question 59 confirmed an individual recorded demo assessed in advance by the TA and a short live defense.
No paired activity is scheduled during defenses.
A student who asks a partner to try solving the exercise must mention that request in the submission.
Question 60 sets the recording deadline 48 hours before the group's defense session.
Question 61 adopted the [project workshop and defense schedule](final.md#project-workshop-and-defense-schedule).
Use session 10 for the quiz, consultations and implementation, then reserve session 11 for 25 six-minute slots plus 30 minutes of buffer.
Confirm timetable and staffing availability separately.
Question 62 requires an individual TA consultation during session 10.
Students may start immediately and decide how to act on feedback.
Question 63 requires an asynchronous written consultation before project submission if the workshop consultation is missed.
Question 64 allows reversing the introduced change for full repair credit with an explanation and verification of the trigger and comparison case.
Question 65 established a dedicated [final project repository](final.md#starting-repository) with a common tested revision published by week 6.
Question 66 allows a local or staging demonstration under the same rubric.
Question 67 requires two Git commits from the shared baseline, one introducing the defect and the next repairing it.
Question 68 assigns the recording and repository link to Moodle and technical documentation to GitHub.
Question 69 adopted the [10-point rubric](final.md#final-grading-rubric) with whole points for design (2), investigation (3), explanation (2), repair (1) and defense (2).
Question 70 requires 5/10 overall, 2/3 for investigation and 1/2 for defense to pass the final.
Question 71 adopted [targeted final reassessment](final.md#targeted-reassessment) subject to university rules.
### Checker and lab weights · Questions 72–79

Question 72 keeps the highest total from one completed lab attempt, including the report.
Question 73 weights investigations and awards partial credit for individual observable requirements.
Question 74 publishes all graded checks, source, cases, expected results and scoring rules.
Official runs use a course-controlled copy and keep infrastructure, credentials and grades private.
Question 75 chose a [web interface](assessment.md#lab-submission-web-interface) for official lab checks and feedback.
Question 76 makes the server receipt time decisive for deadline eligibility and pins the submitted commit at request time.
Question 77 requires the running revision to match the submitted commit and reports mismatches.
Question 78 allows different revisions when all differences are confined to designated report paths.
Question 79 gives lab 1 a 2% course weight and each of labs 2–9 a 3.5% weight.
### Quiz design · Questions 80–91

Question 80 counts the best eight of nine quiz percentages at 5% each, with missed quizzes entered as zero.
Question 81 sets five one-point questions per 15-minute quiz.
Question 82 specifies four options and exactly one correct answer per question.
Question 83 assigns all five questions to week 1 in session 2, then four to the previous week and one to an earlier week in sessions 3–10.
Question 84 provides outcomes, wiki links and explained practice questions while keeping the graded question bank private.
Question 85 requires paper quizzes without electronic devices.
Question 86 distributes equivalent paper variants across groups, with one per distinct start time as the working plan.
Question 88 replaced question 87’s peer marking proposal with TA grading after class.
Question 89 releases answers and explanations for each used variant after all groups finish the quiz.
Question 90 assigns response entry to TAs and automatic scoring by variant to the web interface.
Question 91 adds individual scores, aggregate, released answers and explanations, and revision suggestions by learning outcome.
### Grade records and thresholds · Questions 92–109

Question 92 limits the custom interface to lab and quiz assessment with grade export to Moodle.
Moodle holds the official gradebook and final submissions.
Defer the learning outcome dashboard from question 91.
Question 93 revised after considering shutdown.
Keep all 18 lab and quiz marks in Moodle.
Question 94 retains [all lab attempt results](assessment.md#evidence-to-retain-after-shutdown) and submitted materials for the highest-scoring eligible complete attempt only.
Confirm archive ownership, access and institutional retention rules.
Question 95 sets the weighted lab minimum at 80% (24/30).
Question 96 makes the [weighted lab minimum](assessment.md#lab-weights) the only lab score requirement.
Question 97 sets the [quiz minimum](assessment.md#quiz-weights) at 50% across the best eight of nine quizzes (20/40).
Question 98 provisionally sets the overall pass mark at 60% in addition to all component minimums.
The official grading format remains open.
Question 99 lets students who meet every component minimum but fall short overall [choose one component for reassessment](assessment.md#reassessment-for-an-overall-shortfall), subject to university rules.
Question 100 keeps the higher passing component score when reassessing an overall shortfall.
Question 101 gives students choosing [quiz reassessment for an overall shortfall](assessment.md#extra-quiz-for-an-overall-shortfall) one additional cumulative five-question quiz and counts the best eight of ten.
Question 102 allows [resubmission of up to two labs](assessment.md#lab-resubmissions-for-an-overall-shortfall) of the student’s choice for an overall shortfall, retaining the best complete attempt per lab.
Question 103 lets students [improving a passing final](final.md#improving-a-passing-final) repeat only the defense with a new scenario or revise the recording and defend again.
Question 104 reopens all nine labs for [students below 24/30](assessment.md#reassessment-below-the-lab-minimum) during a designated window.
Students choose which labs to improve under the original checks and scoring rules.
Question 105 adopts a [60-minute cumulative closed-book paper test](assessment.md#reassessment-below-the-quiz-minimum) for students below 20/40 on quizzes.
Scale 20 questions to 40 points and require at least 10 correct answers.
Question 106 awards full credit for a passing cumulative test.
The scaled score replaces the original quiz contribution without a cap at 20/40.
Question 107 keeps the higher of the original quiz contribution and the scaled cumulative test score if both fall below 20/40.
The quiz component remains failed.
Question 108 allows the [overall shortfall procedure](assessment.md#reassessment-for-an-overall-shortfall) in the same round once reassessment brings every component up to its minimum, subject to university rules.
Question 109 awards exactly one additional course point for at least 3/5 on the [extra quiz](assessment.md#extra-quiz-for-an-overall-shortfall) after a passing cumulative test.
A lower score leaves the contribution unchanged.

### Practical checks · Questions 110–115

Question 110 adopts a [staff question bank organized by milestone](assessment.md#choosing-a-question).
Ask about a completed step, falling back to a previous lab or returning later if needed.
Question 111 sets [two formative checks](assessment.md#frequency) per student, one in weeks 2–5 and one in weeks 6–9.
Question 112 publishes [exact spot-check questions](assessment.md#placement-in-lab-tasks) at the relevant checkpoints and keeps expected responses and TA hints in the instructor guide.
Question 113 puts the [group roster](assessment.md#spot-check-roster) in the assessment web interface with check status, observed milestone and optional follow-up notes, separate from grades.
Question 114 counts guided demonstrations as completed checks and flags them separately for follow-up when possible.
Question 115 makes [verbal feedback](assessment.md#giving-feedback) standard and allows an optional written practice suggestion visible to the student.
TAs can record a check without typing.

### Final recording and defense · Questions 116–124

Question 116 originally set a five-minute maximum, revised for the pilot in question 119.
Question 117 permits cutting or speeding up waiting time while keeping relevant actions, evidence and state changes visible and readable.
Question 118 uses a [structured summary](final.md#investigation-summary) in the existing GitHub documentation and a TA question prepared while grading in advance.
Question 119 adopts a [three-minute recording pilot](final.md#recording-and-defense-pilot) with a TA-verified timestamped summary and selective replay.
Test recall after two days and compare with full replay.
Question 120 provides [reusable templates](final.md#reusable-question-templates) and an [optional AI drafting prompt](final.md#optional-ai-drafting-prompt), subject to university data rules.
The TA verifies and selects the question and grades the response.
Question 121 allows full credit after a neutral reminder and caps the defense at 1/2 after a [diagnostic hint](final.md#prompting-during-the-defense).
Question 122 leaves [grading judgment](final.md#ta-judgment-and-feedback) with the TA using the rubric and examples.
Require a brief written justification for a failing final and allow optional consultation with another TA.
Question 123 releases [confirmed final assessment results](final.md#releasing-results) in Moodle after each group’s defense session.
Question 124 adopts [one continuous private screen and audio recording](final.md#evidence-from-the-live-defense) per group’s defense session as standard, subject to university approval.

### Week 7 pilot · Questions 125–128

Question 125 pairs the two counting investigations in a pilot originally estimated at 55 minutes and expanded in question 135.
Follow the student from the initial count of four through the intermediate count of three to the correct count of two.
Review checker results and TA feedback at both repairs.
Question 126 gives students the reported count of four and the distinct-students-per-exercise requirement.
Students derive the expected count from stored submissions before applying a repair.
Question 127 starts with a visual count in pgAdmin, followed by a supplied SQL query that students adapt to filter by exercise.
Time both steps within the first investigation.
Question 128 uses the HTTP request and application log to narrow down the first fault, then source inspection to confirm its cause.
Provide progressive hints for request inspection, log lookup and source navigation.

### Earlier observability practice · Questions 129–130

Question 129 introduces [hands-on OpenObserve use](observability.md#introducing-openobserve) in week 4 over an SSH tunnel after a week 1 demonstration and week 3 Compose logs.
Introduce request correlation in week 5 and reuse it in week 7.
Keep dashboard evaluation, traces and load evidence in week 9.
Question 130 adopts a [guided comparison](networking.md#example-investigation) of VM and laptop requests with application logs before and after repair.
Use a successful request to check log visibility and inspect the published address to explain the failure.

### Week 7 verification · Questions 131–134

Question 131 requires both a supplied repository integration test and a fresh OpenObserve event for the patched staging request.
The repository returns the three expected submissions while the dashboard still shows three students.
Question 132 requires a brief report before the second investigation.
Record both counts, explain the passing test, propose a cause and predict what the next check would show.
Question 133 compares row and distinct student counts in SQL, then uses the local debugger to confirm how the service computes the result before applying the second patch.
Question 134 combines regression and integration tests with [dashboard verification before and after a repeat submission](weeks.md#verify-the-second-repair).
Confirm the extra attempt was stored and provide a repeatable fixture reset.

### Investigation workload · Question 135

Question 135 sets [two or three required investigations](weeks.md#investigation-structure) for labs 2–9.
The proposed schedule groups existing work into two per lab except week 9, which has three.
Week 7 folds the claim review into the second repair and makes the history join optional.

### Database scope · Question 136

Question 136 includes a [supplied join](weeks.md#inspect-the-submissions) in the first investigation.
Students match submissions to names and count by student ID.
Independent join authoring and repair remain outside the required scope.

### Week 7 grading · Questions 137–138

Question 137 uses [published API cases](assessment.md#week-7-counting-checks) for filtering, distinct students and their interaction.
Award independent credit for each isolated behavior.
Keep implementation tests as investigation tools.
Question 138 assigns 40 points to filtering, 40 to distinct counting and 10 to their interaction.
A complete report adds 10 points to the same attempt.

### Week 7 formative checks · Questions 139–140

Question 139 combines a demonstration of the first repair with an explanation of the remaining discrepancy.
The [TA guide](assessment.md#verify-the-first-repair) accepts a supported hypothesis before debugger confirmation.
Question 140 asks students to [demonstrate that another attempt was stored](assessment.md#verify-the-second-repair) while the displayed student count stayed unchanged.
Place the prompt before the fixture reset.

### Walkthrough and outcomes · Question 141

Question 141 takes the student walkthrough first, then revises the design and drafts the week 7 outcomes.
The paper walkthrough is complete.
Student timings remain unverified.

### Debugging Gym readiness · Question 142

Question 142 requires a fully working Debugging Gym before the [live pilot](database.md#week-7-live-pilot-prerequisites).
The instructor will discuss requirements separately and then build the product.
Verify the working revision before introducing the teaching faults in the week 7 lab copy.

### Product discussion · Question 143

Question 143 collects [course-driven requirements](gym-requirements.md) for the separate product session.
Distinguish working product behavior from the lab faults, course infrastructure and assessment procedures.

### Lab attendance · Questions 144–150

Question 144 requires students to stay until the session ends or [ask the TA to verify completion on the assessment site](assessment.md#attendance-and-early-departure) before leaving early.
Include peer review and any scheduled formative check.
Guided checks count and missed checks receive priority at the next opportunity.
Question 145 requires all technical checks to pass and the report to be complete in one official attempt for early departure.
TAs may make an exception for infrastructure failures or checker outages without changing grades.
Question 146 lets students [arrange replacement reviews](collaboration.md#when-a-partner-is-absent-or-still-working) themselves when a partner is absent or still working.
Track approval received and approval given for the lab independently of the original pairing.
Question 147 adopts [automatic discovery and verification of approvals](assessment.md#automatic-peer-review-verification) across registered forks for each lab.
A student can supply a missed PR link for the same automated verification.
Question 148 requires fresh approval when the latest PR head differs from the approved revision outside the lab’s designated report paths.
Use the same file comparison as for deployment verification.
Question 149 keeps approval given complete for the reviewer when the author later changes the PR.
Only the author needs to obtain fresh approval for changes outside designated report paths.
Question 150 requires the TA to select [Allow early departure](assessment.md#recording-early-departure) on the assessment site.
Record the approving TA and timestamp for that student and session.
Meeting the requirements alone does not grant permission.
