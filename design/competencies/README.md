# SET target competencies

Students should be able to take a familiar application from a known revision to a justified decision about a change.
That includes reading the code, investigating failures, checking requirements, preparing a focused change and explaining what the evidence supports.

In Software Project (SWP), students may use an AI agent to generate a change.
They remain responsible for checking its quality and explaining why they would accept or reject it.
SET gives students hands-on practice with those decisions [without AI assistance](../delivery/independent-work.md).
They can learn agent workflows in SWP.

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
   Can we name a guided example and a changed case for repeated practice within the [course budget](../constraints/con/course_workload.md)?
   Flag untested timings and say what would give way if the exercise overruns.

Keep prescribed steps in the exercise instructions.
If only the tool changes, add an example to the existing record.
Use the topic review for guided work, background knowledge and deferred outcomes.
Decide separately whether every student will be assessed.

> **Example.**
> Two checkouts can both pass the smoke test.
> Choosing the requested revision and spotting a mismatch warrants CMP:run_known_revision even when the student can already reproduce a failure.
> Running the supplied command in a directory chosen by the TA practises one step of that competency.

## Competency records

Use the records below to review each action and its evidence at Basic, Intermediate and Advanced levels.
See the [evidence review](evidence-review.md) for how the earlier evidence items map to indicators.
Status describes adoption of the learning target.
See the [practice examples](../curriculum/competency-practice.md), [conditions for independent work](../delivery/independent-work.md#conditions-for-independent-work) and [exam pilot coverage](../assessment/competency-evidence.md).
[CDR:evaluate_supplied_repairs](../course-decisions/cdr/evaluate_supplied_repairs.md) explains the exam’s emphasis on diagnosis and repair evaluation.
The [Software Project examples](../curriculum/swp-evidence.md) come from 2026 and illustrate where students might use these skills.

<!-- Competencies -->

<!--
This table is generated. Do not edit it directly.
Edit design/competencies/cmp/*.ncl or their imports instead.
Regenerate with render_competency_records.py.
-->

| CMP                                                                       | Title                                           | Status   |
| ------------------------------------------------------------------------- | ----------------------------------------------- | -------- |
| [CMP:communicate_evidence](cmp/communicate_evidence.md)                   | Communicate evidence for a decision             | proposed |
| [CMP:determine_requirement](cmp/determine_requirement.md)                 | Determine which requirement applies             | proposed |
| [CMP:diagnose_discrepancy](cmp/diagnose_discrepancy.md)                   | Diagnose the cause of a discrepancy             | current  |
| [CMP:evaluate_check](cmp/evaluate_check.md)                               | Judge whether a check can detect a violation    | proposed |
| [CMP:evaluate_repairs](cmp/evaluate_repairs.md)                           | Evaluate competing repairs                      | current  |
| [CMP:explain_transformation](cmp/explain_transformation.md)               | Explain how code transforms an input            | proposed |
| [CMP:inspect_stored_state](cmp/inspect_stored_state.md)                   | Inspect stored state for a specific case        | proposed |
| [CMP:interpret_ci_run](cmp/interpret_ci_run.md)                           | Interpret a CI run                              | proposed |
| [CMP:judge_compliance](cmp/judge_compliance.md)                           | Judge compliance with supplied quality criteria | proposed |
| [CMP:localize_reachability_failure](cmp/localize_reachability_failure.md) | Localize a service reachability failure         | proposed |
| [CMP:locate_code](cmp/locate_code.md)                                     | Locate code by responsibility                   | proposed |
| [CMP:prepare_change](cmp/prepare_change.md)                               | Prepare a focused change for review             | proposed |
| [CMP:prevent_credential_disclosure](cmp/prevent_credential_disclosure.md) | Prevent credential disclosure                   | proposed |
| [CMP:reconcile_metric](cmp/reconcile_metric.md)                           | Reconcile a metric with its source records      | proposed |
| [CMP:recover_service](cmp/recover_service.md)                             | Recover one service without losing state        | proposed |
| [CMP:reproduce_discrepancy](cmp/reproduce_discrepancy.md)                 | Reproduce a discrepancy                         | current  |
| [CMP:run_known_revision](cmp/run_known_revision.md)                       | Run a known revision                            | proposed |
| [CMP:trace_behavior](cmp/trace_behavior.md)                               | Trace system behavior                           | current  |
| [CMP:verify_access_rule](cmp/verify_access_rule.md)                       | Verify an access rule                           | proposed |
| [CMP:verify_deployment](cmp/verify_deployment.md)                         | Verify a deployed revision                      | proposed |

<!-- End competencies -->

## How the targets fit together

Each [independent action in the topic review](../curriculum/topic-outcomes.md#independent-actions) has a record, including skills that the exam may never sample.
The same exercise can reveal different needs for practice.

> **Example — Lecture Polls.**
> A student investigates an incorrect vote count.
>
> - A student can run the requested revision (CMP:run_known_revision) yet fail to find a working comparison (CMP:reproduce_discrepancy).
> - Reading the loop that counts votes (CMP:explain_transformation), tracing a request (CMP:trace_behavior), inspecting storage (CMP:inspect_stored_state) and locating a reachability failure (CMP:localize_reachability_failure) answer different questions during diagnosis (CMP:diagnose_discrepancy).
> - Checking the deployed build (CMP:verify_deployment) and checking an access rule (CMP:verify_access_rule) require different evidence even when both support a compliance verdict (CMP:judge_compliance).
> - Choosing a repair (CMP:evaluate_repairs), isolating its edits for review (CMP:prepare_change) and handing over reproducible evidence (CMP:communicate_evidence) can each succeed or fail independently.

We recommend adopting the 14 proposed competencies outside the six required exam targets as explicit learning targets.
Instructors still need to review the proposed scope and decide where to collect individual evidence.
The [topic review](../curriculum/topic-outcomes.md#what-the-topic-review-changes) explains which practice the six newest proposals would replace and why each needs separate feedback.
They add no mandatory visits or passing requirements.

**Recommend adopting CMP:judge_compliance and CMP:evaluate_check as separate targets.**
A compliance verdict (CMP:judge_compliance) concerns the system’s behavior.
A verdict on a check (CMP:evaluate_check) concerns the violations it can detect.
Showing that a test misses a violation does not establish whether the running system violates the rule.
Both decisions matter even when there is no repair to compare.

> **Example — Lecture Polls.**
> A student can correctly accept the observed vote counts yet trust a test that would also accept the wrong distribution.
> See the [worked example](#worked-example--should-we-change-how-votes-are-counted).

Instructors still need to decide whether to adopt CMP:judge_compliance and CMP:evaluate_check and whether both judgments should be required for a pass.
Keep those decisions separate.
Use the [exam pilot](../assessment/grading.md#pilot-before-setting-policy) to check whether students can produce both kinds of evidence in time and whether TAs agree on borderline submissions.

## Worked example — Should we change how votes are counted?

Use the [Lecture Polls vote-counting example](../delivery/independent-work.md#python-test).
Start with an empty poll.
Ana votes A, Ben votes B, then Ana switches to B.
Only the latest vote per person counts.
For this exercise, staff also require the result within 500 ms on the supplied fixture.

**Check the test ([CMP:evaluate_check](cmp/evaluate_check.md)).**
Suppose a reviewer replaces the example’s exact comparison with `assert sum(actual.values()) == 2`.
Both A = 1, B = 1 and A = 0, B = 2 pass.
The first result could come from keeping Ana’s first vote.
Compare the counts for both options with `{"A": 0, "B": 2}` instead.
This rejects the first result and accepts the second, but still says nothing about response time.

**Check the system ([CMP:judge_compliance](cmp/judge_compliance.md)).**
Suppose the unchanged system returns A = 0, B = 2 in 320 milliseconds.
Both criteria hold for this run.
Keep the implementation and strengthen the test.
If only the total and elapsed time were recorded, the timing verdict would stand and the distribution would remain unknown.

**Compare repairs ([CMP:evaluate_repairs](cmp/evaluate_repairs.md)).**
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
> Inspecting a stored choice helps [trace a vote](cmp/trace_behavior.md).
> Explaining why that observation rules out a cause contributes to [diagnosis](cmp/diagnose_discrepancy.md).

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
Choose a short verb phrase in snake_case for the key and declare the full ID as `CMP:<key>`.
Keep IDs when renaming or moving competencies and never reuse retired IDs.

> **Example.**
> Refer to diagnosis as [CMP:diagnose_discrepancy](cmp/diagnose_discrepancy.md).
