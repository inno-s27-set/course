# SET course constraints and their consequences

Use this register when changing the curriculum or assessment.
It separates the course budget and instructor decisions from estimates that still need a pilot.
The [teaching plan](curriculum/weeks.md) and [assessment model](assessment/assessment.md) retain the earlier project baseline for comparison.

## Index

Cite a course constraint by its link, for example [SET CON-001](#con-001).
Debugging Gym assigns IDs independently in its [own register](../debugging-gym/docs/constraints/README.md).

IDs follow creation order, so numbers within a topic may have gaps.
Assign the next ID after the highest issued number, append the record to [Records](#records) and link it under the relevant topic below.
Keep the ID when moving or renaming a record and never reuse a retired ID.

### Students and outcomes

- [CON-001](#con-001) — Preparation for different SWP roles
- [CON-002](#con-002) — Entry skills
- [CON-003](#con-003) — Work without coding agents
- [CON-004](#con-004) — A system students can understand
- [CON-005](#con-005) — Consistent delivery across instructors

### Time and staffing

- [CON-006](#con-006) — Course workload
- [CON-007](#con-007) — Setup and investigation time
- [CON-008](#con-008) — Quiz and exam timetable
- [CON-009](#con-009) — Group staffing and defense capacity

### Environment and assessment

- [CON-010](#con-010) — Personal laptops and operating systems
- [CON-011](#con-011) — Staging VM resources
- [CON-012](#con-012) — Deployment access
- [CON-013](#con-013) — Evidence of individual authorship
- [CON-014](#con-014) — Grading weights and official gradebook
- [CON-015](#con-015) — Personal forks for practice labs
- [CON-016](#con-016) — Sharing and undisclosed agent use on personal laptops

## Records

### CON-001

First-year students will work on a customer product in a summer Software Project (SWP) team.
Their eventual roles differ.

**Design consequence** — Use the [shared competency targets](decisions/CDR-003.md) across roles.
Use [past SWP work](curriculum/swp-evidence.md) as examples without assuming next summer's assignments.

### CON-002

Students studied Java and data structures.
Independent practice varies.
Assume little experience with Python, shells, Git, SQL, networking, web applications and automated tests.

**Design consequence** — Teach the required Python and tool operations explicitly.
Start with a small program, then combine skills in a familiar application.
Provide syntax references, tests and patches so implementation speed does not dominate diagnosis.

See the [entry assumptions](design-handoff.md#starting-point-for-first-year-students) and [competencies under review](curriculum/competencies.html).

### CON-003

SET should be feasible without coding agents.
Students need to judge changes they may delegate later.

**Design consequence** — Practice predicting outcomes and checking claims against counterexamples.
Require independent work in the final.
Review the earlier permission for agent use in ordinary labs separately.

### CON-004

Students must be able to understand the system they investigate.

**Design consequence** — Pilot [a small polling application](decisions/CDR-002.md) and measure whether students can trace an action end to end.
Keep the full Debugging Gym product separate from the minimum teaching scope.

### CON-005

Another instructor should be able to run the course consistently.

**Design consequence** — Document expected behavior, starting states, resets, permitted help, observable evidence and grading examples.
Teach each required operation before assessing it.

### CON-006

Three credits provide 108 academic hours of 45 minutes, or 81 clock hours.
Ten 90-minute lectures and eleven 180-minute labs use 48 hours, including quizzes and defenses.

**Design consequence** — That leaves 33 hours for all independent work.
The earlier [workload budget](curriculum/overview.md#delivery-constraints) set aside five hours for recording a project.
The in-class exam releases those hours and has no take-home submission.

### CON-007

Lab 0 shares the week 1 setup allowance.
Reserve most of lab 1 for setup and recovery.
Labs 2–9 currently allow 100 minutes each for investigation, repair and verification, or 800 minutes total.

**Design consequence** — Adding a new tool consumes practice time elsewhere.

### CON-008

The working timetable has nine graded labs and nine 15-minute paper quizzes at the start of labs 2–10.

**Design consequence** — The last quiz leaves 165 minutes in lab 10, including instructions, startup and submission.
Lab 11 is reserved for defenses, subject to timetable confirmation.

### CON-009

Plan for ten groups of 25, likely spread over four or five time slots.
One TA supervises each group and may teach two groups separately.
Students finish at different times.

**Design consequence** — The [defense capacity calculation](assessment/exam.md#defense-capacity) must work even if nobody volunteers early.
Check the impact of outstanding [practical checks](assessment/assessment.md#missed-practical-checks) on supervision.

### CON-010

Students use personal laptops.
University-controlled exam machines are unavailable.
Many students start on Windows, while the existing lab plan targets Linux or macOS.

**Design consequence** — Test the setup path on actual student machines before making it a prerequisite.

### CON-011

The [lab environment](delivery/lab-lifecycle.md#environment-responsibilities) provides one NixOS staging VM per student with two CPUs and 4 GB RAM.

**Design consequence** — Test the application and checker together within that budget.

### CON-012

SET has no production environment.
GitHub-hosted runners cannot reliably reach staging VMs inside the university network.

**Design consequence** — Keep builds and tests independent of VM access.
Students [deploy from source over SSH](decisions/CDR-001.md) and verify which revision reached staging.

### CON-013

Private repository access cannot establish authorship under [personal laptop conditions](#con-016).

**Design consequence** — Use supervision and a live individual demonstration.
A passing automated check establishes observed behavior, while a live check shows whether the student can explain the cause and evaluate a proposed repair.

### CON-014

The [grading model](assessment/assessment.md#agreed-grading-model) budgets 30% for labs, 40% for quizzes and 30% for the final.
Moodle is the official gradebook.

**Design consequence** — The new exam still needs its own rubric, submission recovery procedure and reassessment plan.
Confirm institutional grading, appeals, recording and retention rules before publishing requirements.

### CON-015

Students fork [practice lab repositories](delivery/lab-lifecycle.md#repository-isolation) into their personal GitHub accounts.

**Design consequence** — The staging VM can [clone a public fork over HTTPS](topics/integration.md#getting-the-script-onto-a-basic-vm) without GitHub credentials.
Keep unreleased incidents and solutions out of public forks.
The [individual exam](assessment/exam.md#lab-10) uses an assigned repository.

### CON-016

Assume students can share anything they can access on their [personal laptops](#con-010), including tasks, patches, observations, reports and complete solutions.
They can also use coding agents without staff noticing.
Both are possible throughout laptop work, even during supervised sessions.

**Design consequence** — State the rules for permitted help separately.
Design assessments to work even if students already have a complete answer.
For [individual assessment](#con-013), change an input or observation live and ask the student to predict the result, justify it and demonstrate a check.
A submission timestamp establishes when work arrived, not what help the student used.
