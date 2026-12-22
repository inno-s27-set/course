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

See the [Week 7 walkthrough](../plans/plan/PLAN-007/README.md#teaching-links) for the corresponding activities.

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

## Teaching assumptions

The in-depth database course comes in the spring of year two.
Assume no prior SQL experience.
Use the supplied schema, queries, migrations and seed data.
ORM-specific tracing depends on the implementation and remains open.

## Proposed lesson and checks

Explain how the application and pgAdmin act as clients of PostgreSQL.
Follow one stored choice from a row through a supplied query to an API response.
In the [week 7 pilot](../curriculum/weeks.md#inspect-the-votes), compare the pgAdmin view with a lookup restricted to one poll.
Join voter IDs to the supplied account table to display names. Ask which key distinguishes two people with the same name.
After filtering, [compare SQL with the debugger](../curriculum/weeks.md#test-the-hypothesis-about-the-remaining-discrepancy).
Keep the poll fixed while grouping by choice.

| Outcome | Bloom level | Practice and individual check |
| --- | --- | --- |
| Interpret tables, rows, columns, primary keys and foreign keys | Understand | Navigate the schema in pgAdmin. Given a diagram and sample rows, identify which voter chose B in which poll. |
| Run and adapt a supplied query | Apply | Change the poll ID in a supplied filter, run it and show the matching records. |
| Explain SELECT, WHERE, JOIN and COUNT | Understand | Predict the result of a supplied query before executing it. Use a second small dataset in the quiz. |
| Explain transaction atomicity and rollback | Understand | Inspect the result of a supplied failed transaction. Predict which changes remain after rollback. |
| Use migrations and seed data | Apply | Run the provided migration and seed procedure on a disposable instance. Verify the expected schema and sample records. |
| Explain persistence | Understand | Predict which records survive container replacement with the configured volume and check the result. |

The [history join](../curriculum/weeks.md#optional-history-join) is optional.
In the full pilot, require students to run and interpret a supplied join. If timing requires supplying the joined rows, record only interpretation as practised.
Writing a join independently and repairing an incorrect join are outside the required scope.

## Week 7 paper walkthrough

These are planning estimates for a prepared first-year student, with no measured timings yet.
Begin with the [opening prompt](../curriculum/weeks.md#student-opening-prompt) on a working build. Keep all diffs available and record which decisions the student made or received.
The ordinary setup period covers starting the lab and connecting to staging.
Record delays there as well as during the investigations.

Follow the [instructor guide](../plans/plan/PLAN-007/README.md#instructor-guide) for the ten timed steps and suggested support.
The two investigations use the full 45 and 55 minutes available.
Measure both deployments, the debugger switch, the local comparison of the tally repair alone with both repairs, and the checker wait separately.
If the guided path overruns, first remove repeated setup or lookup steps and preserve both repair checks.

### Provisional outcomes after the walkthrough

Use the [five provisional outcomes](../plans/plan/PLAN-007/README.md#curriculum-inventory) to plan the pilot.
The broader topic list above includes ideas outside the required pilot.
Review [assessment coverage](../plans/plan/PLAN-007/README.md#assessment-coverage) before drawing conclusions from a passing API case.
Record any guidance during the pilot and measure TA observation time separately.
Revisit the criteria and timing after observing a first-year student.

### Week 7 live pilot prerequisites

Prepare two seeded polls, separate voter and owner sessions, a current votes view and a reproducible switch.
Provide pgAdmin, a local debugger and staging events with request IDs.
Supply independent filter and tally patches, tests, published API cases and resets for both open and closed states.

Confirm the working revision passes the published cases before introducing the two teaching faults in the lab copy.
Run the faulty build, each repair alone and both together against the same cases.
Then have a first-year student follow the two repairs in sequence on the lab VM.
Measure time and staff help, including recovery from a failed step.
An instructor dry run can check the instructions and fixtures before the student trial.
Record official submission time only once the checker is available.

## Candidate extension — Check a stated rule against stored records

> **Example — Lecture Polls.**
> Suppose the lab requires a closing time for every closed poll.
> An open poll and a closed poll both lack that value. Only the closed poll violates the rule.
> The records establish an inconsistency. Inspect the write path to explain its cause.
> By contrast, correctly stored choices A and B can still produce a faulty tally of 2/0.
