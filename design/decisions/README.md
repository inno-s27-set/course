# Course decision records

Record limits and assumptions in the [SET constraint register](../constraints.md).
Use a course decision record (CDR) to explain which option we chose, what it costs and when to reconsider it.

| Course decision | Status |
| --- | --- |
| [CDR-001 — Deploy to staging from source](CDR-001.md) | Accepted for practice labs |
| [CDR-002 — Independent investigation](CDR-002.md) | Current exam direction. The polling application and exam logistics need a pilot. |
| [CDR-003 — Target competencies](CDR-003.md) | Diagnosis and evaluation of competing repairs. How much code students write in labs remains open. |

Assign the next available number and use the record ID as the filename, for example `CDR-001.md`.
When replacing a decision, retain the previous record, mark it superseded and link its successor.

Keep product architecture decision records (ADRs) in the respective product repository.
When a course decision affects a product, link to the relevant ADR by ID and include its revision in the lab release.

In lecture, ask students to identify the problem, explain one cost of the chosen option and compare the alternatives against a supplied criterion.
Students read the records and need no ADR writing assignment.
