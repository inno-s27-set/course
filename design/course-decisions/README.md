# Course decision records

Record uncertain premises and how to check them in [SET assumptions](../assumptions/README.md).
Record given limits and link derived constraints to their premises in [SET constraints](../constraints/README.md).
Use a course decision record (CDR) to explain which option we chose, what it costs and when to reconsider it.

| Course decision                                                                               | Status                                      |
| --------------------------------------------------------------------------------------------- | ------------------------------------------- |
| [CDR-001 — Deploy to staging from source over SSH](cdr/CDR-001.md)                            | Accepted for practice labs                  |
| [CDR-002 — Evaluate Lecture Polls](cdr/CDR-002.md)                                            | Application suitability under evaluation    |
| [CDR-003 — Evaluate supplied repairs](cdr/CDR-003.md)                                         | Current exam direction                      |
| [CDR-004 — Allocate lab time](cdr/CDR-004.md)                                                 | Provisional schedule                        |
| [CDR-005 — Use a staff-prepared incident even when the cause is known](cdr/CDR-005.md)        | Revised exam direction                      |
| [CDR-006 — Make working source, fault changes and repairs available together](cdr/CDR-006.md) | Labs and exam                               |
| [CDR-007 — Check individual reasoning in a live defense](cdr/CDR-007.md)                      | Current exam direction, capacity unverified |
| [CDR-008 — Conduct the investigation during a supervised lab](cdr/CDR-008.md)                 | Current exam direction, timing unverified   |
| [CDR-009 — Prepare labs with independent histories](cdr/CDR-009.md)                           | Superseded by CDR-010                       |
| [CDR-010 — Keep self-contained labs in one private repository](cdr/CDR-010.md)                | Accepted                                    |
| [CDR-011 — Keep lectures in one private repository and release them steadily](cdr/CDR-011.md) | Accepted                                    |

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
[Whether to supply them](cdr/CDR-003.md) depends on what we want to assess.
[When to release them](cdr/CDR-006.md) depends on how much they reveal and the cost of a second submission.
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

Assign the next available number and save the record in `cdr/` using its ID as the filename, for example `cdr/CDR-001.md`.
When replacing a decision, retain the previous record, mark it superseded and link its successor.

Keep product architecture decision records (ADRs) in the respective product repository.
When a course decision affects a product, link to the relevant ADR by ID and include its revision in the lab release.
