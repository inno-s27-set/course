# Database inspection

The in-depth database course comes in the spring of year two.
Assume no prior SQL experience.
Use the supplied schema, queries, migrations and seed data.
ORM-specific tracing depends on the implementation and remains open.

## Proposed lesson and checks

Explain how the application and pgAdmin act as clients of PostgreSQL.
Follow one stored submission from a row through a supplied query to an API response.
In the [week 7 pilot](weeks.md#inspect-the-submissions), students first count students by hand in the pgAdmin table view.
They then run a supplied query and adapt its filter to reproduce their selection of submissions for one exercise.
Show how a foreign key in a submission matches the primary key of a student.
Students run a supplied `JOIN` with the same exercise filter and explain why a student’s name appears once per attempt.
Use a quiz variant with two students who share a name to check which identifier determines the count.
After the first repair, students [compare both SQL counts and inspect the service in the debugger](weeks.md#test-the-hypothesis-about-the-remaining-discrepancy).
Keep the same exercise filter for both aggregates so only the counting rule changes.

| Outcome | Bloom level | Practice and individual check |
| --- | --- | --- |
| Interpret tables, rows, columns, primary keys and foreign keys | Understand | Navigate the schema in pgAdmin. Given a diagram and sample rows, identify which student submitted to which exercise. |
| Run and adapt a supplied query | Apply | Change the exercise ID in a supplied filter, run it and show the matching records. |
| Explain SELECT, WHERE, JOIN and COUNT | Understand | Predict the result of a supplied query before executing it. Use a second small dataset in the quiz. |
| Explain transaction atomicity and rollback | Understand | Inspect the result of a supplied failed transaction. Predict which changes remain after rollback. |
| Use migrations and seed data | Apply | Run the provided migration and seed procedure on a disposable instance. Verify the expected schema and sample records. |
| Explain persistence | Understand | Predict which records survive container replacement with the configured volume and check the result. |

The [history join repair](weeks.md#optional-history-join) is optional.
Require students to run and interpret a supplied join.
Writing a join independently and repairing an incorrect join are outside the required scope.

## Week 7 paper walkthrough

These are planning estimates for a prepared first-year student, with no measured timings yet.
Use the [student instructions](weeks.md#week-7-example-to-pilot) and start with the faulty build on staging.
The ordinary setup period covers starting the lab and connecting to staging.
Record delays there as well as during the investigations.

| Minutes | Student action and expected observation | Likely difficulty and proposed support |
| ---: | --- | --- |
| 10 | Open X as the teacher, see four and inspect the submissions in pgAdmin. | Identify the staging database and show how to open the table. |
| 8 | Filter to X and run the supplied join. Three submissions belong to two students. | Keep the submission and student IDs visible alongside names. |
| 10 | Match the request to its event. Find the row for Y and locate the missing filter in the repository. | Reuse the week 5 search and provide the log message as a source navigation hint. |
| 12 | Apply the filter patch, test, deploy and repeat the request. The repository returns three matching rows and the dashboard shows three. | Time the build and ingestion delay. Check the deployed revision before interpreting an old result. |
| 5 | Record both counts and predict what the service does. | Accept a testable hypothesis before debugger confirmation. |
| 8 | Compare SQL results of three attempts and two students for X. | Reuse the filter and change only the aggregation. |
| 12 | Switch to the local debugger and observe the service counting three rows. | Verify the same seed data and first patch locally. Check which host the browser targets. |
| 15 | Apply the service patch, run both tests and deploy. Check X shows two and Y shows one. | Before running the two-exercise case, predict what the single-exercise test leaves untested. |
| 12 | Submit again as an existing student and verify four rows for X with counts still at two and one. Reset the fixture. | Keep the teacher and student sessions separate. Check the extra row before resetting. |
| 8 | Explain the test claim using the saved results and submit the lab for checking. | Time the checker response and any retry. Reuse the earlier test results. |

The first five rows consume 45 minutes and the rest consume 55.
There is no spare time inside either estimate.
Measure the two deployments, the debugger switch and the checker wait separately.
If the guided path overruns, first remove repeated setup or lookup steps and preserve both repair checks.

### Provisional outcomes after the walkthrough

Use the supplied schema, queries, patches and tests with the [usual lab help](reference.md#help-at-the-point-of-failure).
The outcomes share the activities above and add no scheduled minutes.
The evidence column describes what an instructor can observe during practice.
Only the [API checks and report completeness](assessment.md#week-7-counting-checks) earn lab points.

| ID | Level | Observable action and satisfactory evidence |
| --- | --- | --- |
| W7-01 | Apply | Filter the supplied query to X, run the join and identify which three submission IDs belong to which two student IDs. |
| W7-02 | Analyze | Match the request to its log and point to the repository query that admits Y. Verify the repaired result contains exactly the three submissions for X. |
| W7-03 | Analyze | Contrast both SQL counts and show in the debugger which calculation produced the displayed value. |
| W7-04 | Apply | Verify both exercise counts, show the new stored attempt and check that neither student count changed. |
| W7-05 | Evaluate | Explain why a single-exercise test cannot establish isolation and identify the comparison that tests it. |

### Week 7 live pilot prerequisites

Wait for a fully working Debugging Gym before running the live pilot.
The instructor will discuss product requirements in a separate session and then build the application.
The following checks cover the week 7 scenario only.

Verify the teacher dashboard on a known working revision with two exercises, three seeded student identities and a repeat submission path.
Store attempts in PostgreSQL and provide pgAdmin, a local debugger launch configuration and a staging deployment with request IDs and OpenObserve.
Supply the two independent patches, regression and integration tests, published API cases and a reset that restores the starting data.
The repeat submission only needs to persist an attempt for this pilot.
Executing submitted code is unnecessary for the counting investigation.

Confirm the working revision passes the published cases before introducing the two teaching faults in the lab copy.
Run the faulty build, each repair alone and both together against the same cases.
Then have a first-year student follow the two repairs in sequence on the lab VM.
Measure time and staff help, including recovery from a failed step.
An instructor dry run can check the instructions and fixtures before the student trial.
Record official submission time only once the checker is available.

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
