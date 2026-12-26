# Course decision records

Record uncertain premises and how to check them in [SET assumptions](../assumptions/README.md).
Record given limits and link derived constraints to their premises in [SET constraints](../constraints/README.md).
Use a course decision record (CDR) to explain which option we chose, what it costs and when to reconsider it.

<!-- Course-Decisions -->

<!--
This table is generated. Do not edit it directly.
Edit design/course-decisions/cdr/*.ncl or their imports instead.
Regenerate with render_decision_records.py.
-->

| CDR                                                                   | Course decision                                                   | Status                                      |
| --------------------------------------------------------------------- | ----------------------------------------------------------------- | ------------------------------------------- |
| [CDR:allocate_lab_time](cdr/allocate_lab_time.md)                     | Reserve setup time and keep the lab 10 quiz                       | Provisional schedule                        |
| [CDR:deploy_from_source](cdr/deploy_from_source.md)                   | Deploy to staging from source over SSH                            | Accepted for practice labs                  |
| [CDR:evaluate_lecture_polls](cdr/evaluate_lecture_polls.md)           | Evaluate Lecture Polls as the teaching application                | Application suitability under evaluation    |
| [CDR:evaluate_supplied_repairs](cdr/evaluate_supplied_repairs.md)     | Prioritize diagnosis and evaluation of supplied repairs           | Current exam direction                      |
| [CDR:independent_lab_histories](cdr/independent_lab_histories.md)     | Prepare labs with independent histories                           | Superseded by CDR:private_labs_repository   |
| [CDR:live_defense](cdr/live_defense.md)                               | Check individual reasoning in a live defense                      | Current exam direction, capacity unverified |
| [CDR:private_labs_repository](cdr/private_labs_repository.md)         | Keep self-contained labs in one private repository                | Accepted                                    |
| [CDR:private_lectures_repository](cdr/private_lectures_repository.md) | Keep lectures in one private repository and release them steadily | Accepted                                    |
| [CDR:release_changes_together](cdr/release_changes_together.md)       | Make working source, fault changes and repairs available together | Labs and exam                               |
| [CDR:staff_prepared_incident](cdr/staff_prepared_incident.md)         | Use a staff-prepared incident even when the cause is known        | Revised exam direction                      |
| [CDR:supervised_investigation](cdr/supervised_investigation.md)       | Conduct the investigation during a supervised lab                 | Current exam direction, timing unverified   |

<!-- End course-decisions -->

## When to write or split a record

Start with a question whose answer materially affects learning, assessment, workload or delivery.
If the answer follows directly from a given limit, link to the constraint.
Keep procedures, examples and provisional figures in the relevant course guide unless they embody a choice worth explaining.

When a draft answers several questions, ask three more.

1. Could we reverse one choice while keeping the other?
2. Would we compare different alternatives or use different criteria?
3. Could evidence lead us to accept or replace one choice while the other remains open?

Split the record when all three answers are yes and each choice matters on its own.
For example, we can keep supplying patches while delaying their release.
[Whether to supply them](cdr/evaluate_supplied_repairs.md) depends on what we want to assess.
[When to release them](cdr/release_changes_together.md) depends on how much they reveal and the cost of a second submission.
A change to a deployment command rarely warrants a separate CDR.

## How to write and review a record

Use the chosen action as the title.
State the status and give the decision or review date when known.
Combine sections when a short paragraph answers several questions.

| Section      | What should a reader be able to explain?                                                         |
| ------------ | ------------------------------------------------------------------------------------------------ |
| Context      | What problem needs a decision? Which linked constraints, assumptions or observations matter?     |
| Alternatives | How do credible options compare against the same criteria?                                       |
| Decision     | Which criterion tipped the balance and why?                                                      |
| Consequences | Who benefits, what does it cost and what remains uncertain? Which course materials depend on it? |
| Revisit when | What observable result would change the choice? Where will we check it?                          |

Link the [pain points](../pain-points/README.md) that motivated the choice, the [goals](../threshold-of-success/README.md) it advances and the [risks](../risks/README.md) it addresses where applicable.
Identify the affected plans, delivery procedures and assessment rules.
Distinguish a proposed comparison from alternatives actually considered.
Link to changing procedures and pilot results so the reasoning remains useful when details change.
Ask a student to explain one cost and compare the options using a supplied criterion.
If they need the author's help, revise the record.
Students need no ADR writing assignment.

## Maintaining the records

Edit [one Nickel source per decision](../helpers/README.md#edit-a-course-decision) and regenerate the pages and table.
When replacing a decision, retain the previous record, mark it superseded and link its successor.

Keep product architecture decision records (ADRs) in the respective product repository.
When a course decision affects a product, link to the relevant ADR by ID and include its revision in the lab release.
