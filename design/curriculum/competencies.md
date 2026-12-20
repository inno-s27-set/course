# SET target competencies

By the end of SET, each student should be able to **independently evaluate a familiar system against supplied quality criteria, judge whether the checks support that evaluation, diagnose faults and justify which change, if any, to make**.

## Conditions for independent work

Students know the application and its ordinary behavior from practice.
In the [Lecture Polls project](../course-decisions/cdr/CDR-002.md#teaching-project), they first explain why changing a vote moves one count between choices while the total stays the same.
They investigate an unfamiliar problem with access to requirements, documentation, conventional development tools, tests and candidate patches.
Each student chooses what to inspect, predicts what they expect to observe and defends their conclusions without AI assistance or another person supplying those decisions.
The [individual exam](../assessment/exam.md) supplies the patches.
In labs, students [adapt supplied checks](../delivery/independent-work.md#what-students-change) and explain why the evidence matters.

Use the records below to review expected performance and the evidence that would demonstrate it.
The dependencies describe which skills an investigation draws on.
CMP-005 and CMP-006 are proposed learning outcomes.
[CDR-003](../course-decisions/cdr/CDR-003.md) explains the choice of targets.
The [Software Project examples](swp-evidence.md) come from 2026 and illustrate where students might use these skills.

## CMP-001

### Reproduce a discrepancy

Given a report of unexpected behavior, the student can show when the system departs from a requirement.

- State the expected result and identify the requirement that supports it.
- Record the starting state, input and observed result so a colleague can reproduce the symptom.
- Find a nearby case that works and explain what changed between the two cases.

**Dependencies** — None within SET.

**Why it matters** — During a customer trial, a teammate needs a repeatable example to investigate a report and a working case to check for regressions.

## CMP-002

### Trace system behavior

Given an input, the student can follow its effects across a relevant boundary in the system.

- Predict which state will change and where the change should be visible.
- Match observations on both sides of the boundary to the same input, such as a request and its database write.
- Explain where observed behavior agrees with or departs from the prediction.

**Dependencies** — None within SET.
Students can practise tracing an ordinary action before investigating a fault.

**Why it matters** — A teammate using an architecture diagram needs to connect the responsibilities shown there to what the running system actually does.

## CMP-003

### Diagnose the cause of a discrepancy

The student can explain how a fault causes the observed symptom and why the evidence favors that explanation.

- Give two plausible causes consistent with the symptom.
- Choose an observation that distinguishes them and predict the result under each explanation.
- Collect the evidence and explain how the fault produces the symptom and why the comparison case works.

**Dependencies** — [Reproduction](#cmp-001) and [tracing](#cmp-002).

**Why it matters** — During maintenance, the same symptom can originate in different components.
A diagnosis helps the team decide where a change belongs.

## CMP-004

### Evaluate competing repairs

The student can compare supplied changes against mandatory requirements and explain tradeoffs using the priorities staff provide.

- Predict how each patch will behave, including when several patches fix the reported example.
- Find a case that exposes a plausible mistake and test the competing patches separately from the same starting state.
- Rule out each patch that violates a mandatory criterion.
  Reject all candidates if none qualifies.
  Identify any missing evidence that prevents a decision.
- Among acceptable patches, explain what the preferred change gains and gives up, such as faster responses at the cost of more memory.
- If selecting a patch, apply it and verify the original failure and the working comparison case.

**Dependencies** — [Reproduction](#cmp-001) and [diagnosis](#cmp-003) when evaluating repairs for the fault under investigation.

**Why it matters** — A reviewer must be able to spot a change that passes existing tests while violating a requirement on an uncovered case.

## CMP-005

### Judge compliance with supplied quality criteria

Given a scenario, starting state, metric and acceptance threshold, the student can decide whether the observed system meets the criterion under the stated conditions.

- Choose what to measure and predict the acceptable result before running the scenario.
- Record the conditions, expected and observed values and a verdict for each criterion.
  Identify any criterion the observations leave unresolved.
- Explain when the evidence warrants leaving the system unchanged.
  Limit the conclusion to the conditions examined.

**Dependencies** — None within SET.
Students can evaluate ordinary behavior without first finding a fault.

**Permitted support** — Staff supply reset instructions, a working check and a syntax reference.
The student independently selects the observations and explains how they support each verdict.

**Why it matters** — A reviewer can accept a change for a specified workload while leaving performance at higher loads open.

## CMP-006

### Judge whether a check can detect a violation

Given a requirement and a passing check, the student can show which violations the check would catch and which could escape.

- Identify the inputs exercised and the values the check actually compares.
- Predict a wrong result that would still pass.
  Show why the check accepts it and which requirement it violates.
- Adapt the input or assertion and demonstrate that the revised check rejects the wrong result and accepts a compliant one.
  Name a case still untested.

**Dependencies** — [Judging compliance](#cmp-005) supplies the expected behavior for the comparison.
A hypothetical wrong result is enough to expose a gap without diagnosing a fault in the application.

**Permitted support** — Staff supply runnable examples, sample outputs and editing instructions.
The student independently chooses the counterexample and the revision, then explains the before and after results.

**Why it matters** — A team relying on a passing suite needs to know which regressions could still reach users.

## Worked example — Should we change the tally?

Use the [supplied tally example](../delivery/independent-work.md#python-test).
Start with an empty poll.
Ana votes A, Ben votes B, then Ana switches to B.
Only the latest vote per person counts.
For this exercise, staff also require the result within 500 ms on the supplied fixture.

**Check the test (CMP-006).**
Suppose a reviewer replaces the example’s exact comparison with `assert sum(actual.values()) == 2`.
Both A = 1, B = 1 and A = 0, B = 2 pass.
The first result could come from keeping Ana’s first vote.
Compare the complete tally with `{"A": 0, "B": 2}` instead.
This rejects the first result and accepts the second, but still says nothing about response time.

**Check the system (CMP-005).**
Suppose the unchanged system returns A = 0, B = 2 in 320 milliseconds.
Both criteria hold for this run.
Keep the implementation and strengthen the test.
If only the total and elapsed time were recorded, the timing verdict would stand and the distribution would remain unknown.

**Compare repairs (CMP-004).**
Now suppose a faulty version counts all three submissions.
The report mentions only the inflated total.
Reset the poll before each replay.
These illustrative results show why fixing the reported total is insufficient.

| Candidate                               | A   | B   | Total | Elapsed | Verdict                              |
| --------------------------------------- | --- | --- | ----- | ------- | ------------------------------------ |
| Keep the first vote per person          | 1   | 1   | 2     | 120 ms  | Reject. Ana’s switch is lost.        |
| Recompute the latest votes from history | 0   | 2   | 2     | 640 ms  | Reject. The result arrives too late. |

Neither patch qualifies.
The faster response cannot compensate for incorrect counts, and the correct counts cannot waive the deadline.

## Supporting operations in the exam

Students use Python assertions, HTTP requests, SQL queries and debugger observations to gather evidence.
For example, inspecting a stored choice helps [trace a vote](#cmp-002).
Explaining why that observation rules out a cause contributes to [diagnosis](#cmp-003).

Everyone practises debugger use and takes part in an individual formative lab check.
For a changed request, each student chooses a breakpoint, runs to it and shows the TA a relevant value and the caller.
Follow the [rules for guided demonstrations](../delivery/independent-work.md#references-tools-and-human-help).
The check carries no points.
Record a guided demonstration as participation only.
Record which decisions the TA supplied so they cannot be mistaken for independent work.
The proposed exam sets no separate debugger proficiency minimum.
Students choose their tools for independent investigations.

## Referencing competencies

Link to the ID heading, for example [CMP-003](#cmp-003).
Assign the next unused number above the highest issued ID.
Keep IDs when renaming or moving competencies and never reuse retired IDs.
