# Individual investigation and live defense

In **session 10**, investigate a fault on your own and submit a report with your chosen repair applied.
In the **live defense**, reproduce the evidence and explain what changes when the case changes.
Both parts are supervised.
Check Moodle for confirmed dates and your defense slot.

## What you can use

Use the supplied requirements, course references and conventional development tools in both sessions.
You can inspect the working source, fault changes and candidate repairs from the start.
If you already know the cause, say so and show how the evidence tests it.

Work alone, disable AI assistance and keep exam work and follow-up questions private.
Staff can clarify instructions.
See [permitted tools and help](independent-work.md#references-tools-and-human-help) for how hints affect independent work.

## Session 10 investigation

The [last quiz](quizzes.md#what-to-revise) leaves 165 minutes for instructions, setup, investigation and submission.
Start with the customer report, broken system, reset instructions, measurable requirements and supplied check.
The check works but misses at least one violation.
Several repairs may fix the reported example.

### Diagnose the fault

1. Reproduce the failure and a similar case that works.
   Record the input, expected result and observation for each.
2. Give two causes that fit the symptom.
   Predict an observation that would differ between them.
3. Follow the same input across a boundary, such as a request leaving the browser and reaching the server.
   Match the observations on both sides and explain which prediction they support.
4. Explain why the fault affects one case and spares the other.
   Say what result would rule out your explanation.

### Compare repairs

1. Explain what each patch changes and predict its effect.
   Choose an input where a plausible but faulty patch and your preferred patch should give different results.
2. Run the two patches separately from the same starting state.
   Record what happened and compare it with your predictions.
3. Show a wrong result the supplied check accepts.
   Change the input or assertion and run the revised check against both repairs.
   Explain what it now catches.
4. For each mandatory requirement, report the conditions, expected and measured results, and whether the repair meets it.
   Justify your choice and state what remains untested.

## Submit and freeze your work

Leave your chosen repair applied.
Verify the original failure and the working comparison again and show the before and after results in your report.
Include the [diagnosis](#diagnose-the-fault) and [repair comparison](#compare-repairs) so someone else can follow your reasoning.

Submit the report and applied repair together **before leaving, by the end of session 10**.
Follow the submission instructions given in the session.
The report format and backup procedure are still under review.
[Check the receipt or report a problem](submissions.md#lab-10-and-the-defense) before you leave.

The submitted revision stays frozen for the defense.
A later push cannot revise your answer.
There is no take-home work or recording.

## When to attend the defense

If you submit early, you may volunteer for an available session 10 slot.
If you pass that defense, you are excused from session 11.
Otherwise attend your scheduled session 11 slot under the same conditions and criteria.
Have your frozen revision and test data ready.

## Defend a changed case

Reproduce the decisive observation live and explain what it establishes.
A passing check alone cannot explain why you chose the repair.

1. When an input, requirement or observation changes, predict aloud how **both repairs** will behave and why before running either.
2. Choose and run a check yourself.
   Compare its result with both predictions and explain whether your conclusion changes.
3. Choose a next check and explain how its possible results would change your decision.

Try the optional [shipping repair case](practice.md#which-shipping-repair-would-you-defend) to practise this sequence.

These steps describe the evidence to prepare.
[Exam minimums and reassessment rules](assessment.md#overall-result-and-reassessment) are still provisional.

[Student handbook](README.md) · [Assessment FAQ](faq.md#assessment)
