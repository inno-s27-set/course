# Course risks

Describe what could happen, under what conditions and what would suffer.
A [pain point](../pain-points/README.md) can support several risks or none.
A new risk can arise without a previous incident.

## Adding and reviewing a record

Create `risk/RISK-NNN.md` using the next number after the highest issued, starting at 001.
Keep the ID permanently and update the index whenever the link, title, owner, status or ratings change.

- Set `status` in frontmatter to `open`, `monitoring` or `closed`.
  Name the owner and iteration.
- State the uncertain event and its effect on delivery, a [constraint](../constraints/README.md) or a [mandatory goal](../threshold-of-success/README.md).
  Link affected records and cite supporting observations and [assumptions](../assumptions/README.md) where relevant.
- Set `likelihood` and `impact` in frontmatter to `low`, `medium` or `high` using the [S27 criteria](#s27-review).
  Explain the evidence and uncertainty under separate Likelihood and Impact headings.
- Describe proposed prevention, contingency and remaining exposure.
  Find selected responses through [decision links](../helpers/relationships.md#course-review).
  Track implementation in Backlog.
- Specify an observable review trigger, where to check it and the next review date.

At the trigger or review date, log the evidence, reassess exposure and record the owner's next action.
If the event occurs, record its actual effects and assess recurrence.
Explain closure or reopening and retain the history.

## Index

Group risks by status and list the highest exposure first, breaking ties by higher impact.
Calculate exposure in the index by multiplying likelihood by impact, using 1 for Low, 2 for Medium and 3 for High.
Use the score to prioritize reviews.
It does not estimate expected loss.
The owner column names the proposed review role or an explicit vacancy.

| ID                           | Risk                                                | Status | Impact | Likelihood | Exposure | Owner                     |
| ---------------------------- | --------------------------------------------------- | ------ | ------ | ---------- | -------- | ------------------------- |
| [RISK-002](risk/RISK-002.md) | Laptop differences consume investigation time       | open   | High   | High       | 9        | Lab infrastructure lead   |
| [RISK-007](risk/RISK-007.md) | Students cannot trace ordinary behavior             | open   | High   | High       | 9        | Lab instructor            |
| [RISK-008](risk/RISK-008.md) | Students follow commands without choosing evidence  | open   | High   | High       | 9        | Lab instructor            |
| [RISK-012](risk/RISK-012.md) | TA queues displace checks and help                  | open   | High   | High       | 9        | Lab instructor            |
| [RISK-014](risk/RISK-014.md) | Lab 10 ends before students can submit              | open   | High   | High       | 9        | Exam coordinator          |
| [RISK-016](risk/RISK-016.md) | Lab 11 cannot accommodate every defense             | open   | High   | High       | 9        | Exam coordinator          |
| [RISK-001](risk/RISK-001.md) | Concurrent downloads delay a whole group            | open   | High   | Medium     | 6        | Lab infrastructure lead   |
| [RISK-003](risk/RISK-003.md) | A failed staging build cannot be recovered in class | open   | High   | Medium     | 6        | Lab infrastructure lead   |
| [RISK-004](risk/RISK-004.md) | Published variants contain the wrong starting state | open   | High   | Medium     | 6        | Release owner unassigned  |
| [RISK-005](risk/RISK-005.md) | An optional agent can change personal files         | open   | High   | Medium     | 6        | Safety owner unassigned   |
| [RISK-006](risk/RISK-006.md) | Required work assumes access to AI                  | open   | High   | Medium     | 6        | Lab instructor            |
| [RISK-009](risk/RISK-009.md) | Unequal practice goes unnoticed                     | open   | High   | Medium     | 6        | Lab instructor            |
| [RISK-013](risk/RISK-013.md) | Repair candidates give away the diagnosis           | open   | High   | Medium     | 6        | Exam coordinator          |
| [RISK-015](risk/RISK-015.md) | Staff cannot retrieve the submitted revision        | open   | High   | Medium     | 6        | Exam coordinator          |
| [RISK-017](risk/RISK-017.md) | Defense prompts and hints change the pass decision  | open   | High   | Medium     | 6        | Exam coordinator          |
| [RISK-018](risk/RISK-018.md) | Report marking misses the grade deadline            | open   | High   | Medium     | 6        | SET course lead           |
| [RISK-019](risk/RISK-019.md) | Grade records cannot support either audit           | open   | High   | Medium     | 6        | SET course lead           |
| [RISK-020](risk/RISK-020.md) | Evidence handling conflicts with university rules   | open   | High   | Medium     | 6        | Policy liaison unassigned |
| [RISK-010](risk/RISK-010.md) | Quiz wording or coverage distorts marks             | open   | Medium | High       | 6        | Quiz coordinator          |
| [RISK-011](risk/RISK-011.md) | Later groups receive exposed quiz sets              | open   | Medium | Medium     | 4        | Quiz coordinator          |

## S27 review

Initial assessment on 2026-12-21.
Both [success goals](../threshold-of-success/README.md) remain proposed.
All risks are open because the [checks](../checks.md) still need evidence.
The prevention and fallback steps are proposals unless already selected in a [course decision](../course-decisions/README.md).
A selected response can reduce one risk while introducing another.

At the proposed 2027-01-11 planning review, the course lead should confirm roles, fill vacancies through the cited tasks and replace provisional dates with the pilot schedule.
Run `backlog task view <ID>` for each task listed in a record.
TASK-25 compares practice schedules and specifies pilot measurements.
TASK-93 collects observed waits and visit outcomes.
TASK-97 covers the separate defense session.
Record observed results and remaining exposure before moving to monitoring.
Close only when the cause no longer applies or evidence justifies ending review.

| Level  | Likelihood under the current plan                                                                           | Impact if the event occurs                                                                  |
| ------ | ----------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| High   | Multiple relevant reports, repeated opportunities with a reported failure, or a schedule with little margin | Could defeat a goal, invalidate assessment, block a required activity or harm personal data |
| Medium | A credible path exists but depends on an unverified condition                                               | Affects a bounded activity or marks that staff can correct locally                          |
| Low    | Tested protections leave only an exceptional path                                                           | Brief inconvenience with no lost work or evidence                                           |

These are judgments for prioritizing trials.
The retrospective supplies no frequencies, and the absence of a reported incident gives no assurance of low likelihood.

## Coverage

| Source or design choice                                       | Risks                                                                                                                                                                                                                                                                                                                                    | Review finding                                                                                                                            |
| ------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| [Cohort attainment](../threshold-of-success/tos/TOS-001.md)   | [RISK-001](risk/RISK-001.md), [RISK-002](risk/RISK-002.md), [RISK-003](risk/RISK-003.md), [RISK-004](risk/RISK-004.md), [RISK-006](risk/RISK-006.md), [RISK-007](risk/RISK-007.md), [RISK-008](risk/RISK-008.md), [RISK-009](risk/RISK-009.md), [RISK-012](risk/RISK-012.md), [RISK-014](risk/RISK-014.md), [RISK-016](risk/RISK-016.md) | Lost practice, faulty starting states, dependence on help or an interrupted sitting can reduce actual demonstrations.                     |
| [Supported passes](../threshold-of-success/tos/TOS-002.md)    | [RISK-009](risk/RISK-009.md), [RISK-013](risk/RISK-013.md), [RISK-016](risk/RISK-016.md), [RISK-017](risk/RISK-017.md)                                                                                                                                                                                                                   | Guided work, shortcuts, skipped defenses and inconsistent judgments can produce unsupported passes.                                       |
| Verification of both goals                                    | [RISK-013](risk/RISK-013.md), [RISK-015](risk/RISK-015.md), [RISK-017](risk/RISK-017.md), [RISK-018](risk/RISK-018.md), [RISK-019](risk/RISK-019.md), [RISK-020](risk/RISK-020.md)                                                                                                                                                       | Distinguish weak judgments from inaccessible evidence, late marking and incorrect populations.                                            |
| Setup, runtime, WSL and source PP-17 at line 567              | [RISK-001](risk/RISK-001.md), [RISK-002](risk/RISK-002.md), [RISK-003](risk/RISK-003.md)                                                                                                                                                                                                                                                 | Separate group downloads, individual machines and staging recovery. No readiness cutoff or WSL ban follows from the reports.              |
| Source PP-02 and PP-03                                        | [RISK-005](risk/RISK-005.md), [RISK-006](risk/RISK-006.md)                                                                                                                                                                                                                                                                               | Optional file access and required work without AI need separate tests. Free service availability alone cannot block a compliant activity. |
| Debugging, system understanding and configuration             | [RISK-007](risk/RISK-007.md)                                                                                                                                                                                                                                                                                                             | Test a normal trace before interpreting diagnosis failures.                                                                               |
| Command help, nesting and recall                              | [RISK-008](risk/RISK-008.md)                                                                                                                                                                                                                                                                                                             | Test independent selection. A recall score alone cannot establish it.                                                                     |
| SWP quality and architecture examples                         | [RISK-007](risk/RISK-007.md), [RISK-008](risk/RISK-008.md)                                                                                                                                                                                                                                                                               | Check examples and transfer with SWP staff. Prior SET participation is unknown, so neither report establishes a SET teaching failure.     |
| Pair participation and formative staffing                     | [RISK-009](risk/RISK-009.md), [RISK-012](risk/RISK-012.md)                                                                                                                                                                                                                                                                               | Individual forks leave help and missed visits unresolved.                                                                                 |
| Theory wording, coverage and combinations                     | [RISK-010](risk/RISK-010.md), [RISK-011](risk/RISK-011.md)                                                                                                                                                                                                                                                                               | Review each item for clarity and coverage, then compare whole sets independently of order.                                                |
| Written marking                                               | [RISK-018](risk/RISK-018.md)                                                                                                                                                                                                                                                                                                             | Time current reports separately. The old final supplies no defense timings.                                                               |
| Private branches, public forks and assigned exam repositories | [RISK-004](risk/RISK-004.md), [RISK-015](risk/RISK-015.md)                                                                                                                                                                                                                                                                               | Check exported history before distribution, [public reports](risk/RISK-020.md) before publication and frozen evidence after submission.   |
| Quiz placement, visible repairs and live defense              | [RISK-013](risk/RISK-013.md), [RISK-014](risk/RISK-014.md), [RISK-016](risk/RISK-016.md), [RISK-017](risk/RISK-017.md)                                                                                                                                                                                                                   | Test shortcuts, time pressure and comparable prompts separately.                                                                          |

The [source mapping](../pain-points/README.md#source-and-scope) distinguishes the two PP-17 entries.
Each risk cites relevant historical records and assumptions directly.
New events such as a lost exam receipt and exhausted defense slots follow from the current workflow without a historical incident.
