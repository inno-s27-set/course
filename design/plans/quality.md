# Checking quality claims

Student reading and examples in [Evaluating quality claims](../../wiki/quality.md).
Worked investigation in [A fast download with the wrong file](../../wiki/examples/wrong_file.md).

## Worked example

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

[Week 9](plan/PLAN-09/README.md) provides a report for interpretation.
Running the poll test remains a proposal.
The [Week 7 test runs](plan/PLAN-07/README.md#teaching-links) practise test execution on functional cases only.

## Teaching notes

Students interpret supplied requirements, run supplied tests and judge the evidence.
Course staff provide the requirements, tests, data and expected test conditions.
Writing quality requirements and implementing tests are outside the assessed scope of SET.

## Proposed lesson

A teacher wants students to see poll results promptly after voting closes.
Compare “the results page is fast” with a measurable requirement for the results API.
Explain what the API measurement leaves out of the teacher's experience.
Use the example to introduce performance, then contrast it with reliability during a service restart and maintainability when a counting rule changes.
Discuss why a fast isolated check is useful during development and why the team also runs a slower test under concurrent use.
Leave load generator implementation and statistical modeling outside the lesson.

## Proposed lab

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

## Agreed outcomes and proposed checks

| Outcome                                                  | Revised Bloom level | Practice                                                                      | Individual evidence                                                                                                                        |
| -------------------------------------------------------- | ------------------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| A. Explain how stakeholder expectations shape quality    | Understand          | Link the teacher's concern to delayed results.                                | Select why API latency alone leaves part of the concern unresolved.                                                                        |
| B. Recognize quality characteristics                     | Understand          | Classify examples of slow responses, failed recovery and costly code changes. | Match new scenarios to performance, reliability and maintainability.                                                                       |
| C. Distinguish testable requirements from ambiguous ones | Analyze             | Compare “fast” with Q1.                                                       | Identify which missing condition prevents a verdict.                                                                                       |
| D. Recognize contradictory requirements                  | Analyze             | Apply two access rules to the same teacher and poll.                          | Use the [poll ownership question](architecture.md#quiz-variant-on-conflicting-requirements) with changed roles.                            |
| E. Trace a test to a requirement                         | Analyze             | Map Q1 clauses to test configuration, measurements and assertions.            | Select which clause a supplied test excerpt leaves unchecked.                                                                              |
| F. Run supplied tests and interpret results              | Apply               | Run the functional and load checks against the specified instance.            | Proposed checker validates the target, configuration, completed run and submitted verdict. Check whether the runner exposes these records. |
| G. Identify limits of passing tests                      | Analyze             | Explain why the functional check can pass despite slow responses.             | Select the plausible failure that a green test would miss.                                                                                 |
| H. Judge whether evidence supports a quality claim       | Evaluate            | Give a verdict for each run and cite the criterion that decides it.           | Select a verdict and its justification for an unfamiliar report in a written quiz.                                                         |

The VM check establishes a completed run.
Use a changed report in the individual quiz to check interpretation independently.

## Quiz calibration

For each report, choose the strongest supported conclusion about Q1 and the reason.
Assume all unspecified conditions match Q1.

| Supplied report                                                                   | Marking key                                                   |
| --------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| 9,900 of 10,000 attempts returned HTTP 200 within 500 ms.                         | Meets Q1 in this run. Exactly 99% qualifies.                  |
| 9,890 of 10,000 met both conditions. All other requests were successful but slow. | Fails Q1 in this run. HTTP success alone is insufficient.     |
| All requests met both conditions with two simulated users.                        | Insufficient evidence. The required load was never exercised. |

A single passing run supports a statement about the measured conditions.
It cannot establish that the system will always meet the threshold in production.

See [testing and analysis](testing.md) for practical checks, coverage and the proposed formal verification example.

## Proposed patch review exercise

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
Assess this under quality outcome H.

## Instructor example — A requirement changes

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
Use the same example for the existing test-to-requirement outcome E.
No extra graded deliverable is needed.

## Proposal — Judge a results latency claim

Retain for [quality evaluation](../competencies/cmp/judge_compliance.md).
Use report interpretation only until the workload is rehearsed.

Proposed exercise.
Compare the completed workload with the [proposed target](#worked-example), classify all attempts and defend a verdict limited to that run.

### Practise

Run a supplied test and verify the [measurement boundary](../../wiki/testing.md#measurement_boundary), build, seed, rate, duration and failures in its report.

### Required capabilities

Compare planned starts with unique attempts.
Capture dispatch, completion or timeout, status and body validation.
Include a late reply, wrong result and timeout.
Flag missing starts or incomplete reports before computing the success fraction.
Rehearse the [runner and VM](../delivery/full-pilot.md#timed-results).
See the [pilot assessment](../delivery/full-pilot.md) before scheduling.

### Constraints

Use only an isolated [course VM](../constraints/con/staging_vm_resources.md) on the [university network](../constraints/con/deployment_access.md).
Until staff rehearse execution, use a supplied report for interpretation only.
It cannot show that students ran the test.
