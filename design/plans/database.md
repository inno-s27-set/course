# Database inspection

Student reading and examples in [Identifying rows and tracking changes](../../wiki/database.md).
Worked investigation in [A meal change with the right total](../../wiki/examples/meal-counts.md).

## Worked example

Before [Lab 07 exercise 2](plan/PLAN-07/brief.md#exlab-07ex-02), predict both counts for poll 17.
Ana and Ben start on A.
When Ana changes to B, A should fall from two to one and B should rise from zero to one.

Use a proposed read-only view with one current choice per poll and voter.
With other writes paused, refresh the rows in a separate session after the change commits.

| Poll | Voter ID | Before | After |
| ---- | -------- | ------ | ----- |
| 17   | Ana      | A      | B     |
| 17   | Ben      | A      | A     |
| 18   | Ana      | A      | A     |

Run the supplied lookup before and after.
Group the returned rows by choice, counting an absent choice as zero.

```sql
SELECT voter_id, choice FROM current_votes WHERE poll_id = 17 ORDER BY voter_id;
```

Repeat the lookup with `poll_id = 18` before and after the switch.
Verify that Ana still has A there.
Keep this control row out of both poll 17 counts.

Ben accounts for the remaining A.
Ana contributes only B.
Omitting the poll filter would add an unrelated A.
What if the table retains every change?
Use the documented latest accepted version per poll and voter before grouping.
Without a reliable order, ask for a current-state view.
Counting distinct voters within each historical choice would count Ana twice.

See the [Week 7 walkthrough](plan/PLAN-07/README.md#teaching-links) for the corresponding activities.

## What does running a SQL script demonstrate?

Apply the [competency inclusion rules](../competencies/README.md#when-to-add-a-competency) to the decision left to the student.

- **Follow instructions.**
  Run a supplied script against the specified database and show its output.
  Record execution as practice, even if the student needed no help.
- **Inspect stored state ([CMP:inspect-stored-state](../competencies/cmp/inspect-stored-state.md)).**
  Supply a read-only lookup for another voter.
  Ask whether Ana’s switch persisted.
  The student chooses the poll and voter, adapts the filters and shows A before the switch and B afterward.
  A successful query for Ben leaves the question open.
- **Diagnose a discrepancy ([CMP:diagnose-discrepancy](../competencies/cmp/diagnose-discrepancy.md)).**
  If the display still credits Ana with A, the stored B weighs against a lost write.
  Ask the student to distinguish a stale read from a counting error by following the value into and out of the function that counts votes.
  The row alone cannot identify the fault.

The [exam pilot](../assessment/assessment.md#individual-evidence-in-the-exam-pilot) permits other evidence sources.
To assess CMP:inspect-stored-state for everyone, each variant would need a storage question and a marker would need to check each student’s selection, observations and interpretation.
The current pilot reserves no time for that additional requirement.

## Teaching assumptions

The in-depth database course comes in the spring of year two.
Assume no prior SQL experience.
Use the supplied schema, queries, migrations and seed data.
ORM-specific tracing depends on the implementation and remains open.

## Proposed lesson and checks

Explain how the application and pgAdmin act as clients of PostgreSQL.
Follow one stored choice from a row through a supplied query to an API response.
In the [week 7 pilot](../curriculum/week-7.md), use pgAdmin in the lecture and psql for the local lookup.
Join voter IDs to the supplied account table to display names.
Ask which key distinguishes two people with the same name.
After filtering, compare SQL with the read-only replay.
Keep the poll fixed while grouping by choice.

| Outcome                                                        | Bloom level | Practice and individual check                                                                                          |
| -------------------------------------------------------------- | ----------- | ---------------------------------------------------------------------------------------------------------------------- |
| Interpret tables, rows, columns, primary keys and foreign keys | Understand  | Navigate the schema in pgAdmin. Given a diagram and sample rows, identify which voter chose B in which poll.           |
| Run and adapt a supplied query                                 | Apply       | Change the poll ID in a supplied filter, run it and show the matching records.                                         |
| Explain SELECT, WHERE, JOIN and COUNT                          | Understand  | Predict the result of a supplied query before executing it. Use a second small dataset in the quiz.                    |
| Explain transaction atomicity and rollback                     | Understand  | Inspect the result of a supplied failed transaction. Predict which changes remain after rollback.                      |
| Use migrations and seed data                                   | Apply       | Run the provided migration and seed procedure on a disposable instance. Verify the expected schema and sample records. |
| Explain persistence                                            | Understand  | Predict which records survive container replacement with the configured volume and check the result.                   |

The [history join](../curriculum/weeks.md#optional-history-join) is optional.
In the full pilot, require students to run and interpret a supplied join.
If timing requires supplying the joined rows, record only interpretation as practised.
Writing a join independently and repairing an incorrect join are outside the required scope.

## Week 7 paper walkthrough

These are planning estimates for a prepared first-year student, with no measured timings yet.
Follow the [instructor guide](plan/PLAN-07/README.md#instructor-guide) for nine timed activities.
The working trace uses 45 minutes.
The read-only replay and candidate comparison use 30 and 25 minutes respectively.
Record setup time separately, then measure each reset and the help needed to complete each activity.
Save the unaided prediction, filters and last step before giving a hint.

### Provisional outcomes after the walkthrough

Use the [weekly learning outcomes](plan/PLAN-07/README.md#weekly-learning-outcomes) to plan the pilot.
The broader topic list above includes ideas outside the required pilot.
Review [assessment coverage](plan/PLAN-07/README.md#assessment-coverage) before drawing conclusions from a passing API case.
Record any guidance during the pilot and measure TA observation time separately.
Revisit the criteria and timing after observing a first-year student.

### Week 7 live pilot prerequisites

Use the [Lab 07 brief](plan/PLAN-07/brief.md) to check the working trace and both local replays.
Record any mismatch against the pinned exercise and repeat with a fresh fixture.

The following prerequisites belong to the [unscheduled sequential repair proposal](#proposal--separate-a-poll-filter-fault-from-a-tally-fault).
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
> An open poll and a closed poll both lack that value.
> Only the closed poll violates the rule.
> The records establish an inconsistency.
> Inspect the write path to explain its cause.
> By contrast, correctly stored choices A and B can still produce a faulty tally of 2/0.

## Proposal — Separate a poll filter fault from a tally fault

Retain the [sequential diagnosis](../competencies/cmp/diagnose-discrepancy.md) pending separate patch, deployment and reset evidence.

Unscheduled Lab 07 draft.
See the [pilot gaps](../curriculum/week-7.md#what-the-pilot-leaves-open) before implementing the sequential repairs.

### Starting situation

Two voters chose A and one switched to B.
The same voter has an A in another poll.
The closed target poll reports three A and zero B.
Each voter’s latest choice counts once per poll.

### Goal

Find where the extra row enters the result and where a correct choice is credited to the wrong option.
Verify each repair separately.

### Decisions

Which returned row violates the requested scope?
Once the total is right, what observation would distinguish a lost choice from a calculation error?
Predict both counts before stepping through the calculation.
Decide whether the running revision matches the one tested.

### Observable result

Match the request to the foreign row and the missing predicate.
After the filter repair, show only A and B as inputs but 2/0 as output.
Identify the increment that credits B to A.
After the tally repair, repeat the switch from a fresh seed and show 1/1 with the other poll still at 1/0.

### Assume

Students can apply a supplied patch, inspect its diff and read current choices by poll and voter.

### Practise

Match the request to an event and find the query.
Compare grouped rows with the calculation.
Run the supplied tests and verify each deployment.

### Required capabilities

- Match each fresh request to a distinct event and the poll IDs and choices returned by the repository.
- Reset two voters and a second poll sharing one voter.
  After a switch, check one current choice per voter and the unchanged control poll in a separate read-only session.
- Repeat the same local input before and after each patch.
  Inspect the caller, arguments, branch and returned counts.
- Advance the checkout alone and verify the old build still serves requests.
  Check the new running ID after each deployment.

### Constraints

Fit the [investigation budget](../constraints/con/investigation-time.md) by supplying the seed, tests and two separate patches.
Keep breakpoints local so staging stays available.

### Changed case

The page still shows 3/0 after the filter test passes.
Compare the running revision and a fresh event with the tested build before deciding whether to revisit the query.
