# SET course design

Start with the [eleven-session scope review](scope.md) for problems, depth limits, evidence and time estimates.
The [teaching plan](weeks.md) gives the proposed sequence and pilot procedures.

Edit [weekly data](scope.toml) and the [review introduction](scope-intro.md), then run `python3 design/render_scope.py` from the repository root with Python 3.11 or later.
The same command generates the [week 7 inventory, instructor guide and assessment coverage](week7.md) from the [pilot data](week7.toml) and weekly schedule.
Give each outcome, activity and check a unique ID.
List prerequisite outcomes first and reference outcome IDs from the activities and checks.
Enter minutes once per activity, even when several outcomes share it.
Commit both generated documents alongside their inputs.
Use `python3 design/render_scope.py --check` to detect stale output.

The agreed structure follows the system across weeks, uses problems to drive labs and teaches tool fundamentals and tradeoffs in lectures.
The [syllabus](../syllabus.md) lists candidate skills and project choices.
Inclusion there does not yet imply a graded outcome.

## Review exit competencies

Open the generated [competency catalogue](competencies.html) locally in a browser.
The file works offline with no server or database installation.
Choose **Week 7**, filter evidence by **Result**, follow `api-count` to `W7-03` and follow `debug-demo` to see what an observer could establish.
Links open the destination week and clear filters.
Use **Evidence gaps** to compare individual targets with the minimum performance guaranteed by [passing rules](assessment.md#passing-criteria) and the [final rubric](final.md#final-grading-rubric).

Run these commands from the repository root with Python 3.11 or later.

```sh
python3 -B design/render_competencies.py
python3 -B design/render_competencies.py --check
python3 -B design/test_competencies.py
```

Commit the regenerated HTML with its inputs.
The generator builds an in-memory SQLite database, prints coverage by outcome and checks the saved page for drift with `--check`.
The [template](review.html.in) contains the offline controls and course-wide grading explanation.

- Keep the stable problem keys in [scope.toml](scope.toml) and [competencies.toml](competencies.toml) aligned.
  Each problem supplies a summary outcome through its level, candidate performance, depth limit and scheduled tasks.
  Add a professional task, reason, [2026 assignment reference](swp-evidence.md) or explicit assumption, and a concrete counterexample to full proficiency.
  The routine profile sets the intended autonomy and permitted aids unless the problem has its own profile.
  Practice can include more help.
- Edit detailed actions, prerequisites, checkpoints and evidence limits in [week7.toml](week7.toml).
  Classify each check in the competency file by agreement and evidence type.
  The pilot inherits the counting problem’s prerequisites at entry.
  Use `extra_competencies` for other skills practised by the same outcome, including skills developed further in later sessions.
  These links do not impose prerequisites.
- Put prerequisites before dependents in both schedules.
  A cycle always contains a self-reference or forward edge, so the ordering check rejects cycles as well as unknown prerequisites.
  Fix the reported ID or reorder the schedule and rerun.
  The existing pilot validator also checks timing, coverage and checkpoint references.
  SQLite enforces unique links and valid endpoints.
- Read activity totals from the activity records, never by summing outcome rows.
  Week 7 replaces both coarse investigations with ten steps totaling 100 minutes.
  The shared prediction and deployment each appear once in the budget.
  Outside the pilot, activities describe the whole session including setup or transitions.
- Review the period prompts and final criteria against the assessment documents whenever rules change.
  A sampled checkpoint can satisfy a participation requirement even with help.
  Only agreed required minima count toward guaranteed proficiency in the coverage query.
  Both current minima cover part of their target.
  The gap explanations are instructor judgments, not automatic deductions from scores.
  Revisit them, the template and regression expectations if a rule changes.

## Purpose and handoff

Prepare first-year students to work on a customer product in a summer Software Project team without routine technical guidance.
Students should be able to take responsibility for changes, including agent-generated changes, and explain what evidence supports their quality claims.

See [what SET needs from Debugging Gym](gym-requirements.md) for the product discussion.
SET uses individual Debugging Gym instances.
Running another student's exercise submission is optional.
The product design should also support a shared course of fewer than 300 students.
See [operating scenarios](security.md#two-operating-scenarios) for the implications.

The handoff succeeds when another instructor can select the intended starting state, teach the relevant concepts, run and reset the exercise, and grade an unfamiliar submission consistently with the course author.
The instructor should know what help is allowed and which details students can look up.

## Working agreement on individual proficiency

Every student should be able to perform routine operations and investigate common problems in a familiar system, whatever their eventual SWP role.
Complex work may be divided among specialists.
For each outcome, specify which decisions the student must make, what references they may use and when they may ask for help.
For command-line tasks, students independently choose the operation and target and may consult the wiki for syntax.
[Guided steps](reference.md#commands-in-lab-guides) include the commands inline.
Syntax recall is outside the assessed scope.

Use OpenObserve for observability in SET.
Exclude OpenPanel from SET.
SWP may introduce both tools in 2027, but that change is unconfirmed.
Course staff implement instrumentation.
Students use logs and dashboards and encounter alerting conceptually.

## Engineering decisions and tradeoffs

For each major decision taught in SET, students should be able to do three things.

| Outcome | Revised Bloom level | Evidence |
| --- | --- | --- |
| A. Explain the problem the chosen approach addresses. | Understand | Connect a project need to a capability of the approach. |
| B. Explain why Debugging Gym uses it and identify a downside. | Understand | Relate a benefit and a cost to actual project constraints. |
| C. Compare the chosen approach with a supplied alternative using given criteria. | Analyze | Use the same criteria for both options and trace a difference in consequences to the design choice that causes it. |

SET does not require students to recommend a solution for a new project, discover alternatives independently or define evaluation criteria.
An instructor supplies the alternatives, relevant facts and criteria.
Include a decision in the assessed set only when students can practice reasoning about its consequences.

### Teaching example — Where should a development instance run?

Assume a student has a capable laptop and a single 4 GB, two-CPU university VM hosting a customer demo.
Compare local development with a second instance on that VM.
Use two criteria, resource contention during a demo and ability to continue editing and testing during a university network outage.

- Lecture — Draw the two placements, including where the checkout and database live.
  Explain which processes share CPU and memory and which connections each workflow needs.
  Explain why the draft syllabus favors the laptop and what setup work this adds.
- Lab — Identify where a command runs, which database it uses and which host serves the demo.
  Give students a second diagram with development on the VM.
  Ask them to mark shared resources and predict what remains usable if the laptop loses its connection to the VM.
- Written quiz — Both installations already have all dependencies and a separate development database.
  The laptop loses its route to the VM while the demo remains reachable by customers.
  A test is already running on the VM alongside the demo.
  Which conclusion follows from the diagrams?
  1. The test must stop when the laptop loses its connection.
  2. The test can still compete with the demo for CPU time.
  3. Separate databases guarantee separate CPU capacity.
  4. The fully local test suite must wait for the VM connection to recover.
- Marking — Select 2.
  Both processes use the same VM CPU.
  Option 1 confuses losing access with stopping a remote process.
  Option 3 confuses data isolation with resource isolation.
  Option 4 assumes a remote dependency for a fully local test.
  This item checks recognition of consequences under supplied criteria.
  Use the lab explanation to practice articulating the causal connection.

## Delivery constraints

Each of the ten groups of 25 students has one TA.
A TA may cover up to two groups (50 students) in separate sessions.
Students develop on Linux or macOS laptops and use GitHub Actions for integration builds and tests.
Each student receives a NixOS staging VM with 4 GB RAM and two CPUs.
SET has no production environment.
See [environment responsibilities and VM cleanup](lab-lifecycle.md#environment-responsibilities).
Pilot the actual service mix and checker together on that VM size.

Each of the first ten weeks includes a 90-minute lecture and a 180-minute lab.
Session 10 includes the project workshop.
Session 11 reserves three hours per group for individual defenses, subject to timetable and staffing confirmation.
Weeks 2–10 begin the lab with a quiz.
[Lab 0](weeks.md#lab-0-and-the-first-meeting) gives students a head start on setup.
Most of the first scheduled lab is reserved for completing setup and resolving problems.
Lab 0 shares the week 1 independent work allocation.
A tutorial after the lecture is optional in the design and has no time allocation yet.

The approved three credits provide 108 academic hours, or 81 clock hours at 45 minutes each.
The following allocation is a proposal to pilot.
All quizzes and the proposed final defense fit inside the scheduled labs by design.

| Student activity | Allocation | Total clock hours |
| --- | --- | ---: |
| Lectures | 10 × 90 min | 15 |
| Labs including quizzes and defense | 11 × 180 min | 33 |
| Lab 0, catch-up and extra practice | Up to 2 hours per week | 20 |
| Review for quizzes | 9 × 30 min | 4.5 |
| Design, test and record the final exercise | 5 hours | 5 |
| Unallocated time | | 3.5 |
| Total | | 81 |

Design each lab for a typical prepared student to finish in class.
The two clock hours per week are an allowance for preparation, delays or additional practice.
Use the reserve for overruns or tutorials.
Use the workshop for implementation and pilot the remaining independent work with a first-year student.

## Roles of teaching materials

- Lectures explain concepts, connections, engineering decisions and tradeoffs.
- The wiki supplies precise terms, deeper explanations, procedures and troubleshooting help.
- Labs give students a problem that requires them to apply what they learned.
- Closed-book quizzes check understanding of concepts and consequences encountered in lectures and labs.

## Assessment design

- Lab work allows AI assistance while students remain responsible for doing the work.
  Define permitted examples for labs and the separate rules for the final.
  Plan on students having no coding agent access.
  Every activity and assessment must work without one.
  Use a [supplied patch and claim](quality.md#proposed-patch-review-exercise) to practice verification.
  Operating a coding agent is outside the assessed scope.
- [Lab grades](assessment.md#evidence-for-each-component) allocate 90% to technical results and 10% to report completeness.
  Each student submits a [required mini-report](assessment.md#required-lab-reports) checked automatically for completeness.
  TAs sample reports and provide feedback without scoring the answers.
  Assess individual reasoning through quizzes and the final.
- The [assessment interface](assessment.md#assessment-systems) handles labs and quizzes and exports grades to Moodle.
  Moodle holds the official gradebook and final project submissions.
- Students request official lab checks and view results through the [submission web interface](assessment.md#lab-submission-web-interface).
  Define each check as an observable behavior under stated conditions.
  A pass establishes that behavior on the VM, leaving the student's diagnostic reasoning to be checked separately.
- Give closed-book conceptual quizzes on paper at the start of labs 2–10, without electronic devices.
  Provide four options and exactly one correct answer per question.
  Allow 15 minutes for five questions worth one point each.
  Supply any commands, configuration excerpts or interface details needed to reason about the question.
  Avoid testing recall of syntax, menu positions or incidental wiki details.
  For each item, provide the instructor with the correct answer, reasoning and the misconception behind each distractor.
  The first quiz covers week 1 exclusively.
  Each later [quiz](assessment.md#quiz-weights) has four questions about the previous week and one revisiting an earlier week.
  Provide [quiz preparation materials](assessment.md#quiz-preparation) with outcomes, wiki links and explained practice questions.
  Practice each assessed lecture decision in its corresponding lab.
  Use changed inputs, logs or diagrams in quiz questions.
  Week 10 has no subsequent quiz, so reserve it for integration or check new outcomes separately.
- For the final, each student introduces a defect into Debugging Gym itself, records a diagnostic demonstration and answers an individual defense question.
  Students may invite a partner to try the exercise and must mention any such request in the submission.
  See the [draft assessment brief](final.md).

## Sandbox and sources of truth

Students may rely on supplied materials unless the exercise explicitly identifies a fault or an area under investigation.
Course staff supply and maintain the requirements and architecture documentation as the authoritative account of intended behavior.
A lab can announce a faulty submission count without revealing which component causes it.
If tests or patches are themselves under investigation, say so in the brief.
Verification remains useful even with a trusted patch because students must establish what changed in their running instance.

See [architecture outcomes and quiz examples](architecture.md) for the scope of documentation use and conflict recognition.

## Software quality

Students interpret examples of quality requirements, run provided tests and judge whether the evidence supports a claim.
Course staff supply both requirements and tests.
See [quality outcomes A–H and proposed assessment](quality.md).

## Lab conditions and prior knowledge

Students clone a lab repository containing all repair patches from the start.
The [task guide](reference.md#help-at-the-point-of-failure) makes the full sequence of commands, patches and checks available during the lab.
Earlier groups can share solutions with later groups.
Plan for students to know the intended fix before they begin.
A working system demonstrates the result of a repair.
It cannot establish how a student arrived at the diagnosis.

Students have studied C and pointers, then object-oriented programming in Java.
They have run Java programs and submitted assignments of up to about 1,000 lines.
Do not assume prior experience with Python, web frameworks or a multi-service debugger.

Provisional target for a short, readable code path in a familiar component — locate the responsible service, explain its purpose, trace execution, identify the faulty expression and explain the supplied correction.
Independent implementation is outside this proposed minimum.
Pilot a short Python reading and debugging exercise before setting the expected pace.

## Proposed progression with visible patches

Initially model how to predict behavior, inspect a running system and verify a repair.
Later supply the symptom and the same tools, leaving students to choose the next inspection and explain its purpose.
Keep a reproducible starting state so students can rerun the failing case after applying a patch.

Ask students to explain the behavior they expect the patch to change.
For practice, ask them to find an input that distinguishes the original and patched behavior and another where both should agree.
For individual assessment, vary the evidence and ask each student to make and justify a prediction before checking it.
Interpreting supplied evidence and independently choosing where to collect evidence require different checks.

## Planning record

- [30 November](../meetings/meetings/30-11-26/report.md#6-decisions) — Keep a manual route through labs, allow editor choice, teach basic diagnosis, and check both the result and individual understanding.
- [14 December](../meetings/meetings/14-12-26/report.md#6-decisions) — Use observable skills, explain decisions and integrations, and avoid requiring a full project build.
  Inventory candidate problems, depth, tradeoffs and time before cutting scope.
- Current proposal — Use Debugging Gym as the common system with guided investigations and reproducible fixes.
  Confirm which course uses the supplied project and whether students also face unfamiliar systems.
  Distinguish the editor supported by the product from the editor students use to work on the product.
  Exercise isolation remains an open architecture decision.

## Candidate outcome record

For each problem, record the SWP consequence, prerequisite skills, observable individual performance, permitted aids, Bloom level, lecture concept and depth limit, alternatives and decision criteria, lab starting state, guided practice, assessment variant, pass criteria, and estimated student and grading time.
Keep time spent on shared tasks separate to avoid counting it once per outcome.

### Trial case — Incorrect count on a teacher's screen

Suppose two students submitted work, one of them twice.
A teacher sees three on a card labeled “Students who submitted”.
Give the student the counting rule, a known set of submissions and a way to reproduce the display.

- Lecture — Distinguish an expected value from an observed one.
  Explain how an HTTP response connects a screen to a service and how a stored record can differ from a displayed aggregate.
  Defer database internals.
- Guided lab — Predict the count, inspect the request and response, replay with the same user and filters, then compare service inputs and stored records.
  Record the first discrepancy supported by evidence and explain how the visible patch addresses it.
  Repeat the original check and check a case with one submission per student.
- Candidate individual check — Give another instance where the response contains two and the screen shows three.
  Ask the student to choose the next inspection and explain what observation would change their conclusion.
  Credit a justified investigation of how the page uses that response.
  A passing answer must distinguish what was observed from what remains hypothetical.
  Replaying a request alone cannot establish that the database caused the error.
- Open scope decision — Should students interpret supplied evidence, collect it using a known procedure, choose the investigation, or also verify a repair independently?

### Candidate OpenObserve task — A submission remains in Checking

Trace a known submission through service logs using its identifier, environment and time window.
If the verifier reports success, ask what evidence would distinguish a failed status update from a stale browser view.
A single successful verification cannot rule out intermittent failures.

## Decisions to resolve in order

1. Define what a passing student must do independently and how far the task can differ from practice.
2. Establish entry skills, available hours, assessment capacity and allowed assistance.
3. Rank SWP problems and choose depth per outcome within that budget.
4. Map outcomes to lectures, labs and individual checks, then pilot timing and grading with a student and a second instructor.

See [SWP evidence and candidate checks](swp-evidence.md) for the link between these decisions and the 2026 assignments.

Students sit together in [pairs](collaboration.md) in labs 1–9, explain observations to each other and practice opening and approving PRs in their own forks.
Keep written PR descriptions optional and ungraded.

Use [one repository per lab](lab-lifecycle.md) with a fresh fork and reproducible VM state.
Treat the [conditional Git topics](collaboration.md#conditional-git-topics) as ideas to revisit during lab design.

Introduce users and permissions when needed and provide [early troubleshooting and a linked reference](reference.md) from the first setup task.

Staging uses the VM IP address and port without a course domain.
See [networking outcomes and investigation](networking.md).

See [Docker and containerization](containers.md) for supplied configurations, patch-based practice and checks.

[GitHub Actions builds and tests changes](integration.md).
Students deploy from their fork over SSH using Docker Compose on the staging VM.

See [database inspection](database.md) for the introductory PostgreSQL and SQL scope.

See [browser investigation](browser.md) for the scope of developer tools and browser automation.

See [FastAPI debugging](backend.md) for a proposed local workflow and its connection to observability.

Debugging Gym uses a modular monolith.
See [observability](observability.md) for the proposed OpenObserve investigation and lecture scope.

See [security cases](security.md) for the proposed deployment and untrusted execution examples.

See [assessment and passing criteria](assessment.md) for the agreed 30/40/30 weights, 80% lab minimum, two required practical checks, 50% quiz minimum and final requirements.
The overall pass mark is provisionally 60%.
Confirm whether SET is pass/fail or awards a grade.

[Decision records](decisions/README.md) distinguish product architecture from course delivery choices.
