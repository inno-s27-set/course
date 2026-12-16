# SET design handoff · 16 December 2026

## Resume at question 96

The instructor answered through question 95 and paused after seeing question 96.
**Question 96 is unanswered.**
Continue the interview one material decision at a time.
Explain tradeoffs, recommend an option, wait for the instructor’s choice and record it in the relevant design files.
The goal is a first-year spring course another instructor can teach with minimal consultation.

### Should every lab have an individual minimum?

Question 95 set the [weighted lab minimum](assessment.md#lab-weights) at 80% (24/30 course points).
Keep that minimum in all three options.

- **A.**
  Use only the weighted aggregate.
- **B.**
  Also require at least 50% on every lab.
- **C.**
  Also require at least 50% on eight of the nine labs.

The previous recommendation was A, to allow flexibility for absences and avoid additional reassessment work.
The tradeoff is that full marks on seven regular labs earn 24.5/30, enough to skip setup and one regular lab.
Missing two regular labs leaves at most 23/30 even with full setup credit.
These are examples under A, not an agreed absence policy.

After question 96, consider the quiz minimum and overall pass rules.
The proposed quiz floor is 50% (20/40 across the best eight quizzes).
The agreed lab and final floors plus that proposed quiz floor yield 24 + 20 + 15 = 59/100.
The 60% overall example is illustrative.
Check institutional rules before treating it as binding.
See [passing criteria](assessment.md#passing-criteria) and [final minimums](final.md#passing-the-final).

## Current state and editing workflow

Start with the [generated scope review](scope.md), [assessment design](assessment.md) and [question log](#interview-decisions).
The instructor chose breadth first.
The scope covers ten lectures and eleven three-hour sessions, including the project workshop in session 10 and defenses in session 11.
The 81-hour budget balances arithmetically.
Timings, marking procedures and the availability of the extra session still need validation.
The checker, web interface and deployment workflows are design decisions and proposals, not implementations delivered in this session.

- Run `git status --short` before editing.
  At handoff the design changes were staged except this untracked handoff.
  Preserve the existing index and unrelated local changes in `syllabus.md`, `meetings`, `lab-vms`, `TODO.md`, `external/` and `labs/`.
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
  Estimate learner time first, with three or four investigations as a starting point.
  Students fork each repo, protect main, discuss in pairs, open and approve PRs.
  Keep descriptions optional.
  No agent access is assumed.
- Ten lectures and eleven three-hour sessions, 250 students in ten groups, one TA per group.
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
  The lab floor is 80% and the quiz floor remains provisional.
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

- Confirm institutional pass and reassessment rules.
  The proposed 50% quiz floor remains open, with 60% overall used as an example.
- How much time can TAs spend observing practical work?
  Short spot checks are proposed as formative.
  The proposed defense schedule and recording length need a pilot.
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
### Grade records and thresholds · Questions 92–95

Question 92 limits the custom interface to lab and quiz assessment with grade export to Moodle.
Moodle holds the official gradebook and final submissions.
Defer the learning outcome dashboard from question 91.
Question 93 revised after considering shutdown.
Keep all 18 lab and quiz marks in Moodle.
Question 94 retains [all lab attempt results](assessment.md#evidence-to-retain-after-shutdown) and submitted materials for the highest-scoring eligible complete attempt only.
Confirm archive ownership, access and institutional retention rules.
Question 95 sets the weighted lab minimum at 80% (24/30).
