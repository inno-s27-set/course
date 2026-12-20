# Course decision records

Record uncertain premises and how to check them in [SET assumptions](../assumptions.md).
Record given limits and link derived constraints to their premises in [SET constraints](../constraints.md).
Use a course decision record (CDR) to explain which option we chose, what it costs and when to reconsider it.

| Course decision | Status |
| --- | --- |
| [CDR-001 — Deploy to staging from source](cdr/CDR-001.md) | Accepted for practice labs |
| [CDR-002 — Independent investigation](cdr/CDR-002.md) | Current exam direction. The polling application and exam logistics need a pilot. |
| [CDR-003 — Why supply competing repairs?](cdr/CDR-003.md) | Diagnosis and evaluation of competing repairs. How much code students write in labs remains open. |
| [CDR-004 — Lab time and grading baseline](cdr/CDR-004.md) | Working allocations pending the exam pilot. |

Assign the next available number and save the record in `cdr/` using its ID as the filename, for example `cdr/CDR-001.md`.
When replacing a decision, retain the previous record, mark it superseded and link its successor.

Keep product architecture decision records (ADRs) in the respective product repository.
When a course decision affects a product, link to the relevant ADR by ID and include its revision in the lab release.

In lecture, ask students to identify the problem, explain one cost of the chosen option and compare the alternatives against a supplied criterion.
Students read the records and need no ADR writing assignment.
