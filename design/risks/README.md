# Course risks

Describe what could happen, under what conditions and what would suffer.
A [pain point](../pain-points/README.md) can support several risks or none.
A new risk can arise without a previous incident.

## Adding and reviewing a record

Create `risk/<key>.ncl` with a stable lowercase snake_case key and the ID `RISK:<key>`.
Follow the [generation guide](../helpers/README.md#edit-a-risk) to update the page and ranked index.

- Set `status` to `open`, `monitoring` or `closed`.
  Name the owner and iteration.
- State the uncertain event and its effect on delivery, a [constraint](../constraints/README.md) or a [mandatory goal](../threshold-of-success/README.md).
  Link affected records and cite supporting observations and [assumptions](../assumptions/README.md) where relevant.
- Set `likelihood` and `impact` to `low`, `medium` or `high` using the [S27 criteria](#s27-review).
  Explain the evidence and uncertainty under separate Likelihood and Impact headings.
- Describe proposed prevention, contingency and remaining exposure.
  Find selected responses through [decision links](../model.md#course-review).
  Track implementation in Backlog.
- Specify an observable review trigger, where to check it and the next review date.

At the trigger or review date, log the evidence, reassess exposure and record the owner's next action.
If the event occurs, record its actual effects and assess recurrence.
Explain closure or reopening and retain the history.

## Index

The index groups risks by status and lists the highest exposure first, breaking ties by higher impact.
It calculates exposure by multiplying likelihood by impact, using 1 for Low, 2 for Medium and 3 for High.
Use the score to prioritize reviews.
It does not estimate expected loss.
The owner column names the proposed review role or an explicit vacancy.

<!-- Risks -->

<!--
This table is generated. Do not edit it directly.
Edit design/risks/risk/*.ncl or their imports instead.
Regenerate with render_risk_records.py.
-->

| ID                                                                | Risk                                                | Status | Impact | Likelihood | Exposure | Owner                     |
| ----------------------------------------------------------------- | --------------------------------------------------- | ------ | ------ | ---------- | -------- | ------------------------- |
| [RISK:behavior_tracing](risk/behavior_tracing.md)                 | Students cannot trace ordinary behavior             | open   | High   | High       | 9        | Lab instructor            |
| [RISK:command_following](risk/command_following.md)               | Students follow commands without choosing evidence  | open   | High   | High       | 9        | Lab instructor            |
| [RISK:defense_capacity](risk/defense_capacity.md)                 | Lab 11 cannot accommodate every defense             | open   | High   | High       | 9        | Exam coordinator          |
| [RISK:investigation_timeout](risk/investigation_timeout.md)       | Lab 10 ends before students can submit              | open   | High   | High       | 9        | Exam coordinator          |
| [RISK:laptop_differences](risk/laptop_differences.md)             | Laptop differences consume investigation time       | open   | High   | High       | 9        | Lab infrastructure lead   |
| [RISK:ta_queues](risk/ta_queues.md)                               | TA queues displace checks and help                  | open   | High   | High       | 9        | Lab instructor            |
| [RISK:agent_file_access](risk/agent_file_access.md)               | An optional agent can change personal files         | open   | High   | Medium     | 6        | Safety owner unassigned   |
| [RISK:ai_dependency](risk/ai_dependency.md)                       | Required work assumes access to AI                  | open   | High   | Medium     | 6        | Lab instructor            |
| [RISK:concurrent_downloads](risk/concurrent_downloads.md)         | Concurrent downloads delay a whole group            | open   | High   | Medium     | 6        | Lab infrastructure lead   |
| [RISK:evidence_policy_conflict](risk/evidence_policy_conflict.md) | Evidence handling conflicts with university rules   | open   | High   | Medium     | 6        | Policy liaison unassigned |
| [RISK:incomplete_grade_records](risk/incomplete_grade_records.md) | Grade records cannot support either audit           | open   | High   | Medium     | 6        | SET course lead           |
| [RISK:inconsistent_prompting](risk/inconsistent_prompting.md)     | Defense prompts and hints change the pass decision  | open   | High   | Medium     | 6        | Exam coordinator          |
| [RISK:incorrect_starting_state](risk/incorrect_starting_state.md) | Published variants contain the wrong starting state | open   | High   | Medium     | 6        | Release owner unassigned  |
| [RISK:lost_submission](risk/lost_submission.md)                   | Staff cannot retrieve the submitted revision        | open   | High   | Medium     | 6        | Exam coordinator          |
| [RISK:marking_delay](risk/marking_delay.md)                       | Report marking misses the grade deadline            | open   | High   | Medium     | 6        | SET course lead           |
| [RISK:revealing_repairs](risk/revealing_repairs.md)               | Repair candidates give away the diagnosis           | open   | High   | Medium     | 6        | Exam coordinator          |
| [RISK:staging_build_failure](risk/staging_build_failure.md)       | A failed staging build cannot be recovered in class | open   | High   | Medium     | 6        | Lab infrastructure lead   |
| [RISK:unequal_practice](risk/unequal_practice.md)                 | Unequal practice goes unnoticed                     | open   | High   | Medium     | 6        | Lab instructor            |
| [RISK:distorted_quiz_marks](risk/distorted_quiz_marks.md)         | Quiz wording or coverage distorts marks             | open   | Medium | High       | 6        | Quiz coordinator          |
| [RISK:quiz_exposure](risk/quiz_exposure.md)                       | Later groups receive exposed quiz sets              | open   | Medium | Medium     | 4        | Quiz coordinator          |

<!-- End risks -->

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

| Source or design choice                                               | Risks                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Review finding                                                                                                                                          |
| --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Cohort attainment](../threshold-of-success/tos/cohort_attainment.md) | [RISK:concurrent_downloads](risk/concurrent_downloads.md), [RISK:laptop_differences](risk/laptop_differences.md), [RISK:staging_build_failure](risk/staging_build_failure.md), [RISK:incorrect_starting_state](risk/incorrect_starting_state.md), [RISK:ai_dependency](risk/ai_dependency.md), [RISK:behavior_tracing](risk/behavior_tracing.md), [RISK:command_following](risk/command_following.md), [RISK:unequal_practice](risk/unequal_practice.md), [RISK:ta_queues](risk/ta_queues.md), [RISK:investigation_timeout](risk/investigation_timeout.md), [RISK:defense_capacity](risk/defense_capacity.md) | Lost practice, faulty starting states, dependence on help or an interrupted sitting can reduce actual demonstrations.                                   |
| [Supported passes](../threshold-of-success/tos/supported_passes.md)   | [RISK:unequal_practice](risk/unequal_practice.md), [RISK:revealing_repairs](risk/revealing_repairs.md), [RISK:defense_capacity](risk/defense_capacity.md), [RISK:inconsistent_prompting](risk/inconsistent_prompting.md)                                                                                                                                                                                                                                                                                                                                                                                      | Guided work, shortcuts, skipped defenses and inconsistent judgments can produce unsupported passes.                                                     |
| Verification of both goals                                            | [RISK:revealing_repairs](risk/revealing_repairs.md), [RISK:lost_submission](risk/lost_submission.md), [RISK:inconsistent_prompting](risk/inconsistent_prompting.md), [RISK:marking_delay](risk/marking_delay.md), [RISK:incomplete_grade_records](risk/incomplete_grade_records.md), [RISK:evidence_policy_conflict](risk/evidence_policy_conflict.md)                                                                                                                                                                                                                                                        | Distinguish weak judgments from inaccessible evidence, late marking and incorrect populations.                                                          |
| Setup, runtime, WSL and concurrent downloads                          | [RISK:concurrent_downloads](risk/concurrent_downloads.md), [RISK:laptop_differences](risk/laptop_differences.md), [RISK:staging_build_failure](risk/staging_build_failure.md)                                                                                                                                                                                                                                                                                                                                                                                                                                 | Separate group downloads, individual machines and staging recovery. No readiness cutoff or WSL ban follows from the reports.                            |
| Agent access and safety                                               | [RISK:agent_file_access](risk/agent_file_access.md), [RISK:ai_dependency](risk/ai_dependency.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Optional file access and required work without AI need separate tests. Free service availability alone cannot block a compliant activity.               |
| Debugging, system understanding and configuration                     | [RISK:behavior_tracing](risk/behavior_tracing.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Test a normal trace before interpreting diagnosis failures.                                                                                             |
| Command help, nesting and recall                                      | [RISK:command_following](risk/command_following.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | Test independent selection. A recall score alone cannot establish it.                                                                                   |
| SWP quality and architecture examples                                 | [RISK:behavior_tracing](risk/behavior_tracing.md), [RISK:command_following](risk/command_following.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Check examples and transfer with SWP staff. Prior SET participation is unknown, so neither report establishes a SET teaching failure.                   |
| Pair participation and formative staffing                             | [RISK:unequal_practice](risk/unequal_practice.md), [RISK:ta_queues](risk/ta_queues.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Individual forks leave help and missed visits unresolved.                                                                                               |
| Theory wording, coverage and combinations                             | [RISK:distorted_quiz_marks](risk/distorted_quiz_marks.md), [RISK:quiz_exposure](risk/quiz_exposure.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Review each item for clarity and coverage, then compare whole sets independently of order.                                                              |
| Written marking                                                       | [RISK:marking_delay](risk/marking_delay.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Time current reports separately. The old final supplies no defense timings.                                                                             |
| Private branches, public forks and assigned exam repositories         | [RISK:incorrect_starting_state](risk/incorrect_starting_state.md), [RISK:lost_submission](risk/lost_submission.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Check exported history before distribution, [public reports](risk/evidence_policy_conflict.md) before publication and frozen evidence after submission. |
| Quiz placement, visible repairs and live defense                      | [RISK:revealing_repairs](risk/revealing_repairs.md), [RISK:investigation_timeout](risk/investigation_timeout.md), [RISK:defense_capacity](risk/defense_capacity.md), [RISK:inconsistent_prompting](risk/inconsistent_prompting.md)                                                                                                                                                                                                                                                                                                                                                                            | Test shortcuts, time pressure and comparable prompts separately.                                                                                        |

The [risk review](../pain-points/README.md#risk-review) separates possible download limits from [reported WSL performance issues](../pain-points/pp/wsl_performance.md).
Each risk cites relevant historical records and assumptions directly.
New events such as a lost exam receipt and exhausted defense slots follow from the current workflow without a historical incident.
