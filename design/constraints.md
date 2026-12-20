# SET course constraints and their consequences

Use this register when changing the curriculum or assessment.
It separates the course budget and instructor decisions from estimates that still need a pilot.
The [teaching plan](curriculum/weeks.md) and [assessment model](assessment/assessment.md) retain the earlier project baseline for comparison.

## Students and outcomes

| Constraint or working assumption | Consequence for SET |
| --- | --- |
| First-year students will work on a customer product in a summer Software Project (SWP) team. Their eventual roles differ. | Everyone should be able to trace a change, diagnose an unfamiliar failure and explain evidence for a repair. Use [past SWP work](curriculum/swp-evidence.md) as examples without assuming next summer's assignments. |
| Students studied Java and data structures. Independent practice varies. Assume little experience with Python, shells, Git, SQL, networking, web applications and automated tests. | Teach the required Python and tool operations explicitly. Start with a small program, then combine skills in a familiar application. Provide syntax references, tests and patches so implementation speed does not dominate diagnosis. |
| SET should be feasible without coding agents. Students need to judge changes they may delegate later. | Practice predicting outcomes and checking claims against counterexamples. Require independent work in the final. Review the earlier permission for agent use in ordinary labs separately. |
| Students must be able to understand the system they investigate. | Pilot [a small polling application](decisions/C002-investigation.md) and measure whether students can trace an action end to end. Keep the full Debugging Gym product separate from the minimum teaching scope. |
| Another instructor should be able to run the course consistently. | Document expected behavior, starting states, resets, permitted help, observable evidence and grading examples. Teach each required operation before assessing it. |

See the [entry assumptions](design-handoff.md#starting-point-for-first-year-students) and [competencies under review](curriculum/competencies.html).

## Time and staffing

- Three credits provide 108 academic hours of 45 minutes, or 81 clock hours.
  Ten 90-minute lectures and eleven 180-minute labs use 48 hours, including quizzes and defenses.
  That leaves 33 hours for all independent work.
  The earlier [workload budget](curriculum/overview.md#delivery-constraints) set aside five hours for recording a project.
  The in-class exam releases those hours and has no take-home submission.
- Lab 0 shares the week 1 setup allowance.
  Reserve most of lab 1 for setup and recovery.
  Labs 2–9 currently allow 100 minutes each for investigation, repair and verification, or 800 minutes total.
  Adding a new tool consumes practice time elsewhere.
- The working timetable has nine graded labs and nine 15-minute paper quizzes at the start of labs 2–10.
  The last quiz leaves 165 minutes in lab 10, including instructions, startup and submission.
  Lab 11 is reserved for defenses, subject to timetable confirmation.
- Plan for ten groups of 25, likely spread over four or five time slots.
  One TA supervises each group and may teach two groups separately.
  Students finish at different times.
  The [defense capacity calculation](assessment/exam.md#defense-capacity) must work even if nobody volunteers early.
  Check the impact of outstanding [practical checks](assessment/assessment.md#missed-practical-checks) on supervision.

## Environment and assessment

- Students use personal laptops.
  University-controlled exam machines are unavailable.
  Many students start on Windows, while the existing lab plan targets Linux or macOS.
  Test the setup path on actual student machines before making it a prerequisite.
- The [lab environment](delivery/lab-lifecycle.md#environment-responsibilities) provides one NixOS staging VM per student with two CPUs and 4 GB RAM.
  Test the application and checker together within that budget.
  SET has no production environment.
  University network access limits hosted CI deployment, which motivates [deployment from source](decisions/C001-staging.md).
- Private repository access cannot prevent sharing or establish authorship on personal devices.
  Use supervision and a live individual demonstration.
  A passing automated check establishes observed behavior, while the student must explain how they located the cause.
- The [grading model](assessment/assessment.md#agreed-grading-model) budgets 30% for labs, 40% for quizzes and 30% for the final.
  Moodle is the official gradebook.
  The new exam still needs its own rubric, submission recovery procedure and reassessment plan.
  Confirm institutional grading, appeals, recording and retention rules before publishing requirements.
