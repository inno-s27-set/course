# Threshold of success

For each iteration, describe the smallest set of goals the course must meet.
Ask whether missing one goal alone would make the iteration unsuccessful.
Keep desirable improvements outside the threshold.

## Adding and reviewing a goal

Create `tos/<key>.ncl` with a stable lowercase snake_case key and matching `TOS:<key>` ID.
[Regenerate the pages and index](../helpers/README.md#edit-a-threshold-of-success-goal) after each change.

- Set `status` in the Nickel record to `proposed`, `mandatory` or `retired`.
  Name the iteration and reviewer.
- State the unacceptable failure and its corresponding success condition together.
  Explain why the target is achievable and relevant.
  Cite motivating [pain points](../pain-points/README.md) where applicable.
- Specify the population, measure, cutoff and deadline.
  For rates, define the numerator, denominator, exclusions and handling of missing observations before collecting results.
- Identify the evidence source and collection procedure.
  For learning goals, link relevant competencies and name the plan, check, criterion and permitted help.
  For operational goals, specify the delivery records needed.
  See the [worked example](../model.md#worked-example--setup-delays).

Date each iteration's evaluation and cite the actual aggregate result, coverage and limitations.
Record **met**, **missed** or **insufficient evidence** separately from the goal's status.
One missed mandatory goal means the iteration missed the threshold.
Claim success only when all mandatory goals are met.
Otherwise leave the verdict open if evidence is incomplete and no goal has failed.
Preserve past evaluations and issue a new ID when replacing a goal with a materially different test.

## Index

<!-- Threshold-Of-Success -->

<!--
This table is generated. Do not edit it directly.
Edit design/threshold-of-success/tos/*.ncl or their imports instead.
Regenerate with render_tos_records.py.
-->

| ID                                                | Goal                                                   | Iteration | Status   |
| ------------------------------------------------- | ------------------------------------------------------ | --------- | -------- |
| [TOS:cohort_attainment](tos/cohort_attainment.md) | Students independently investigate and verify a repair | S27       | proposed |
| [TOS:supported_passes](tos/supported_passes.md)   | Every course pass has individual evidence              | S27       | proposed |

<!-- End threshold-of-success -->

## S27 proposal

Two failures matter even in isolation.
SET could teach too few students to investigate a problem on their own.
It could also certify students who still need someone else to make the crucial decisions.
The first question concerns the whole cohort, the second concerns each pass.
Both follow from the [handoff to Software Project](../curriculum/overview.md#purpose-and-handoff).

Neither target has been agreed or evaluated.
The course lead should record the decision and the actual grade submission deadline before teaching starts.
These proposals leave [grading policy](../assessment/assessment.md#grading-baseline-for-the-individual-exam) open.

### Evaluating S27

Once the mandatory set is agreed, require **all met** for success.
**Any missed** establishes failure, even with another goal unverified.
Otherwise report **insufficient evidence**.
An empty agreed set cannot establish success.
For a known nonempty denominator, compare exact fractions without rounding.
Count unknown outcomes first as unsuccessful and then as successful.
If both calculations agree, use that verdict and report the gap.
If they differ, leave the measure unverified.
Reconcile missing population records before claiming a rate.

> **Example — S27 review.**
> With both goals adopted, 85 demonstrations among 100 students and evidence for all 82 passes would meet both.
> With 84 demonstrations and two unknowns, the range is 84–86%, so sound passes alone leave success unverified.
> With 83 and one unknown, even 84% falls short, regardless of an incomplete pass audit.
> One confirmed unsupported pass defeats success even with 99 demonstrations.

### Earlier targets considered

| Earlier S27 target                                                      | Why it was excluded                                                                                                                          |
| ----------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| At least 85% of students pass the course                                | A passing grade alone cannot establish independent investigation.                                                                            |
| At least 85% of students match more than 80% of tools to their purposes | Recall alone cannot show whether students can choose a tool for an unfamiliar problem.                                                       |
| Median setup time under two academic hours per lab                      | The median hides long delays and can leave less than the [100 minutes reserved for investigation](../constraints/con/investigation_time.md). |
