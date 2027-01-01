# Evaluate evidence for a repair

Use these Lecture Polls cases to rehearse investigations and prepare fixtures.
Check the [weekly plans](../plans/README.md) for scheduled operations and individual checks.
Proposals and changed cases here carry no additional teaching time or assessment credit.

- [Expose a test that misses a vote change](#expose-a-test-that-misses-a-vote-change)
- [Match a request to its recorded events](#match-a-request-to-its-recorded-events)
- [Decide whether the results meet a latency target](#decide-whether-the-results-meet-a-latency-target)

## Expose a test that misses a vote change

Student reading and examples in [Checking results and measuring time](../../wiki/testing.md).
Worked investigation in [A fast download with the wrong file](../../wiki/examples/wrong-file.md).

### Worked example — Expose a test that misses a vote change

In [the assertion comparison](#proposal--compare-two-checks-for-an-ignored-change), start each run with only Ana and Ben on A.
While voting is open Ana changes to B.
Close voting and read the tally.
Before running either supplied case, predict which faulty result can pass each [test oracle](../../wiki/testing.md#test-oracle).
Run each test on the latest-choice and ignored-change variants, for four runs in all.
Use the appended-vote row as a prediction only.

| Implementation                     | Final (A, B) | A + B equals 2 | (A, B) equals (1, 1) |
| ---------------------------------- | ------------ | -------------- | -------------------- |
| Latest choice counts               | (1, 1)       | Pass           | Pass                 |
| Change ignored                     | (2, 0)       | Pass           | Fail                 |
| New vote appended and both counted | (2, 1)       | Fail           | Fail                 |

The total stays at two even when the change is ignored.
The pair checks both the loss from A and the gain for B.
Keep the actions and initial state identical.
Record the revision, selected test, expected value (total or pair) and observed value for each run.
If a test skips or setup fails, record that separately.
Neither result shows that the assertion caught the defect.

What if the implementation changes Ben’s vote instead of Ana’s?
Both tests pass.
Ask what a [lookup by poll and voter](../delivery/trace-vote.md#find-the-changed-row-and-explain-both-counts) would need to show.
Ana should have B and Ben should have A.
Trying this extension requires [identifiable vote retrieval](../plans/plan/PLAN-07/brief.md#exlab-07ex-02), which the [pilot](../delivery/full-pilot.md) still lacks.

[Week 7](../plans/plan/PLAN-07/evidence.md#teaching-links) uses a local comparison of two tally functions.
[The Week 7 candidate comparison](../plans/plan/PLAN-07/evidence.md#assessment-coverage) asks which pair exposes an incorrect even split and why checking only the total misses it.
[Week 8](../plans/plan/PLAN-08/README.md) asks what a green workflow establishes.
Use the [public practice repairs](../assessment/grading.md#lecture-polls-practice-example) in the 70-minute investigation.
Budget 40 minutes for the assertion, browser replay and workflow check and 30 for a local comparison.
Give students the two patches without the answer table.
Have them predict a case that separates the patches before running each from the same clean starting revision.
Keep Ben on A and reset before each sequence.
Verify the selected repair on the reported switch and a no-switch control.
If time runs short, supply the browser trace and CI reports and retain the independent comparison.

### Choose a check and explain its limits

| Check       | Proposed practice in Lecture Polls                                                                                                       | Limit to identify                                |
| ----------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| Unit        | Run a counting rule on supplied in-memory records.                                                                                       | The database query may return different records. |
| Integration | Run the repository against a seeded database.                                                                                            | The service may request the wrong poll.          |
| API         | Request the count for one poll and compare the response with the fixture.                                                                | The page may render another field.               |
| End-to-end  | Change a vote, close voting and inspect both counts through the browser.                                                                 | Other workflows remain untested.                 |
| Regression  | Run a supplied changed-vote case before and after the patch.                                                                             | A different counting defect can still pass.      |
| Load        | Run the [results check](../delivery/evaluate-evidence.md#decide-whether-the-results-meet-a-latency-target) under the specified workload. | Higher loads remain untested.                    |
| Smoke       | Check that the deployed version starts and serves a known page.                                                                          | The voting workflow may still fail.              |

Teach these as overlapping descriptions.
One API test can exercise real component integration and guard against a regression.
Illustrate stress and cross-browser testing in lecture only.

### Coverage demonstration

Assume a voter may change a choice only while voting is open and the requested choice belongs to the poll.
This faulty implementation ignores the second condition.

```python
def can_vote(is_open, valid_choice):
    allowed = False
    if is_open:
        allowed = True
    return allowed
```

A valid choice in an open poll exercises every executable line.
A valid choice in a closed poll also tests the false branch and is correctly rejected.
An invalid choice in an open poll exposes the defect despite full branch coverage.

Show the three runs in sequence.
Ask which requirement remains unchecked after the second run and why the coverage report cannot answer it.
Distinguish the fraction of executable lines visited from the fraction of possible branch outcomes taken.
Some tools display a combined percentage, so show the individual counts.
See the [coverage.py branch measurement guide](https://coverage.readthedocs.io/en/latest/branch.html).

### Proposal — Compare two checks for an ignored change

Retain the four-run [assertion comparison](../competencies/cmp/evaluate-check.md) for Week 8 review.
It leaves workflow and browser coverage open.

Proposed exercise.
Predict and demonstrate which supplied checks detect an ignored switch.
Explain a remaining blind spot.

#### Practise

Run the supplied tests on both correct and faulty variants and compare their [oracles](../../wiki/testing.md#test-oracle).

#### Required capabilities

Reset two voters between runs.
Run total and per-choice assertions separately on correct and ignored-switch implementations.
Report expected and actual values for all four combinations and distinguish failure from skipped execution.
Check [local test execution](../delivery/full-pilot.md#test-execution).
See the [pilot assessment](../delivery/full-pilot.md) before scheduling.

#### Constraints

Use the [investigation budget](../constraints/con/investigation-time.md) to limit the case to one poll.

## Match a request to its recorded events

Student reading and examples in [Following requests through telemetry](../../wiki/observability.md).
Worked investigation in [A greenhouse at 20 °F](../../wiki/examples/wrong-temperature.md).

### Worked example — Match a request to its recorded events

In [the request trace](#proposal--correlate-a-changed-vote-with-a-handler-event), Ana and Ben both chose A in poll 17.
Predict the result when Ana switches to B.
Each choice should now have one vote.
Suppose two successful vote requests reach the same path in the same second.
Ana’s browser shows poll 17, choice B and response request ID `r8`.
The application records handler entry for `r7` and `r8`.
Which event belongs to her change?

Match `r8` in the same deployment.
The handler saw that request.
It could still roll back.
With other writes paused, compare committed reads from a separate database session before and after the request.
For poll 17, Ana’s current choice should move from A to B while Ben’s stays A.
This establishes the stored change at read time.
Survival across replacement needs a [separate test](../plans/plan/PLAN-03/brief.md#exlab-03ex-03).

What if neither response carries an ID?
Time, path and status leave the two events ambiguous.
Repeat in isolation or obtain a shared identifier before attributing either event.

[Week 4](../plans/plan/PLAN-04/activities.md#activity-schedule) practises only the isolated, read-only version in [the staging investigation](../plans/plan/PLAN-04/brief.md#exlab-04ex-02).
The guided probe and retest share the [Week 4 route demonstration](../plans/plan/PLAN-04/evidence.md#assessment-coverage) with Networking.
They establish application reachability.
The vote investigation remains a proposal.

### Teaching notes

For the [Lecture Polls project](../course-decisions/cdr/evaluate-lecture-polls.md#teaching-project), match the browser request for a changed vote to a server event for the same request.
Ask what additional evidence would show that the change persisted.

Assume a modular FastAPI backend for this lab.
A call between modules can occur inside one process.
Draw process boundaries explicitly so students can distinguish a module call from a network request.

Course staff implement instrumentation in the Lecture Polls lab build and supply telemetry configuration, example queries and dashboard configuration.
Show one instrumented operation in the source and its corresponding event in OpenObserve.
Students only need to recognize where the observation came from.
Students use OpenObserve to investigate staging behavior.
Importing a dashboard is an optional setup exercise.
Introduce the purpose of alerts in lecture only.

### Introducing OpenObserve

- **Week 1** — The instructor shows a vote change and its recorded event during the opening demonstration.
  Students do not need to set up the viewer.
- **Week 3** — Use `docker compose logs` for the application service during timeout recovery.
  Identify the process that wrote the message.
- **Week 4** — Students first use OpenObserve through the [staging SSH tunnel](../delivery/verify-release.md#staging-access-paths).
  Use a prepared view to [compare VM and laptop requests](../delivery/verify-release.md#locate-a-failed-connection-from-the-laptop) before and after the binding repair.
  Explain how the service’s messages reach the viewer.
  Time the tunnel and comparison within the 35-minute investigation and repeat the checks within the 30-minute repair period.
- **Week 5** — Copy a request ID from the browser response and insert it into a supplied search.
  Match the access failure to the corresponding backend event.
- **Weeks 6–8** — Compare a staging event with its logging statement and local debugger observations, trace the records behind a count and investigate a failed browser journey.
  Use the same revision and reproduce the action on staging before drawing conclusions from staging logs.
- **Week 9** — Compare attempts, evaluate dashboard counts and interpret a trace and a load report.

Staff should verify log ingestion on the staging VM before week 4 and provide response and log request IDs from week 5.
If a fresh event is missing, check the selected stream, time window and ingestion delay before concluding the request never arrived.

### Guidance in week 9

Use the [closed-poll workload and report](../delivery/evaluate-evidence.md#decide-whether-the-results-meet-a-latency-target) for the final 25 minutes.
Supply the dispatch log with the report.
Editing a setting alone cannot establish the load that ran.

In the first request comparison, guide students through selecting the staging stream, setting the time range and filtering by the successful request’s ID.
Include the query in the guide and show how to match the result to the response.

For the second request, give only the symptom and the question.
The results request times out.
Use a client that records a distinct ID before each attempt and a service that logs that same ID on receipt.
A timeout can leave the client without response headers.
A receipt event establishes arrival but leaves completion unresolved.
Which observation first distinguishes this attempt from the successful one, and what would you check next?

If the evidence suggests a stale deployment or stopped service, expect students to choose and perform the relevant Git or Docker checks using earlier practice.
Offer the following observations as optional hints in the task guide.

A missing record alone cannot establish that an operation never occurred.
Ask students to check the environment, filters, time range and whether the application emits the event.

### Proposal — Correlate a changed vote with a handler event

Retain for [request tracing](../competencies/cmp/trace-behavior.md) when overlapping requests have distinct IDs and independent commit evidence.

Proposed exercise.
Identify which of two events belongs to Ana’s change and show separately whether the change committed.

#### Assume

Use a supplied read-only query in a separate session.

#### Practise

Find the matching event and justify the match when timestamps coincide.

#### Required capabilities

Send two requests to the same path within one second.
Match each distinct response ID to exactly one handler entry in the isolated stream.
Independently read the latest choice by poll and voter before and after the switch.
Distinguish absence from failed access.
See the [pilot assessment](../delivery/full-pilot.md) before scheduling.

#### Constraints

Use the [investigation budget](../constraints/con/investigation-time.md) to limit the case to one poll.

## Decide whether the results meet a latency target

Student reading and examples in [Evaluating quality claims](../../wiki/quality.md).
Worked investigation in [A fast download with the wrong file](../../wiki/examples/wrong-file.md).

### Worked example — Decide whether the results meet a latency target

[The latency proposal](#proposal--judge-a-results-latency-claim) sets a performance target for Lecture Polls.
The [pilot requirement](https://github.com/inno-s27-set/lecture-polls/blob/f9eedfdcff5dd70ed924a7c375bc11b76ab4686d/docs/quality-requirements/QR-001.md) concerns analysability.
The numbers below are illustrative and need rehearsal.

Use a named build on an isolated course VM and a separate client on the university network.
Seed a closed poll with five votes for each of A and B.
Rotate through ten signed-in student sessions, dispatching one results request every 100 ms regardless of previous completions.
Warm up for ten seconds at this rate, then measure for 100 seconds.
Each session starts one request per second.
Exclude warm-up traffic.
Disable retries and caching.
Use a one-second timeout and count every measured start, including attempts still pending when scheduling stops.
Wait for final outcomes.
Compare actual dispatch times and session IDs with the schedule.
Ten simultaneous starts each second give the same total but test a different workload.
If the client missed starts or lost records, the workload remains unverified.

Predict the minimum passing count.
At least 99% of the 1,000 attempts must return HTTP 200 with the correct poll and tally within 500 ms inclusive.
Measure from client dispatch through receipt of the complete body.
This includes the network and excludes browser rendering.
Count each attempt once.
A timeout, error, wrong body or late completion earns no success.

| Illustrative outcome         | Attempts |
| ---------------------------- | -------: |
| Correct and timely           |      989 |
| Correct but late             |        6 |
| HTTP errors                  |        2 |
| Timely 200 with wrong counts |        1 |
| Timeout                      |        2 |

The run misses the required 990 by one.
Dropping timeouts would give 989/998, a misleading pass.
What if the same report timed only the handler?
Even 1,000 fast handler calls would leave client latency unresolved.

[Week 9](../plans/plan/PLAN-09/README.md) provides a report for interpretation.
Running the poll test remains a proposal.
The [Week 7 test runs](../plans/plan/PLAN-07/evidence.md#teaching-links) practise test execution on functional cases only.

### Proposed lab

Illustrative requirement Q1 applies to the supplied lab VM, seeded dataset and specified build.
With 20 simulated users polling for five minutes after warm-up, at least 99% of all results requests must return HTTP 200 within 500 milliseconds.
Timeouts count as failures.
Use client-observed elapsed time.
Test the load and thresholds on the course VM before adopting these numbers.

1. Inspect a passing single-user functional test and identify exactly what it checks.
   Explain why the result leaves Q1 unresolved.
2. Locate and run the supplied Q1 test.
   Check the target, build, dataset, user count, duration and completion status before reading the summary.
3. Compare the number of timely successful responses to all attempts.
   Record the verdict and cite the run and counts.
4. If the lab announces a performance defect, apply the supplied patch and repeat under the same conditions.
   State which claim the new run supports and one user experience it leaves unmeasured.

The VM check establishes a completed run.
Use a changed report in the individual quiz to check interpretation independently.

### Quiz calibration

For each report, choose the strongest supported conclusion about Q1 and the reason.
Assume all unspecified conditions match Q1.

| Supplied report                                                                   | Marking key                                                   |
| --------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| 9,900 of 10,000 attempts returned HTTP 200 within 500 ms.                         | Meets Q1 in this run. Exactly 99% qualifies.                  |
| 9,890 of 10,000 met both conditions. All other requests were successful but slow. | Fails Q1 in this run. HTTP success alone is insufficient.     |
| All requests met both conditions with two simulated users.                        | Insufficient evidence. The required load was never exercised. |

A single passing run supports a statement about the measured conditions.
It cannot establish that the system will always meet the threshold in production.

See [testing and analysis](../delivery/evaluate-evidence.md#expose-a-test-that-misses-a-vote-change) for checkpoint defenses and coverage.

### Proposed patch review exercise

Use the existing counting lab to practice evaluating an agent's claim without requiring a live agent.
Label the following statement as a simulated response under review.
The course requirements, supplied patch and tests remain trustworthy.

> **Example — Lecture Polls, simulated claim.**
> I fixed the tally after a changed vote.
> The passing test also proves that votes in other polls cannot affect this result.

1. Inspect the patch.
   Ana and Ben vote A in poll 17, then Ana changes to B.
   Predict both counts.
2. Run the supplied regression test.
   A result of 1/1 supports the switch for this input.
3. Add Ana’s A in poll 18 on a fresh fixture.
   Predict the result for 17 before rerunning.
   If poll 17 now shows 2/1, the calculation includes the unrelated A.

A single-poll test cannot establish isolation between polls.
A correct patch can come with an overstated explanation.

For the closed-book quiz, show a different claim and the full test inputs.
Ask which conclusion the run supports and which supplied case would test the missing condition.

### Instructor example — A requirement changes

Spend about five minutes of the week 7 counting case on this example.
Show the records from two releases side by side.
The following IDs and release history are illustrative.
Students read the prepared records.
Creating, deprecating and maintaining requirements remains outside the assessed SET scope.

| ID  | Requirement                                                  | Status in release 2   | Related evidence                             |
| --- | ------------------------------------------------------------ | --------------------- | -------------------------------------------- |
| R12 | Count every accepted choice in the poll.                     | Superseded by R19     | T12 expects A=2, B=1.                        |
| R19 | Count only the latest accepted choice per voter in the poll. | Active from release 2 | Change C7, PR 24 and T19 expecting A=1, B=1. |

1. Show where the course stores the versioned requirements alongside the project.
   Open the release 1 revision, where R12 was active.
2. Explain the reason for C7.
   Students should be able to change their minds without gaining another vote.
3. Show the release 2 change adding R19, marking R12 as superseded and linking the old and new records.
   If a rule is deprecated before retirement, record when it still applies and when its replacement takes effect.
4. Follow R19 to the acceptance example, implementation change and test result for the deployed revision.
   Ana and Ben vote A, then Ana switches to B.
   Which expected result belongs to each release?

The old test can correctly describe release 1 and give the wrong verdict for release 2.
Checking a requirement therefore starts with identifying which version applies.
No extra graded deliverable is needed.

### Proposal — Judge a results latency claim

Retain for [quality evaluation](../competencies/cmp/judge-compliance.md).
Use report interpretation only until the workload is rehearsed.

Proposed exercise.
Compare the completed workload with the [proposed target](#decide-whether-the-results-meet-a-latency-target), classify all attempts and defend a verdict limited to that run.

#### Practise

Run a supplied test and verify the [measurement boundary](../../wiki/testing.md#measurement-boundary), build, seed, rate, duration and failures in its report.

#### Required capabilities

Compare planned starts with unique attempts.
Capture dispatch, completion or timeout, status and body validation.
Include a late reply, wrong result and timeout.
Flag missing starts or incomplete reports before computing the success fraction.
Rehearse the [runner and VM](../delivery/full-pilot.md#timed-results).
See the [pilot assessment](../delivery/full-pilot.md) before scheduling.

#### Constraints

Use only an isolated [course VM](../constraints/con/staging-vm-resources.md) on the [university network](../constraints/con/deployment-access.md).
Until staff rehearse execution, use a supplied report for interpretation only.
It cannot show that students ran the test.

### Compare the claims behind a passing check

Use one change for the formatter, linter, type checker and regression test.
Ask which result could reveal a wrong count that still has the expected type.
Have the student run a named check and explain a changed diagnostic.
A passing CI run alone gives no evidence about who can run the check.

> **Example — Lecture Polls.**
> A proof that non-owners cannot close polls also holds if the application denies access to everyone.
> Ask which property would establish that an owner can close an open poll.

The [Dafny guide](https://dafny.org/dafny/OnlineTutorial/guide) provides instructor background.
Students need no verifier setup.
