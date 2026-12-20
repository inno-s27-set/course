# Database inspection

## Members

- [OP-005 · Browse stored rows](../operations/op/OP-005.md)
- [OP-001 · Execute a read-only SQL query](../operations/op/OP-001.md)

## Worked example

Before [EX-006](../exercises/ex/EX-006.md), predict both counts for poll 17.
Ana and Ben start on A. When Ana changes to B, A should fall from two to one and B should rise from zero to one.

Use a proposed read-only view with one current choice per poll and voter.
With other writes paused, refresh the rows in a separate session after the change commits.

| Poll | Voter ID | Before | After |
| --- | --- | --- | --- |
| 17 | Ana | A | B |
| 17 | Ben | A | A |
| 18 | Ana | A | A |

Run the supplied lookup before and after. Group the returned rows by choice, counting an absent choice as zero.

```sql
SELECT voter_id, choice FROM current_votes WHERE poll_id = 17 ORDER BY voter_id;
```

Repeat the lookup with `poll_id = 18` before and after the switch. Verify that Ana still has A there. Keep this control row out of both poll 17 counts.

Ben accounts for the remaining A. Ana contributes only B. Omitting the poll filter would add an unrelated A.
What if the table retains every change? Use the documented latest accepted version per poll and voter before grouping.
Without a reliable order, ask for a current-state view. Counting distinct voters within each historical choice would count Ana twice.

The [Week 7 walkthrough](../weeks/WEEK-07/README.md#teaching-links) keeps all submission attempts.
A fourth attempt for X leaves its two distinct students unchanged. That exercise checks identity and scope, while the vote proposal also needs the current choice.

## Earlier teaching material

[Browse stored rows](../operations/op/OP-005.md).

For the [Lecture Polls project](../course-decisions/cdr/CDR-002.md#teaching-project), compare the stored choices for the same poll before and after Ana switches from A to B.
Explain which record determines Ana’s contribution and why Ben’s vote still counts for A.

[Execute a read-only SQL query](../operations/op/OP-001.md).

## What does running a SQL script demonstrate?

Apply the [competency inclusion rules](../competencies/README.md#when-to-add-a-competency) to the decision left to the student.

- **Follow instructions.**
  Run a supplied script against the specified database and show its output.
  Record execution as practice, even if the student needed no help.
- **Inspect stored state ([CMP-012](../competencies/cmp/CMP-012.md)).**
  Supply a read-only lookup for another voter.
  Ask whether Ana’s switch persisted.
  The student chooses the poll and voter, adapts the filters and shows A before the switch and B afterward.
  A successful query for Ben leaves the question open.
- **Diagnose a discrepancy ([CMP-003](../competencies/cmp/CMP-003.md)).**
  If the display still credits Ana with A, the stored B weighs against a lost write.
  Ask the student to distinguish a stale read from a counting error by following the value into and out of the function that counts votes.
  The row alone cannot identify the fault.

The [exam pilot](../assessment/assessment.md#individual-evidence-in-the-exam-pilot) permits other evidence sources.
To assess CMP-012 for everyone, each variant would need a storage question and a marker would need to check each student’s selection, observations and interpretation.
The current pilot reserves no time for that additional requirement.

## Earlier submission examples

The in-depth database course comes in the spring of year two.
Assume no prior SQL experience.
Use the supplied schema, queries, migrations and seed data.
ORM-specific tracing depends on the implementation and remains open.

## Proposed lesson and checks

Explain how the application and pgAdmin act as clients of PostgreSQL.
Follow one stored submission from a row through a supplied query to an API response.
In the [week 7 pilot](../curriculum/weeks.md#inspect-the-submissions), students first count students by hand in the pgAdmin table view.
They then run a supplied query and adapt its filter to reproduce their selection of submissions for one exercise.
Show how a foreign key in a submission matches the primary key of a student.
Students run a supplied `JOIN` with the same exercise filter and explain why a student’s name appears once per attempt.
Use a quiz variant with two students who share a name to check which identifier determines the count.
After the first repair, students [compare both SQL counts and inspect the service in the debugger](../curriculum/weeks.md#test-the-hypothesis-about-the-remaining-discrepancy).
Keep the same exercise filter for both aggregates so only the counting rule changes.

| Outcome | Bloom level | Practice and individual check |
| --- | --- | --- |
| Interpret tables, rows, columns, primary keys and foreign keys | Understand | Navigate the schema in pgAdmin. Given a diagram and sample rows, identify which student submitted to which exercise. |
| Run and adapt a supplied query | Apply | Change the exercise ID in a supplied filter, run it and show the matching records. |
| Explain SELECT, WHERE, JOIN and COUNT | Understand | Predict the result of a supplied query before executing it. Use a second small dataset in the quiz. |
| Explain transaction atomicity and rollback | Understand | Inspect the result of a supplied failed transaction. Predict which changes remain after rollback. |
| Use migrations and seed data | Apply | Run the provided migration and seed procedure on a disposable instance. Verify the expected schema and sample records. |
| Explain persistence | Understand | Predict which records survive container replacement with the configured volume and check the result. |

The [history join repair](../curriculum/weeks.md#optional-history-join) is optional.
Require students to run and interpret a supplied join.
Writing a join independently and repairing an incorrect join are outside the required scope.

## Week 7 paper walkthrough

These are planning estimates for a prepared first-year student, with no measured timings yet.
Use the [student instructions](../curriculum/weeks.md#week-7-example-to-pilot) and start with the faulty build on staging.
The ordinary setup period covers starting the lab and connecting to staging.
Record delays there as well as during the investigations.

Follow the [instructor guide](../weeks/WEEK-07/README.md#instructor-guide) for the ten timed steps and suggested support.
The two investigations use the full 45 and 55 minutes available.
Measure both deployments, the debugger switch and the checker wait separately.
If the guided path overruns, first remove repeated setup or lookup steps and preserve both repair checks.

### Provisional outcomes after the walkthrough

Use the [five provisional outcomes](../weeks/WEEK-07/README.md#curriculum-inventory) to plan the pilot.
The broader topic list above includes ideas outside the required pilot.
Review [assessment coverage](../weeks/WEEK-07/README.md#assessment-coverage) before drawing conclusions from a passing API case.
Record any guidance during the pilot and measure TA observation time separately.
Revisit the criteria and timing after observing a first-year student.

### Week 7 live pilot prerequisites

These prerequisites apply only to the earlier week 7 submission-counting study.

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
