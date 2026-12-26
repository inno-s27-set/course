# SET target competencies

Students should be able to take a familiar application from a known revision to a justified decision about a change.
That includes reading the code, investigating failures, checking requirements, preparing a focused change and explaining what the evidence supports.

In Software Project (SWP), students may use an AI agent to generate a change.
They remain responsible for checking its quality and explaining why they would accept or reject it.
SET gives students hands-on practice with those decisions [without AI assistance](../delivery/independent-work.md).
They can learn agent workflows in SWP.

## Conditions for independent work

Students know the application and its ordinary behavior from practice.

> **Example — Lecture Polls.**
> Students first explain why [changing a vote](../course-decisions/cdr/CDR-002.md#teaching-project) moves one count between choices while the total stays the same.

In labs and the [individual exam](../assessment/exam.md), students can read the [working implementation, fault changes and every repair](../course-decisions/cdr/CDR-006.md) at any time.
They may already know the cause.
They can use requirements, documentation, conventional development tools and tests.
For independent work, students choose what to inspect, predict results and defend their conclusions without AI assistance or another person supplying those decisions.

Record which choices the materials or a hint supplied.
A student who follows a supplied trace can still match observations for one input and explain their significance.
To assess independent selection, observe the student choose where to look on a changed case.
A supervised demonstration supports a claim about the decisions observed then.
It cannot establish unaided discovery, authorship of earlier work or absence of rehearsal.

In labs, students [adapt supplied checks](../delivery/independent-work.md#what-students-change) and explain why the evidence matters.

## When to add a competency

Use these proposed rules when reviewing a [topic outcome](../curriculum/topic-outcomes.md#boundaries-by-topic).
Give an outcome its own CMP when all four answers are yes.

1. **Use.**
   Can we name a recurring task in Software Project where a first-year student needs the result?
2. **Independence.**
   Given the stated references and a changed case, must the student choose a target, operation or conclusion and explain why?
3. **Distinct evidence.**
   Can we describe a plausible mistake that another CMP would miss and give different practice in response?
4. **Practice.**
   Can we name a guided example and a changed case for repeated practice within the [course budget](../constraints/con/CON-006.md)?
   Flag untested timings and say what would give way if the exercise overruns.

Keep prescribed steps in the exercise instructions.
If only the tool changes, add an example to the existing record.
Use the topic review for guided work, background knowledge and deferred outcomes.
Decide separately whether every student will be assessed.

> **Example.**
> Two checkouts can both pass the smoke test.
> Choosing the requested revision and spotting a mismatch warrants CMP-007 even when the student can already reproduce a failure.
> Running the supplied command in a directory chosen by the TA practises one step of that competency.

## Competency records

Use the records below to review expected performance and the evidence that would demonstrate it.
The dependencies describe which skills an investigation draws on.
[CDR-003](../course-decisions/cdr/CDR-003.md) explains the exam’s emphasis on diagnosis and repair evaluation.
The [Software Project examples](../curriculum/swp-evidence.md) come from 2026 and illustrate where students might use these skills.

**Required** identifies evidence the exam pilot asks of every student on the assigned incident.
**Partial** identifies a related requirement that leaves part of the target open.
**Not required** means a student can complete the exam without demonstrating the listed action.
Status describes adoption of the learning target.

<!-- Competencies -->

<!--
This table is generated. Do not edit it directly.
Edit design/competencies/cmp/CMP-*.ncl or their imports instead.
Regenerate with render_competency_records.py.
-->

| CMP                       | Title                                           | Status   | Exam pilot                                                          |
| ------------------------- | ----------------------------------------------- | -------- | ------------------------------------------------------------------- |
| [CMP-001](cmp/CMP-001.md) | Reproduce a discrepancy                         | current  | Required · Failure and working comparison                           |
| [CMP-002](cmp/CMP-002.md) | Trace system behavior                           | current  | Required · Matched observations across one boundary                 |
| [CMP-003](cmp/CMP-003.md) | Diagnose the cause of a discrepancy             | current  | Required · Competing predictions and causal explanation             |
| [CMP-004](cmp/CMP-004.md) | Evaluate competing repairs                      | current  | Required · Verified repair and live predictions for both candidates |
| [CMP-005](cmp/CMP-005.md) | Judge compliance with supplied quality criteria | proposed | Required · Verdicts against supplied criteria                       |
| [CMP-006](cmp/CMP-006.md) | Judge whether a check can detect a violation    | proposed | Required · Missed violation and adapted check on both outcomes      |
| [CMP-007](cmp/CMP-007.md) | Run a known revision                            | proposed | Not required · Choosing the right checkout                          |
| [CMP-008](cmp/CMP-008.md) | Explain how code transforms an input            | proposed | Not required · Predicting a value through code                      |
| [CMP-009](cmp/CMP-009.md) | Verify a deployed revision                      | proposed | Not required · Matching reviewed, tested and deployed revisions     |
| [CMP-010](cmp/CMP-010.md) | Prepare a focused change for review             | proposed | Not required · Selecting edits for staging                          |
| [CMP-011](cmp/CMP-011.md) | Communicate evidence for a decision             | proposed | Partial · Explanation required, teammate replay untested            |
| [CMP-012](cmp/CMP-012.md) | Inspect stored state for a specific case        | proposed | Not required · Selecting and interpreting a stored row              |
| [CMP-013](cmp/CMP-013.md) | Localize a service reachability failure         | proposed | Not required · Comparing probes from two locations                  |
| [CMP-014](cmp/CMP-014.md) | Verify an access rule                           | proposed | Not required · Checking denial and legitimate access                |
| [CMP-015](cmp/CMP-015.md) | Locate code by responsibility                   | proposed | Not required · Finding the implementation from a route              |
| [CMP-016](cmp/CMP-016.md) | Interpret a CI run                              | proposed | Not required · Distinguishing failed and skipped checks             |
| [CMP-017](cmp/CMP-017.md) | Recover one service without losing state        | proposed | Not required · Restoring service while preserving data              |
| [CMP-018](cmp/CMP-018.md) | Prevent credential disclosure                   | proposed | Not required · Recognizing exposure before sharing                  |
| [CMP-019](cmp/CMP-019.md) | Reconcile a metric with its source records      | proposed | Not required · Checking what a dashboard counts                     |
| [CMP-020](cmp/CMP-020.md) | Determine which requirement applies             | proposed | Not required · Resolving the rule for a given case                  |

<!-- End competencies -->

## How the targets fit together

Each [independent action in the topic review](../curriculum/topic-outcomes.md#independent-actions) has a record, including skills that the exam may never sample.
The same exercise can reveal different needs for practice.

> **Example — Lecture Polls.**
> A student investigates an incorrect vote count.
>
> - A student can run the requested revision (CMP-007) yet fail to find a working comparison (CMP-001).
> - Reading the loop that counts votes (CMP-008), tracing a request (CMP-002), inspecting storage (CMP-012) and locating a reachability failure (CMP-013) answer different questions during diagnosis (CMP-003).
> - Checking the deployed build (CMP-009) and checking an access rule (CMP-014) require different evidence even when both support a compliance verdict (CMP-005).
> - Choosing a repair (CMP-004), isolating its edits for review (CMP-010) and handing over reproducible evidence (CMP-011) can each succeed or fail independently.

We recommend adopting CMP-007 through CMP-020 as explicit learning targets.
Instructors still need to review the proposed scope and decide where to collect individual evidence.
The [topic review](../curriculum/topic-outcomes.md#what-the-topic-review-changes) explains which practice the six newest proposals would replace and why each needs separate feedback.
They add no mandatory visits or passing requirements.

**Recommend adopting CMP-005 and CMP-006 as separate targets.**
A compliance verdict (CMP-005) concerns the system’s behavior.
A verdict on a check (CMP-006) concerns the violations it can detect.
Showing that a test misses a violation does not establish whether the running system violates the rule.
Both decisions matter even when there is no repair to compare.

> **Example — Lecture Polls.**
> A student can correctly accept the observed vote counts yet trust a test that would also accept the wrong distribution.
> See the [worked example](#worked-example--should-we-change-how-votes-are-counted).

Instructors still need to decide whether to adopt CMP-005 and CMP-006 and whether both judgments should be required for a pass.
Keep those decisions separate.
Use the [exam pilot](../assessment/grading.md#pilot-before-setting-policy) to check whether students can produce both kinds of evidence in time and whether TAs agree on borderline submissions.

## What the exam can establish

Count an action as assessed for everyone only if every variant requires it, each student supplies attributable evidence and a marker checks it against explicit criteria within the available time.
Try to construct a passing route that skips the action.

> **Example — Lecture Polls.**
> A student can trace a request from browser to handler and diagnose a counting error without querying storage.

Rotating cases across the group cannot establish that every student performed the action.

The [individual evidence map](../assessment/assessment.md#individual-evidence-in-the-exam-pilot) and [proposed minimums](../assessment/grading.md#proposed-minimums) govern the pilot.
CMP-001 through CMP-003 contribute to investigation and CMP-004 through CMP-006 to evaluation.
The third minimum, independence, requires live reasoning on a changed case.
All three would be required to pass.
There is no separate pass mark per record.
Guided practice, automatic results and quiz answers cannot replace the individual evidence.

With [one TA for 25 students](../assessment/exam.md#defense-capacity), mark the frozen reports and repairs outside the defense.
Each six-minute slot allows five minutes for one replay, predictions for both repairs, a check and a proposed next check.
Recording and transitions take the final minute.

> **Example — exam pilot.**
> If nobody defends early, 25 six-minute slots take 150 of the available 180 minutes.
> That leaves 30 minutes in reserve.

The TA cannot independently recheck every claim live.
If students need more time, trial a faster fixture or add capacity before adopting the minimums.

These are planned assessment opportunities.
[Timing and marker agreement](../assessment/grading.md#pilot-before-setting-policy) still need validation.
A pass under the proposed minimums would support a judgment about one incident and one changed case.
It would leave other boundaries, tools and decisions untested.

> **Example — exam pilot.**
> Every variant includes a qualifying patch, so a pass cannot show whether a student knows when to reject every repair.

The [two lab checks](../assessment/assessment.md#frequency) require participation.

> **Example.**
> Students can show a service or a revision, then match a request to a parameter, row or log.

Both checks can be completed with guidance.
Automated checks establish behavior on tested inputs and quizzes assess reasoning about supplied evidence.
None establishes that every student can independently perform a particular tool operation.

## Worked example — Should we change how votes are counted?

Use the [Lecture Polls vote-counting example](../delivery/independent-work.md#python-test).
Start with an empty poll.
Ana votes A, Ben votes B, then Ana switches to B.
Only the latest vote per person counts.
For this exercise, staff also require the result within 500 ms on the supplied fixture.

**Check the test ([CMP-006](cmp/CMP-006.md)).**
Suppose a reviewer replaces the example’s exact comparison with `assert sum(actual.values()) == 2`.
Both A = 1, B = 1 and A = 0, B = 2 pass.
The first result could come from keeping Ana’s first vote.
Compare the counts for both options with `{"A": 0, "B": 2}` instead.
This rejects the first result and accepts the second, but still says nothing about response time.

**Check the system ([CMP-005](cmp/CMP-005.md)).**
Suppose the unchanged system returns A = 0, B = 2 in 320 milliseconds.
Both criteria hold for this run.
Keep the implementation and strengthen the test.
If only the total and elapsed time were recorded, the timing verdict would stand and the distribution would remain unknown.

**Compare repairs ([CMP-004](cmp/CMP-004.md)).**
Now suppose a faulty version counts all three votes, including Ana’s superseded vote.
The report mentions only the inflated total.
Reset the poll before each replay.
These illustrative results show why fixing the reported total is insufficient.

| Candidate                               | A   | B   | Total | Elapsed | Verdict                              |
| --------------------------------------- | --- | --- | ----- | ------- | ------------------------------------ |
| Keep the first vote per person          | 1   | 1   | 2     | 120 ms  | Reject. Ana’s switch is lost.        |
| Recompute the latest votes from history | 0   | 2   | 2     | 640 ms  | Reject. The result arrives too late. |

Neither patch qualifies.
The faster response cannot compensate for incorrect counts, and the correct counts cannot waive the deadline.

### When both repairs pass the example

In a separate practice pair, suppose one repair reverses the fault and counts each voter’s latest choice.
The other always splits two votes evenly.
Both meet the time limit and return 1/1 when Ana and Ben start on A and Ana switches to B.
That switch alone cannot distinguish them.

Reset to the same empty poll for each repair and have both voters choose B.
The inverse should give 0/2 and the fixed split 1/1 because it ignores the choices.
Suppose both predictions hold.
The total check accepts both, while comparing each count with 0/2 rejects the fixed split.
Select the inverse on this evidence and verify the original switch and the working two-B case again after applying it.
The runs leave larger polls untested.

## Supporting operations in the exam

Students use Python assertions, HTTP requests, SQL queries and debugger observations to gather evidence.

> **Example — Lecture Polls.**
> Inspecting a stored choice helps [trace a vote](cmp/CMP-002.md).
> Explaining why that observation rules out a cause contributes to [diagnosis](cmp/CMP-003.md).

Everyone practises debugger use and takes part in an individual formative lab check.
For a changed request, each student chooses a breakpoint, runs to it and shows the TA a relevant value and the caller.
Follow the [rules for guided demonstrations](../delivery/independent-work.md#references-tools-and-human-help).
The check carries no points.
Record a guided demonstration as participation only.
Record which decisions the TA supplied so they cannot be mistaken for independent work.
The proposed exam sets no separate debugger proficiency minimum.
Students choose their tools for independent investigations.

## Referencing competencies

Link directly to the generated Markdown record.
[Edit its Nickel source](../helpers/README.md#edit-a-competency) to change the record or its row in the table.
Assign the next unused number above the highest issued ID.
Keep IDs when renaming or moving competencies and never reuse retired IDs.

> **Example.**
> Refer to diagnosis as [CMP-003](cmp/CMP-003.md).
