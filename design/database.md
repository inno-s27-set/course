# Database inspection

The in-depth database course comes in the spring of year two.
Assume no prior SQL experience.
Use the supplied schema, queries, migrations and seed data.
ORM-specific tracing depends on the implementation and remains open.

## Proposed lesson and checks

Explain how the application and pgAdmin act as clients of PostgreSQL.
Follow one stored submission from a row through a supplied query to an API response.
Use a small dataset students can count by hand before introducing SQL.

| Outcome | Bloom level | Practice and individual check |
| --- | --- | --- |
| Interpret tables, rows, columns, primary keys and foreign keys | Understand | Navigate the schema in pgAdmin. Given a diagram and sample rows, identify which student submitted to which exercise. |
| Run and adapt a supplied query | Apply | Change the exercise ID in a supplied filter, run it and show the matching records. |
| Explain SELECT, WHERE, JOIN and COUNT | Understand | Predict the result of a supplied query before executing it. Use a second small dataset in the quiz. |
| Explain transaction atomicity and rollback | Understand | Inspect the result of a supplied failed transaction. Predict which changes remain after rollback. |
| Use migrations and seed data | Apply | Run the provided migration and seed procedure on a disposable instance. Verify the expected schema and sample records. |
| Explain persistence | Understand | Predict which records survive container replacement with the configured volume and check the result. |

## Candidate extension — Check a stated rule against stored records

Suppose the supplied requirement says a submission marked as finished must have a recorded completion time.
Show two records with missing completion times, one pending and one finished.
Only the finished record violates the stated rule.
The evidence establishes a stored inconsistency.
Determining how it arose requires further evidence about the write path.

Contrast this with two valid submissions by one student.
If the screen should count distinct students but counts submissions, the records can be correct while the result is wrong.
This comparison can be folded into the existing counting exercise.
It requires no constraint design or manual data repair.
