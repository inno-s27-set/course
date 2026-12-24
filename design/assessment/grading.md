# TA grading guide for the individual exam

Use this guide to score the [individual exam](exam.md) during the [exam pilot](../checks.md#exam-pilot-and-grading).
The [candidate patches are visible from the start](../course-decisions/cdr/CDR-006.md).
Students may already know every diff and consult them in both supervised sessions.
Judge how they support the diagnosis, without trying to infer when they discovered it.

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

For each row, cite the report section or repair and note what the evidence establishes and what remains open.
Accept other technically sound ways to reach a conclusion.

| Judgment            | Evidence to look for                                                                                                                                                                                        | Where to stop                                                                                                    |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Investigation       | A reproducible failure and working comparison, two plausible causes, different predictions and matched observations across a relevant boundary for the same input. Explain which prediction fits.           | Repeating a symptom establishes reproducibility. Naming the faulty line alone shows no test of alternatives.     |
| Explanation         | The student traces the faulty operation to the symptom and explains why the comparison escapes it.                                                                                                          | Ruling out one component still leaves the mechanism open.                                                        |
| Patch comparison    | The student explains each candidate against the requirements, predicts where two diverge and runs them separately from the same starting state. The results support the choice.                             | Selecting the right patch or passing an example common to both gives no reason to prefer one.                    |
| Criteria and checks | Compare measured values with supplied thresholds under stated conditions. Show a violation the original check accepts, then run the revision on failing and compliant results and identify a remaining gap. | A passing total leaves the distribution unknown. An unmeasured mandatory condition leaves acceptance unresolved. |
| Verification        | The chosen repair is applied. The student compares expected and observed results before and after repair for the original and working cases and identifies limits.                                          | A successful run on the original input leaves the regression check open.                                         |

Both proposed causes must fit the symptom alone.
Ask what observation would contradict the preferred explanation.
For the boundary check, identify what one side sent or stored and what the other received or read for the same case.
One tool can show both sides even when the fault lies entirely in one component.
A diagram or an unrelated second observation leaves the comparison untested.

One trace can support several judgments when the student draws distinct conclusions.

> **Example.**
> A run can show that the original failure is fixed.

Credit comparison separately only for reasoning and evidence that distinguish repairs.
Extra tools, repeated runs and replaying the same trace live earn no additional credit by themselves.

## Mark the live defense

Keep the submission frozen.
Note what the student reproduces independently and any discrepancy with the report.
Record live evidence separately so a clarification does not silently fill a gap in the submission.

- **Changed case.**
  Change one input, requirement or observation.
  Leave the diffs available.
  Before execution, ask for predictions for two repairs and the reasoning behind them.
  Observe the student choose, run and interpret a check, then ask how the result affects the diagnosis and what possible outcomes of the next check would mean.
- **Tool choice.**
  Accept any suitable method.
  Ask what the observation establishes, even when it matches the report.

Record the question, the student's reasoning, any help and what they did independently afterward.
A neutral reminder leaves independent credit available.
When a diagnostic hint supplies the evidence source, credit sound interpretation but withhold independent credit for choosing that source.
Apply the same rule when materials or hints supply a prediction or a check.
Record the supplied choice and seek a fresh independent demonstration.
A supervised performance establishes only the decisions observed.
It cannot establish authorship or exclude rehearsal.
Apply the same standard to early and scheduled defenses.

> **Example.**
> “What would you check next?” is a neutral reminder.
> “Could you inspect the API response?” tells the student where to look.

## Lecture Polls practice example

This fictional variant of the [changed-vote exercise](https://github.com/inno-s27-set/lecture-polls/blob/c9abcabf742fa22be09de17c868f60945cea159d/docs/quality-requirements/QR-001.md) records votes in the order they arrive.
Only each voter's latest choice counts.
Ben votes A and Ana votes A, then switches to B before closure.
The closed poll shows two votes for A and none for B.
Without the switch, those counts are correct.

| Student evidence                                                                                                                                                                                                     | TA judgment                                                                                                    |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| “The patch takes the last vote, so the code must take the first.”                                                                                                                                                    | A hypothesis. Ask what observation would distinguish it from a lost update.                                    |
| For the same poll, a lost update would leave Ana's last stored choice at A. If the code counted only the first vote, B would still be stored. The student matches Ana's accepted B request to her new B row after A. | The trace rules out a lost write. A missing B row would contradict the claim that counting skipped a stored B. |
| The student shows that the code keeps the first row for each voter and skips later rows. Ana's B is skipped, while without a switch each voter's only row is also their latest.                                      | Explains both outcomes. A breakpoint in the counting function alone would leave the boundary check missing.    |

Two repairs pass the reported case.
One keeps the alphabetically greatest choice per voter and one keeps the latest.
Run each from a fresh copy of the same fixture.
The table gives expected results for TA calibration, in the order **(A, B)**.
Students need to report their own observations.

| Ana's votes with Ben fixed at A | Required | Broken | Greatest | Latest |
| ------------------------------- | -------- | ------ | -------- | ------ |
| A then B                        | (1, 1)   | (2, 0) | (1, 1)   | (1, 1) |
| A only                          | (2, 0)   | (2, 0) | (2, 0)   | (2, 0) |
| B then A                        | (2, 0)   | (1, 1) | (1, 1)   | (2, 0) |

The last row distinguishes the repairs because B sorts after A even when A came last.
The first two rows verify the chosen repair against the failure and comparison.
Checking only the total of two would miss every error here.

### Worked evaluation

For this exercise require exact counts and a results response within 500 ms on the fresh two-voter fixture.
The threshold and timings are illustrative.
Time the results request after closure, from sending it to receiving the complete response.
Suppose Greatest takes 120 ms and Latest takes 320 ms on B then A.
Both meet the time limit on this run.
Reject Greatest because it credits B despite Ana's final A.
Choose Latest, leave it applied and replay the first two rows.
Suppose they return (1, 1) in 310 ms and (2, 0) in 300 milliseconds.
Both meet the count and time requirements, including the working comparison.
These runs leave larger polls untested.

On B then A the supplied assertion `sum(counts) == 2` accepts both (1, 1) and (2, 0).
Replace it with `counts == (2, 0)` for that input.
It rejects Greatest and accepts Latest.
Keep measuring time separately because this assertion cannot detect a slow response.

### Practice defense questions

- “What if Ana switches back to A after voting A then B?
  What would each repair show and why?”
  Greatest still gives (1, 1) and Latest gives (2, 0).
  Ask for a check and its possible outcomes.
  For example, a missing final A row suggests a write problem, while a stored final A counted as B points back to how votes are read or counted.
- “For the original switch, suppose the API returns (1, 1) but the page shows (2, 0).
  What changes in your explanation?”
  Both repairs predict the correct vote counts here.
  A counting error alone cannot explain the mismatch.
  Accept a check that matches the poll and response to the rendered page and distinguishes stale data from a rendering error.

### Worked example — reversing the fault

Suppose Latest exactly reverses the fault change.
Both students know this and follow the same supervision and assistance rules.

- **Memorized reversal.**
  The student submits the complete investigation above but justifies Latest only by pointing to the inverse diff.
  Live, they repeat the original trace and run a TA-suggested check without predicting either result on the changed case.
  Investigation is demonstrated.
  Evaluation and independence are missing.
- **Justified reversal.**
  The student submits the same investigation and the worked evaluation above.
  After reproducing the trace live, they explain that on A, B, A the greatest choice remains B while the latest is A.
  With Ben still on A they predict (1, 1) and (2, 0) respectively, choose a per-choice assertion and show that only Latest meets it.
  They explain how checking the final stored row would distinguish a missing write from a counting error.
  All three minimums are demonstrated.

### Calibrate borderline judgments

Mark each example independently before comparing with the table.
Assume all unmentioned evidence meets the minimum.

| Observation                                                                                                    | Investigation | Evaluation   | Independence | Reason                                                                   |
| -------------------------------------------------------------------------------------------------------------- | ------------- | ------------ | ------------ | ------------------------------------------------------------------------ |
| Student selects Latest by name and runs only the reported switch.                                              | Demonstrated  | Missing      | Demonstrated | Both repairs pass. The selection could be a guess.                       |
| Student shows the accepted request and stored B but never explains how the code skips B.                       | Missing       | Demonstrated | Demonstrated | Ruling out a lost write leaves the mechanism unexplained.                |
| Student omits the comparison replay from the report and supplies it live.                                      | Demonstrated  | Missing      | Demonstrated | Record the replay separately. The submitted verification is incomplete.  |
| After “What would you check?”, the student predicts both results, chooses a replay and interprets the counts.  | Demonstrated  | Demonstrated | Demonstrated | The prompt supplied no choice.                                           |
| TA suggests reading the API response. The student interprets it correctly but chooses no check independently.  | Demonstrated  | Demonstrated | Missing      | Credit interpretation only. Try a fresh condition without the hint.      |
| Student repeats the submitted trace and guesses the new counts correctly without explaining either prediction. | Demonstrated  | Demonstrated | Missing      | Replay and correct numbers give no evidence of adapting the explanation. |

## Pilot before setting policy

Time retrieval, reading, checking the repair, preparing a question and writing feedback separately for each submission.

> **Example — exam pilot.**
> If the five steps take 1 + 4 + 3 + 1 + 1 minutes per student, 25 students require 250 TA minutes outside the [live slots](exam.md#lab-11-timing-sheet).

Sum actual times and report the longest cases and any failed retrievals.
Verify that a later push cannot replace the captured revision or receipt.

For calibration, have a second TA silently score the same reports, repairs and performances without helping the operating TA.
Include the borderline cases above.
Before discussion, compare cited evidence, prompt classifications and each minimum.
Report disagreements over jointly scored attempts for each minimum and for the overall decision, with pending attempts counted separately.

> **Example — exam pilot.**
> If two TAs disagree on evaluation for two of 25 attempts they both marked, the disagreement rate is 2/25 (8%).

For each split, identify the missing observation or ambiguous rule.
Try a brief clarification within the slot and record its duration separately.
Keep live clarifications distinct from submitted evidence.
Revise examples and repeat on fresh work if pass decisions differ or TAs repeatedly classify the same hint differently.

### Targeted reassessment

Trial retaining demonstrated evidence and recording the original and new judgments separately.
Give the student the missing evidence requirement and an equivalent fresh prompt.

- **Evaluation only** — Supply the established diagnosis and a fresh pair of patches.
  Supervise a new comparison, check adaptation and verification.
- **Independence only** — Keep the frozen work and use a different condition in another live slot.
- **Both** — Combine the new evaluation with a defense of that work.
- **Investigation missing** — Repeat the supervised investigation and defense on a fresh incident.
  A changed diagnosis can invalidate the repair rationale and the live explanation.

Keep these minimums and reassessment routes provisional until the timing and calibration trials succeed and the university confirms grading, reassessment, appeals and retention rules.
Review missed defenses, numerical scoring and improvements to a passing score separately.
