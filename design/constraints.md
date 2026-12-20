# SET course constraints

**Given** constraints come from confirmed conditions, resource limits or course requirements.
**Derived** constraints follow from those limits, [assumptions](assumptions.md) or the current plan.
When a premise changes, review the linked [course decisions](course-decisions/README.md).

## Index

Cite a course constraint by its link, for example [SET CON-001](#con-001).
Product repositories assign their own constraint IDs.

IDs follow creation order, so numbers within a topic may have gaps.
Assign the next ID after the highest issued number, append the record to [Records](#records) and link it under the relevant topic below.
Keep the ID when moving or renaming a record and never reuse a retired ID.

### Students and outcomes

- [CON-001](#con-001) — Preparation for different SWP roles
- [CON-002](#con-002) — Entry skills
- [CON-003](#con-003) — Independent work and AI assistance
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
- [CON-014](#con-014) — Official gradebook
- [CON-015](#con-015) — Personal forks for practice labs (retired)
- [CON-016](#con-016) — Limits of supervision on personal laptops

## Records

### CON-001

**Given** — First-year students will work in different roles on customer products in summer Software Project (SWP) teams.

See [shared competency targets](curriculum/competencies.md).

### CON-002

**Given** — Students studied Java and data structures.

**Derived** — Given [expected entry skills](assumptions.md#asm-001), students must be able to learn the required tools within the [course workload](#con-006).

See [what to teach first](course-decisions/cdr/CDR-003.md#what-to-teach-first).

### CON-003

**Given** — Students may not use AI assistance during any lab or exam, including the live defense.

**Given** — Every required activity must be feasible without AI.
Students must be able to perform the steps themselves with supplied examples, syntax references and conventional tools, and judge changes they may later delegate.
Check feasibility in a [timed exercise for beginners](delivery/independent-work.md#timed-exercise).

See [independent work](curriculum/competencies.md#conditions-for-independent-work) and [exam rules](assessment/exam.md#lab-10).

### CON-004

**Derived** — To demonstrate [independent diagnosis](curriculum/competencies.md#cmp-003) within the [practice budget](#con-007), students must understand the system well enough to recognize unexpected behavior.

See the [Lecture Polls project](course-decisions/cdr/CDR-002.md#teaching-project).

### CON-005

**Given** — Different instructors must be able to teach the course and assess the same evidence consistently.

See [lab preparation](course-decisions/cdr/CDR-003.md#what-to-teach-first).

### CON-006

**Given** — Three credits provide 108 academic hours of 45 minutes, or 81 clock hours.
Ten 90-minute lectures and eleven 180-minute labs use 48 hours, including quizzes and defenses.
That leaves 33 hours for all independent work.

### CON-007

**Derived** — Under the [current lab allocation](course-decisions/cdr/CDR-004.md#lab-time), labs 2–9 provide 100 minutes each for investigation, repair and verification.
Teaching another tool within those 800 minutes reduces practice time.

### CON-008

**Derived** — Given the [session length](#con-006) and [quiz schedule](course-decisions/cdr/CDR-004.md#lab-time), lab 10 has 165 minutes left for instructions, startup, investigation and submission.
The lab 11 defense session still needs timetable confirmation.

### CON-009

**Given** — SET has ten groups of 25 students with one TA per group.
The [distribution across time slots](assumptions.md#asm-003) remains provisional.

**Derived** — With [one defense session](#con-008) and no guaranteed early volunteers, each TA must be able to assess all 25 students in 180 minutes or receive extra capacity.
See the [defense calculation](assessment/exam.md#defense-capacity).

### CON-010

**Given** — Students use personal laptops.
University-controlled exam machines are unavailable.
Many students start on Windows, while the existing lab plan targets Linux or macOS.

See [environment checks](course-decisions/cdr/CDR-001.md#environment-checks).

### CON-011

**Given** — The [lab environment](delivery/lab-lifecycle.md#environment-responsibilities) provides one NixOS staging VM per student with two CPUs and 4 GB RAM.

See [environment checks](course-decisions/cdr/CDR-001.md#environment-checks).

### CON-012

**Given** — SET has no production environment.
GitHub-hosted runners cannot reliably reach staging VMs inside the university network.

See [deployment from source](course-decisions/cdr/CDR-001.md).

### CON-013

**Derived** — Under the [limits of supervision](#con-016), private repository access and passing checks alone cannot establish individual authorship.
Assessment needs evidence of what the student can explain and verify independently.

See the [live defense decision](course-decisions/cdr/CDR-007.md).

### CON-014

**Given** — Moodle is the [official gradebook](assessment/assessment.md#assessment-systems).

See the [grading baseline](assessment/assessment.md#grading-baseline-for-the-individual-exam).

### CON-015

**Retired** — Personal practice forks are a [deployment choice](course-decisions/cdr/CDR-001.md#practice-forks).
This ID remains available for earlier references.

### CON-016

**Derived** — Given [personal laptops](#con-010) and [possible undisclosed help](assumptions.md#asm-002), supervision and a submission timestamp cannot establish what help a student used.
This limits [what a submission can prove](#con-013).
