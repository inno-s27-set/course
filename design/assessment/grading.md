# TA grading guide for the individual exam

Use the [student exam guide](../../students/exam.md) for the investigation and defense tasks.
This guide describes how to trial the proposed minimums.
The candidate patches are visible from the start.
Students may already know every diff and consult them in both supervised sessions.
They are judged on how they support the diagnosis, not on when they discovered it.

## Proposed minimums

Trial three separate judgments for every student.
Record **demonstrated** or **missing** for each, with a citation or a live observation.
All three must be demonstrated to pass under the proposed criteria.
A strong result in one cannot compensate for another.
Keep an interrupted observation pending and arrange an equivalent opportunity.
These judgments do not set a numerical exam score.

| Minimum       | Evidence required                                                                                                                                                                                                          |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Investigation | The submitted investigation and explanation below establish how the fault accounts for the failure and the working comparison.                                                                                             |
| Evaluation    | The submitted comparison and verification below justify the applied repair. Include a verdict against each mandatory criterion and demonstrate how an adapted check catches a missed violation.                            |
| Independence  | Live, reproduce the decisive evidence, justify predictions for both repairs before running the changed case, choose and interpret a check, then explain how different results of a next check would affect the conclusion. |

Use the [evidence map](assessment.md#individual-evidence-in-the-exam-pilot) to check coverage.
Adoption depends on [timing, TA agreement and institutional review](#pilot-before-setting-policy).

## Mark the submitted work

Students are judged on the evidence in the report and the applied repair.
That evidence must show a reproducible failure and a working comparison.
It must give two plausible causes, their different predictions and matched observations across a relevant boundary for the same input.
It must explain how the fault accounts for both cases and what observation would contradict the explanation.
It must explain each candidate patch against the requirements, predict where two patches diverge and run them separately from the same starting state.
It must give a verdict against each mandatory criterion and show an adapted check that catches a violation the supplied check accepts.
It must verify the chosen repair on the original and comparison cases and state the limits.
Repeating a symptom, naming the faulty line or selecting the right patch alone does not establish these judgments.

## Mark the live defense

The submitted work stays frozen during the defense.
The TA changes one input, requirement or observation.
You predict what two repairs would do before running either.
You then choose and run a check and interpret its result against your predictions.
You also explain what a next check would establish.
A correct patch alone earns no credit for explaining the choice.

## Lecture Polls practice example

This fictional variant of the [changed-vote exercise](https://github.com/inno-s27-set/lecture-polls/blob/c9abcabf742fa22be09de17c868f60945cea159d/docs/quality-requirements/QR-001.md) records votes in the order they arrive.
Only each voter's latest choice counts.
Ben votes A and Ana votes A, then switches to B before closure.
The closed poll shows two votes for A and none for B.
Without the switch, those counts are correct.

Try this incident yourself before reading any worked solution.
State what each repair predicts before you run it.

### Worked evaluation

For this exercise require exact counts and a results response within 500 ms on the fresh two-voter fixture.
The threshold and timings are illustrative.
Time the results request after closure, from sending it to receiving the complete response.
Record your own observations for each repair on the same fixture.
State the measured values, the verdict against each requirement and what remains untested.

### Practice defense questions

- “What if Ana switches back to A after voting A then B?
  What would each repair show and why?”
  Choose a check and state what its possible outcomes would mean.
- “For the original switch, suppose the API returns (1, 1) but the page shows (2, 0).
  What changes in your explanation?”
  Choose a check that matches the poll and the response to the rendered page.

### Worked example — reversing the fault

Knowing the exact reversal is allowed.
It does not by itself satisfy the evaluation or independence minimums.
Both must be justified from evidence and shown again on a changed case.

## Pilot before setting policy

These minimums are provisional.
Adoption waits for timing and marker-agreement trials and for university confirmation of grading, reassessment, appeals and retention rules.
Students are told the outcome after they are confirmed.

### Targeted reassessment

Reassessment routes for a missing minimum are provisional.
A student who must repeat an element is given the missing evidence requirement and an equivalent fresh prompt.
The submitted work and the new judgment are recorded separately.
