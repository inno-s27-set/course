# SET target competencies

By the end of SET, each student should be able to **independently evaluate a familiar system against supplied quality criteria, judge whether the checks support that evaluation, diagnose faults and justify which change, if any, to make**.

## Conditions for independent work

Students know the application and its ordinary behavior from practice.
In the [Lecture Polls project](../course-decisions/cdr/CDR-002.md#teaching-project), they first explain why changing a vote moves one count between choices while the total stays the same.
They investigate an unfamiliar problem with access to requirements, documentation, conventional development tools, tests and candidate patches.
Each student chooses what to inspect, predicts what they expect to observe and defends their conclusions without AI assistance or another person supplying those decisions.
The [individual exam](../assessment/exam.md) supplies the patches.
In labs, students [adapt supplied checks](../delivery/independent-work.md#what-students-change) and explain why the evidence matters.

## Competency records

Use the records below to review expected performance and the evidence that would demonstrate it.
The dependencies describe which skills an investigation draws on.
[CDR-003](../course-decisions/cdr/CDR-003.md) explains the choice of targets.
The [Software Project examples](../curriculum/swp-evidence.md) come from 2026 and illustrate where students might use these skills.

| CMP                       | Title                                           | Status   |
| ------------------------- | ----------------------------------------------- | -------- |
| [CMP-001](cmp/CMP-001.md) | Reproduce a discrepancy                         | current  |
| [CMP-002](cmp/CMP-002.md) | Trace system behavior                           | current  |
| [CMP-003](cmp/CMP-003.md) | Diagnose the cause of a discrepancy             | current  |
| [CMP-004](cmp/CMP-004.md) | Evaluate competing repairs                      | current  |
| [CMP-005](cmp/CMP-005.md) | Judge compliance with supplied quality criteria | proposed |
| [CMP-006](cmp/CMP-006.md) | Judge whether a check can detect a violation    | proposed |

## Worked example — Should we change the tally?

Use the [supplied tally example](../delivery/independent-work.md#python-test).
Start with an empty poll.
Ana votes A, Ben votes B, then Ana switches to B.
Only the latest vote per person counts.
For this exercise, staff also require the result within 500 ms on the supplied fixture.

**Check the test ([CMP-006](cmp/CMP-006.md)).**
Suppose a reviewer replaces the example’s exact comparison with `assert sum(actual.values()) == 2`.
Both A = 1, B = 1 and A = 0, B = 2 pass.
The first result could come from keeping Ana’s first vote.
Compare the complete tally with `{"A": 0, "B": 2}` instead.
This rejects the first result and accepts the second, but still says nothing about response time.

**Check the system ([CMP-005](cmp/CMP-005.md)).**
Suppose the unchanged system returns A = 0, B = 2 in 320 milliseconds.
Both criteria hold for this run.
Keep the implementation and strengthen the test.
If only the total and elapsed time were recorded, the timing verdict would stand and the distribution would remain unknown.

**Compare repairs ([CMP-004](cmp/CMP-004.md)).**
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
For example, inspecting a stored choice helps [trace a vote](cmp/CMP-002.md).
Explaining why that observation rules out a cause contributes to [diagnosis](cmp/CMP-003.md).

Everyone practises debugger use and takes part in an individual formative lab check.
For a changed request, each student chooses a breakpoint, runs to it and shows the TA a relevant value and the caller.
Follow the [rules for guided demonstrations](../delivery/independent-work.md#references-tools-and-human-help).
The check carries no points.
Record a guided demonstration as participation only.
Record which decisions the TA supplied so they cannot be mistaken for independent work.
The proposed exam sets no separate debugger proficiency minimum.
Students choose their tools for independent investigations.

## Referencing competencies

Link directly to the record, for example [CMP-003](cmp/CMP-003.md).
Assign the next unused number above the highest issued ID.
Keep IDs when renaming or moving competencies and never reuse retired IDs.
