# SET target competencies

Students should be able to take a familiar application from a known revision to a justified decision about a change.
That includes reading the code, investigating failures, checking requirements, preparing a focused change and explaining what the evidence supports.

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
[CDR-003](../course-decisions/cdr/CDR-003.md) explains the exam’s emphasis on diagnosis and repair evaluation.
The [Software Project examples](../curriculum/swp-evidence.md) come from 2026 and illustrate where students might use these skills.

| CMP                       | Title                                           | Status   |
| ------------------------- | ----------------------------------------------- | -------- |
| [CMP-001](cmp/CMP-001.md) | Reproduce a discrepancy                         | current  |
| [CMP-002](cmp/CMP-002.md) | Trace system behavior                           | current  |
| [CMP-003](cmp/CMP-003.md) | Diagnose the cause of a discrepancy             | current  |
| [CMP-004](cmp/CMP-004.md) | Evaluate competing repairs                      | current  |
| [CMP-005](cmp/CMP-005.md) | Judge compliance with supplied quality criteria | proposed |
| [CMP-006](cmp/CMP-006.md) | Judge whether a check can detect a violation    | proposed |
| [CMP-007](cmp/CMP-007.md) | Run a known revision                            | proposed |
| [CMP-008](cmp/CMP-008.md) | Explain how code transforms an input            | proposed |
| [CMP-009](cmp/CMP-009.md) | Verify a deployed revision                      | proposed |
| [CMP-010](cmp/CMP-010.md) | Prepare a focused change for review             | proposed |
| [CMP-011](cmp/CMP-011.md) | Communicate evidence for a decision             | proposed |
| [CMP-012](cmp/CMP-012.md) | Inspect stored state for a specific case        | proposed |
| [CMP-013](cmp/CMP-013.md) | Localize a service reachability failure         | proposed |
| [CMP-014](cmp/CMP-014.md) | Verify an access rule                           | proposed |

## How the targets fit together

Each [independent action in the topic review](../curriculum/topic-outcomes.md#independent-actions) has a record, including skills that the exam may never sample.
The same exercise can reveal different needs for practice.

- A student can run the requested revision (CMP-007) yet fail to find a working comparison (CMP-001).
- Reading the tally loop (CMP-008), tracing a request (CMP-002), inspecting storage (CMP-012) and locating a reachability failure (CMP-013) answer different questions during diagnosis (CMP-003).
- Checking the deployed build (CMP-009) and checking an access rule (CMP-014) require different evidence even when both support a compliance verdict (CMP-005).
- Choosing a repair (CMP-004), isolating its edits for review (CMP-010) and handing over reproducible evidence (CMP-011) can each succeed or fail independently.

We recommend adopting CMP-007 through CMP-014 as explicit learning targets.
Instructors still need to review the proposed scope and decide where to collect individual evidence.
The practice examples use the existing exercises in the topic review.
They add no mandatory visits or passing requirements.

**Recommend adopting CMP-005 and CMP-006 as separate targets.**
A student can correctly accept the observed tally yet trust a test that would also accept the wrong distribution.
Conversely, showing that a test misses a violation does not establish whether the running system violates the rule.
Both decisions matter even when there is no repair to compare.
The [worked example](#worked-example--should-we-change-the-tally) illustrates the difference.

Instructors still need to decide whether to adopt CMP-005 and CMP-006 and whether both judgments should be required for a pass.
Keep those decisions separate.
Use the [exam pilot](../assessment/grading.md#pilot-before-setting-policy) to check whether students can produce both kinds of evidence in time and whether TAs agree on borderline submissions.

## What the exam can establish

The [individual evidence map](../assessment/assessment.md#individual-evidence-in-the-exam-pilot) and [proposed minimums](../assessment/grading.md#proposed-minimums) govern the pilot.
CMP-001 through CMP-003 contribute to investigation and CMP-004 through CMP-006 to evaluation.
The third minimum, independence, requires live reasoning on a changed case.
All three would be required to pass.
There is no separate pass mark per record.
Guided practice, automatic results and quiz answers cannot replace the individual evidence.

With [one TA for 25 students](../assessment/exam.md#defense-capacity), mark the frozen reports and repairs outside the defense.
Each six-minute slot allows five minutes for one replay, predictions for both repairs, a check and a proposed next check.
Recording and transitions take the final minute.
That leaves 30 minutes of reserve in 180 minutes even if nobody defends early.
The TA cannot independently recheck every claim live.
If students need more time, trial a faster fixture or add capacity before adopting the minimums.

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
