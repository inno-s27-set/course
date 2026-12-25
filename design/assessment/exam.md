# Individual investigation and practical defense

You complete this individual investigation in lab 10 and defend it live in lab 10 or lab 11.
Both parts are supervised and individual, so everyone has the same conditions and time budget.
See [what you must demonstrate](grading.md#proposed-minimums) in your report, applied repair and live defense.
The [target competencies](../competencies/README.md) describe the investigation skills this exam assesses.
Follow the [independent work rules](../delivery/independent-work.md) in both sessions.

## Lab 10

Work individually during the supervised session.
Use the supplied requirements, course references and conventional development tools.
Do not use [AI assistance](../delivery/independent-work.md), seek help from other students or share examination work.
The same independence rules apply during the defense.
You may consult the working source, fault changes and candidate repairs throughout both sessions.
If you already know the cause, say so.
You need only explain how the evidence tests it.
Trying the investigation before reading the diffs is optional.

1. Read the customer report and requirements for a small change to the application.
   Start from the supplied broken system.
   Several patches may pass the reported example.
   At least one supplied patch meets all mandatory criteria.
   You receive the starting state, reset instructions, measurable criteria and a working but incomplete check.
2. Reproduce the symptom and a nearby working case.
   Give two explanations that fit the symptom alone and predict a different observation under each.
   Match evidence across a relevant architectural boundary for the same input.
   Explain how the mechanism accounts for both cases and what observation would contradict it.
   Choose tools appropriate to the fault.
3. Explain what each patch changes and predict how it will behave.
   Find an input that exposes a plausible but incorrect repair.
   Test that repair and your preferred patch separately from the same starting state.
   Show a wrong result the supplied check accepts.
   Adapt the input or assertion and run it against both results.
   Use the observed results and requirements to justify your choice.
4. Leave your chosen patch applied and verify the original failure and the comparison case.
   Record expected and observed results for both.
   Submit the report and repair before leaving, no later than the end of lab 10.
   There is no take-home work or recording.

### Proposed report in the assigned repository

Use a short Markdown file with clear headings so that each piece of evidence is easy to find and check.
Capture the report and repair together in one submission.
Confirm that you can retrieve your submitted revision and its receipt time after later pushes.

| Part      | Prompt                                                                                                |
| --------- | ----------------------------------------------------------------------------------------------------- |
| Diagnosis | What input produced the symptom? What did you expect and observe?                                     |
| Diagnosis | Which two causes fit the symptom alone? What different values would each predict?                     |
| Diagnosis | What did each side of the boundary show for the same input? Which prediction do they support and why? |
| Diagnosis | How does the fault explain the failure and working comparison? What result would rule it out?         |
| Repair    | How does each patch meet or violate the requirements? Which did you choose and why?                   |
| Repair    | Which input exposed a faulty patch? What did you predict and observe for both patches?                |
| Repair    | Which violation escaped the supplied check? What did the revised check accept and reject?             |
| Repair    | For each criterion, what did you expect and measure under which conditions? What can you conclude?    |
| Repair    | What happened before and after repair for each case? What remains unverified?                         |

## Individual defense

If you submit early, you may volunteer for an available lab 10 defense.
If you pass that early defense, you are excused from lab 11.
Otherwise you have a scheduled individual defense in lab 11 under the same conditions and criteria.
Your submitted work stays frozen.

- Reproduce the decisive part of the investigation live and explain what the observations establish.
- When an input, requirement or observation changes, explain aloud what each of two repairs would do and why before running either.
  Choose and run a check yourself.
  Interpret its result against your predictions.
  Choose a next check and explain what its possible results would mean.

Choose your own tools for both sessions.
Try the [public practice incident](grading.md#lecture-polls-practice-example) and read [what you must demonstrate](grading.md#proposed-minimums).
Do not share examination work or follow-up questions.
You are assessed on the reasoning you demonstrate live.
A correct patch alone does not show that you can explain your choice.

## Defense capacity

Lab 10 gives 165 minutes for the investigation after the 15-minute quiz.
You may allocate that time as you choose.
You submit the report and the applied repair by the end of session 10.
The submitted work then stays frozen for the defense.

### Lab 10 timing sheet

You can allocate the 165 minutes differently.
No take-home work follows the session.

### Lab 11 timing sheet

If you do not pass an early defense, you have a scheduled individual slot in lab 11.
Have the frozen revision and fixture ready before your slot.
The slot follows the sequence in [Individual defense](#individual-defense).
