# TA grading guide for the individual exam

Use this guide to pilot the [individual exam](exam.md).
The [candidate patches are visible from the start](../course-decisions/cdr/CDR-006.md).
A student may learn the cause by reading a diff.
Judge how they support the diagnosis, without trying to infer when they discovered it.

## Mark the submitted work

For each row, cite the report section or repair and note what the evidence establishes and what remains open.
Accept other technically sound ways to reach a conclusion.

| Judgment | Evidence to look for | Where to stop |
| --- | --- | --- |
| Investigation | A reproducible failure and working comparison, two plausible causes, different predictions and matched observations across a relevant boundary for the same input. The student explains which prediction fits. | Repeating a symptom establishes reproducibility. Naming the faulty line alone shows no test of alternatives. |
| Explanation | The student traces the faulty operation to the symptom and explains why the comparison escapes it. | Ruling out one component still leaves the mechanism open. |
| Patch comparison | The student explains each candidate against the requirements, predicts where two diverge and runs them separately from the same starting state. The results support the choice. | Selecting the right patch or passing an example common to both gives no reason to prefer one. |
| Verification | The chosen repair is applied. The student compares expected and observed results before and after repair for the original and working cases and identifies limits. | A successful run on the original input leaves the regression check open. |

For the boundary check, identify what one side sent or stored and what the other received or read for the same case.
One tool can show both sides even when the fault lies entirely in one component.
A diagram or an unrelated second observation leaves the comparison untested.

One trace can support several judgments when the student draws distinct conclusions.
For example, use a run to judge whether the original failure is fixed.
Credit comparison separately only for reasoning and evidence that distinguish repairs.
Extra tools, repeated runs and replaying the same trace live earn no additional credit by themselves.

## Mark the live defense

Keep the submission frozen.
Note what the student reproduces independently and any discrepancy with the report.
Record live evidence separately so a clarification does not silently fill a gap in the submission.

- **Changed case.**
  Change one input or observation.
  Before the student uses the laptop, ask for predictions for two repairs and the reasoning behind them.
  Observe one check, then ask how the result affects the diagnosis and what possible outcomes of the next check would mean.
- **Debugger use.**
  Look for a justified breakpoint, an action that hits it, inspection of a relevant value and identification of the caller.
  Count these actions once if the investigation already demonstrates them live.
  Otherwise give a short separate debugger task.
  A trace using HTTP and SQL alone can fully establish the diagnosis.

Record the question, the student's reasoning, any help and what they did independently afterward.
A neutral reminder such as “What would you check next?” leaves independent credit available.
A diagnostic hint such as “Could you inspect the API response?” supplies the evidence source.
After that hint, credit the student's interpretation if sound, but do not credit them with choosing that source independently.
Repeating the hint demonstrates no reasoning.
Apply the same standard to early and scheduled defenses.

## Lecture Polls practice example

This fictional variant of the [changed-vote exercise](../README.md#first-investigation--trace-a-changed-vote) stores vote history in submission order.
Only each voter's latest choice counts.
Ben votes A and Ana votes A, then switches to B before closure.
The closed poll shows two votes for A and none for B.
Without the switch, those counts are correct.

| Student evidence | TA judgment |
| --- | --- |
| “The patch takes the last vote, so the code must take the first.” | A hypothesis. Ask what observation would distinguish it from a lost update. |
| For the same poll, a lost update would leave Ana's last stored choice at A. A tally using the first vote would leave B stored. The student matches Ana's accepted B request to her new B row after A. | The trace rules out a lost write. It leaves open how the results were computed. |
| The student shows that the tally keeps the first row for each voter and skips later rows. Ana's B is skipped, while without a switch each voter's only row is also their latest. | Explains both outcomes. A breakpoint inside the tally alone would leave the boundary check missing. |

Two repairs pass the reported case.
One keeps the alphabetically greatest choice per voter and one keeps the latest.
Run each from a fresh copy of the same fixture.
The table gives expected results for TA calibration, in the order **(A, B)**.
Students need to report their own observations.

| Ana's votes with Ben fixed at A | Required | Broken | Greatest | Latest |
| --- | --- | --- | --- | --- |
| A then B | (1, 1) | (2, 0) | (1, 1) | (1, 1) |
| A only | (2, 0) | (2, 0) | (2, 0) | (2, 0) |
| B then A | (2, 0) | (1, 1) | (1, 1) | (2, 0) |

The last row distinguishes the repairs because B sorts after A even when A came last.
The first two rows verify the chosen repair against the failure and comparison.
Checking only the total of two would miss every error here.

### Practice defense questions

- “What if Ana switches back to A after voting A then B?
  What would each repair show and why?”
  Greatest still gives (1, 1) and latest gives (2, 0).
  Ask for a check and its possible outcomes.
  For example, a missing final A row suggests a write problem, while a stored final A with a B tally points back to how votes are read or counted.
- “For the original switch, suppose the API returns (1, 1) but the page shows (2, 0).
  What changes in your explanation?”
  Both repairs predict the correct tally here.
  A tally error alone cannot explain the mismatch.
  Accept a check that matches the poll and response to the rendered page and distinguishes stale data from a rendering error.

## Pilot before setting policy

Have two TAs independently mark the same reports, repairs and live performances, including a correct guess, a partial trace and an answer after a hint.
Time retrieval, reading, checking the repair, preparing a question and writing feedback separately from the [live slot including scoring and transitions](exam.md#defense-capacity).
Estimate total marking time for 25 students and flag slow cases.

Compare the evidence each TA cited, judgments by row and classifications of prompts.
Count disagreements and discuss whether missing observations, ambiguous criteria or different levels of help caused them.
Try a brief live check for missing observations and measure whether it fits the slot.
Revise the examples and repeat on fresh work before adopting the guide.

Scoring weights, passing minimums and targeted reassessment are proposals pending pilot validation and review of university rules.
Test whether proposed minimums would let a correct guess compensate for missing investigation or independent reasoning.
For targeted reassessment, trial retaining demonstrated work and repeating only the missing skill, such as a fresh changed case for the defense.
If the diagnosis itself needs revision, trial a fresh supervised investigation and defense together.
