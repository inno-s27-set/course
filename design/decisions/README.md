# Decision records

Record limits and assumptions in the [SET constraint register](../constraints.md).
Use a course decision to explain which option we chose, what it costs and when to reconsider it.

| Course decision | Status |
| --- | --- |
| [C001 — Deploy to staging from source](C001-staging.md) | Accepted for practice labs |
| [C002 — Independent investigation](C002-investigation.md) | Current exam direction. The polling application and exam logistics need a pilot. |
| [C003 — Target competencies](C003-competencies.md) | Independent diagnosis and verification. How much code students write in labs remains open. |

Course staff maintain product ADRs with the application and include the relevant revision in each lab release.
Debugging Gym maintains the [product ADR template](../../debugging-gym/docs/architecture/README.md#record-template) and [ADR-006 on browser sessions](../../debugging-gym/docs/architecture/adr/ADR-006.md), which supersedes the [course draft P001](P001-sessions.md).

Use stable identifiers to connect records when a course simplification affects a product decision.
When replacing a decision, retain the previous record, mark it superseded and link its successor.

In lecture, ask students to identify the problem, explain one cost of the chosen option and compare the alternatives against a supplied criterion.
Students read the records and need no ADR writing assignment.
