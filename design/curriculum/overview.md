# Course design and teaching principles

> These Lecture Polls activities and workload estimates await novice trials.
> For new labs, start with the [Lecture Polls project](../course-decisions/cdr/evaluate-lecture-polls.md).
> See the [individual investigation and live defense](../assessment/exam.md) for the current direction.

The agreed structure follows the system across weeks, uses problems to drive labs and teaches tool fundamentals and tradeoffs in lectures.
The [syllabus](../../syllabus.md) lists candidate skills and project choices.
Inclusion there does not yet imply a graded outcome.

## Why follow one vote?

The [2026 Software Project assignments](swp-evidence.md) motivate work on reproducibility, review and release verification.
The [Lecture Polls proposal](../course-decisions/cdr/evaluate-lecture-polls.md) keeps the voting rule familiar as students move from Python to HTTP and SQL.
A changed vote gives them a prediction to test at each boundary.
When the result is wrong, they can locate the first discrepancy and [evaluate supplied repairs](../course-decisions/cdr/evaluate-supplied-repairs.md) even with the patches visible.

Use the [proficiency targets](expectations.md) and [knowledge actions](knowledge.md) to choose what students should decide for themselves.
The [curriculum guide](README.md) links practice examples, pilots and historical reviews.
Check the [weekly plans](../plans/README.md) for opportunities to practise and the [assessment rules](../assessment/assessment.md) for what earns credit.

### Scope decisions still to test

- **How much architecture and administration?**
  Start with enough to trace a handler call and locate a failed request on staging.
  Staff supply diagrams, infrastructure and decision records.
  Review that boundary after students attempt the trace.
- **What can we cut?**
  Preserve prediction, a changed case and verification.
  Time [both builds on the previous lab's VM](../delivery/verify-release.md#early-staging-exercises-proposal), including login and cloning, and the [first OpenObserve lookup](../delivery/evaluate-evidence.md#introducing-openobserve) alongside network checks.
  Try the [proposed cuts](../delivery/rehearsal.md#practice-budget) and repeat novice trials before adopting a budget.
- **What can staff verify individually?**
  A workflow verifies its runner and a deployment check can verify behavior.
  To establish who can operate a debugger, observe the student choosing a breakpoint and inspecting the caller.
  Test whether staff can fit that observation into the [proposed visits](../delivery/rehearsal.md#proposed-three-period-pilot).

## Purpose and handoff

Prepare first-year students to work on a customer product in a summer Software Project team without routine technical guidance.
Students should be able to take responsibility for changes, including agent-generated changes, and explain what evidence supports their quality claims.

Use individual practice instances with seeded voters and teachers.
See [operating scenarios](../delivery/trace-vote.md#two-operating-scenarios) for the limits of an individual deployment.

The handoff succeeds when another instructor can select the intended starting state, teach the relevant concepts, run and reset the exercise, and grade an unfamiliar submission consistently with the course author.
The instructor should know what help is allowed and which details students can look up.

## Working agreement on individual proficiency

Every student should be able to perform routine operations and investigate common problems in a familiar system, whatever their eventual SWP role.
Complex work may be divided among specialists.
For each outcome, specify which decisions the student must make, what references they may use and when they may ask for help.
For command-line tasks, students independently choose the operation and target and may consult the wiki for syntax.
[Guided steps](../delivery/reference.md#commands-in-lab-guides) include the commands inline.
Syntax recall is outside the assessed scope.

Use OpenObserve for observability in SET.
Exclude OpenPanel from SET.
SWP may introduce both tools in 2027, but that change is unconfirmed.
Course staff implement instrumentation.
Students use logs and dashboards and encounter alerting conceptually.

## Engineering decisions and tradeoffs

For each major decision taught in SET, students should be able to do three things.

| Outcome                                                                          | Revised Bloom level | Evidence                                                                                                           |
| -------------------------------------------------------------------------------- | ------------------- | ------------------------------------------------------------------------------------------------------------------ |
| A. Explain the problem the chosen approach addresses.                            | Understand          | Connect a project need to a capability of the approach.                                                            |
| B. Explain why Lecture Polls uses it and identify a downside.                    | Understand          | Relate a benefit and a cost to actual project constraints.                                                         |
| C. Compare the chosen approach with a supplied alternative using given criteria. | Analyze             | Use the same criteria for both options and trace a difference in consequences to the design choice that causes it. |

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
See [environment responsibilities and VM cleanup](../delivery/lab-lifecycle.md#environment-responsibilities).
Test the actual service mix and checker together on that VM size.

Each of the first ten weeks includes a 90-minute lecture and a 180-minute lab.
Session 10 includes the last quiz and the supervised investigation.
Session 11 reserves three hours per group for individual defenses, subject to timetable and staffing confirmation.
Weeks 2–10 begin the lab with a quiz.
Students can start [Lab 1 setup](../plans/plan/PLAN-01/setup.md) before class or in the lab.
Most of the first scheduled lab is reserved for completing setup and resolving problems.
Any preparation before class counts toward the week 1 independent work allocation.
A tutorial after the lecture is optional in the design and has no time allocation yet.

The approved three credits provide 108 academic hours, or 81 clock hours at 45 minutes each.
The following schedule is provisional.
Time the investigation and submission within the 165 minutes after the quiz and [check defense capacity](../assessment/exam.md#defense-capacity).

| Student activity                   | Allocation             | Total clock hours |
| ---------------------------------- | ---------------------- | ----------------: |
| Lectures                           | 10 × 90 min            |                15 |
| Labs including quizzes and defense | 11 × 180 min           |                33 |
| Setup, catch-up and extra practice | Up to 2 hours per week |                20 |
| Review for quizzes                 | 9 × 30 min             |               4.5 |
| Unallocated time                   |                        |               8.5 |
| Total                              |                        |                81 |

Design each lab for a typical prepared student to finish in class.
The two clock hours per week are an allowance for preparation, delays or additional practice.
Use the reserve for overruns or tutorials.
The supervised exam frees the five independent hours previously reserved for producing a demonstration.

## Roles of teaching materials

- Lectures explain concepts, connections, engineering decisions and tradeoffs.
- The wiki supplies precise terms, deeper explanations, procedures and troubleshooting help.
- Labs give students a problem that requires them to apply what they learned.
- Closed-book quizzes check understanding of concepts and consequences encountered in lectures and labs.

## Assessment design

- [AI assistance is prohibited](../constraints/con/ai-assistance.md) during all labs and exams.
  Follow the [rules for references, tools and human help](../delivery/independent-work.md) for each setting.
  Use a [supplied patch and claim](../delivery/evaluate-evidence.md#proposed-patch-review-exercise) to practice verification.
  Operating a coding agent is outside the assessed scope.
- [Lab grades](../assessment/assessment.md#evidence-for-each-component) allocate 90% to technical results and 10% to report completeness.
  Each student submits a [required mini-report](../assessment/assessment.md#required-lab-reports) checked automatically for completeness.
  TAs sample reports and provide feedback without scoring the answers.
  Assess individual reasoning through quizzes and the final.
- The [assessment interface](../assessment/assessment.md#assessment-systems) handles labs and quizzes and exports grades to Moodle.
  Moodle holds the official gradebook.
- Students request official lab checks and view results through the [submission web interface](../assessment/assessment.md#lab-submission-web-interface).
  Define each check as an observable behavior under stated conditions.
  A pass establishes that behavior on the VM, leaving the student's diagnostic reasoning to be checked separately.
- Give closed-book conceptual quizzes on paper at the start of labs 2–10, without electronic devices.
  Provide four options and exactly one correct answer per question.
  Allow 15 minutes for five questions worth one point each.
  Supply any commands, configuration excerpts or interface details needed to reason about the question.
  Avoid testing recall of syntax, menu positions or incidental wiki details.
  For each item, provide the instructor with the correct answer, reasoning and the misconception behind each distractor.
  The first quiz covers week 1 exclusively.
  Each later [quiz](../assessment/assessment.md#quiz-weights) has four questions about the previous week and one revisiting an earlier week.
  Provide [quiz preparation materials](../assessment/assessment.md#quiz-preparation) with outcomes, wiki links and explained practice questions.
  Practice each assessed lecture decision in its corresponding lab.
  Use changed inputs, logs or diagrams in quiz questions.
  Week 10 has no subsequent quiz, so reserve it for integration or check new outcomes separately.
- In the [individual exam](../assessment/exam.md), students diagnose a supplied incident, compare patches and submit their report and applied repair in class.
  They choose their tools, reproduce decisive evidence and respond to a changed case live.

## Sandbox and sources of truth

Students may rely on supplied materials unless the exercise explicitly identifies a fault or an area under investigation.
Course staff supply and maintain the requirements and architecture documentation as the authoritative account of intended behavior.
Students may already know which component causes the failure.
If tests or patches are themselves under investigation, say so in the brief.
Verification remains useful even with a trusted patch because students must establish what changed in their running instance.

See [request trace and quiz examples](../delivery/trace-vote.md#find-the-first-wrong-value-on-the-return-path) for the scope of documentation use and conflict recognition.

## Software quality

Students interpret examples of quality requirements, run provided tests and judge whether the evidence supports a claim.
Course staff supply both requirements and tests.
See [latency criteria and sample verdicts](../delivery/evaluate-evidence.md#decide-whether-the-results-meet-a-latency-target).

## Lab conditions and prior knowledge

In labs and the exam, students can inspect the [working implementation, fault changes and all repairs](../course-decisions/cdr/release-changes-together.md) at any time.
The [task guide](../delivery/reference.md#help-at-the-point-of-failure) makes the full sequence of commands, patches and checks available during the lab.
Earlier groups can share solutions with later groups.
Plan for students to know the intended fix before they begin.
A working system demonstrates the result of a repair.
It cannot establish how a student arrived at the diagnosis.
Ask which observations distinguish two explanations of the symptom and watch the student choose and interpret a check on a changed case.

Students have studied C and pointers, then object-oriented programming in Java.
They have run Java programs and submitted assignments of up to about 1,000 lines.
Do not assume prior experience with Python, web frameworks or a multi-service debugger.

Provisional target for a short, readable code path in a familiar component — locate the responsible service, explain its purpose, trace execution, identify the faulty expression and explain the supplied correction.
Independent implementation is outside this proposed minimum.
Time a short Python reading and debugging exercise before setting the expected pace.

## Proposed progression with visible patches

Initially model how to predict behavior, inspect a running system and verify a repair.
Later supply the symptom and the same tools, leaving students to choose the next inspection and explain its purpose.
Keep a reproducible starting state so students can rerun the failing case after applying a patch.

Ask students to explain the behavior they expect the patch to change.
For practice, ask them to find an input that distinguishes the original and patched behavior and another where both should agree.
For individual assessment, vary the evidence and ask each student to make and justify a prediction before checking it.
Interpreting supplied evidence and independently choosing where to collect evidence require different checks.

## Planning record

- [30 November](../../meetings/meetings/30-11-26/report.md#6-decisions) — Keep a manual route through labs, allow editor choice, teach basic diagnosis, and check both the result and individual understanding.
- [14 December](../../meetings/meetings/14-12-26/report.md#6-decisions) — Use observable skills, explain decisions and integrations, and avoid requiring a full project build.
  Inventory candidate problems, depth, tradeoffs and time before cutting scope.
- Current proposal — Evaluate Lecture Polls with guided investigations and reproducible fixes.

## Candidate outcome record

For each problem, record the SWP consequence, prerequisite skills, observable individual performance, permitted aids, Bloom level, lecture concept and depth limit, alternatives and decision criteria, lab starting state, guided practice, assessment variant, pass criteria, and estimated student and grading time.
Keep time spent on shared tasks separate to avoid counting it once per outcome.

### Trial case — Incorrect count on a teacher's screen

Ana and Ben choose A and Ana switches to B.
After closing, the results page shows 2/0 instead of 1/1.
Give the student the latest-choice rule and a way to replay the votes.

- Lecture — Distinguish an expected value from an observed one.
  Explain how an HTTP response connects a screen to a service and how a stored record can differ from a displayed aggregate.
  Defer database internals.
- Guided lab — Predict the count, inspect the request and response, replay with the same user and filters, then compare service inputs and stored records.
  Record the first discrepancy supported by evidence and explain how the visible patch addresses it.
  Repeat the original check and check a case with no changes of choice.
- Candidate individual check — Give another instance where the response contains 1/1 and the screen shows 2/0.
  Ask the student to choose the next inspection and explain what observation would change their conclusion.
  Credit a justified investigation of how the page uses that response.
  A passing answer must distinguish what was observed from what remains hypothetical.
  Replaying a request alone cannot establish that the database caused the error.
- Open scope decision — Should students interpret supplied evidence, collect it using a known procedure, choose the investigation, or also verify a repair independently?

### Candidate OpenObserve task — Poll results time out

Trace a results request through service logs by request ID, environment and time window.
If the service recorded a timely response, what would distinguish a network delay from a stalled page?
A successful retry cannot rule out intermittent failures.

## Decisions to resolve in order

1. Define what a passing student must do independently and how far the task can differ from practice.
2. Establish entry skills, available hours, assessment capacity and allowed assistance.
3. Rank SWP problems and choose depth per outcome within that budget.
4. Map outcomes to lectures, labs and individual checks, then check timing and grading with a student and a second instructor.

See [SWP evidence and candidate checks](swp-evidence.md) for the link between these decisions and the 2026 assignments.

Students sit together in [pairs](../delivery/collaboration.md) in labs 1–9, explain observations to each other and practice opening and approving PRs in their own forks.
Keep written PR descriptions optional and ungraded.

Use [one repository per lab](../labs/lifecycle.md#repository-isolation) with a fresh fork and reproducible VM state.
Treat the [conditional Git topics](../delivery/collaboration.md#conditional-git-topics) as ideas to revisit during lab design.

Introduce users and permissions when needed and provide [early troubleshooting and a linked reference](../delivery/reference.md) from the first setup task.

GitHub Actions builds and tests changes.
Students [verify the deployed revision](../delivery/verify-release.md) after deploying from their fork over SSH with Docker Compose.
Staging uses the VM IP address and port without a course domain.
Staff supply the configuration and patches.

In the proposed modular monolith, students [trace a vote](../delivery/trace-vote.md) from a browser request through FastAPI to PostgreSQL.
They check permissions, inspect the stored choice and compare the response with the page.
They can then [evaluate a repair](../delivery/evaluate-evidence.md) using tests, OpenObserve events and workload reports.

See [assessment and passing criteria](../assessment/assessment.md) for the lab and quiz requirements, provisional weights and open exam minimums.
The overall pass mark is provisionally 60%.
Confirm whether SET is pass/fail or awards a grade.

[Decision records](../course-decisions/README.md) distinguish product architecture from course delivery choices.
