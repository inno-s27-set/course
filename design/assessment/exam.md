# Individual investigation and practical defense

This is the current design direction for labs 10 and 11.
The [format decision](../course-decisions/cdr/CDR-008.md) explains why the investigation is supervised.
Test how students submit the report and repair and how staff retrieve them before the [exam pilot](../checks.md#exam-pilot-and-grading).
Use the rehearsal to measure timing and compare TA judgments.
Use the [TA grading guide](grading.md) to assess the report, applied repair and live defense during the exam pilot.
See the [target competencies](../competencies/README.md) and the decisions on [incident design](../course-decisions/cdr/CDR-005.md), [patch release](../course-decisions/cdr/CDR-006.md) and [live defense](../course-decisions/cdr/CDR-007.md).
See also the [course constraints](../constraints/README.md).

## Lab 10

Work individually during the supervised session.
Use the supplied requirements, course references and conventional development tools.
Do not use [AI assistance](../delivery/independent-work.md), seek help from other students or share examination work.
The same independence rules apply during the defense.
You may consult the working source, fault changes and candidate repairs throughout both sessions.
If you already know the cause, say so. You need only explain how the evidence tests it.
Trying the investigation before reading the diffs is optional.

1. Read the customer report and requirements for a small change to the application.
   Start from the supplied broken system.
   Several patches may pass the reported example.
   For this exam pilot, at least one meets the mandatory criteria.
   Staff supply the starting state, reset instructions, measurable criteria and a working but incomplete check.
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

Use a short Markdown file so a TA can find technical evidence quickly and read identifiers accurately.
Capture the report and repair together in one submission.
Verify that staff can retrieve the submitted revision and its receipt time after later pushes.

| Part      | Prompt                                                                                                  |
| --------- | ------------------------------------------------------------------------------------------------------- |
| Diagnosis | What input produced the symptom? What did you expect and observe?                                       |
| Diagnosis | Which two causes fit the symptom alone? What different values would each predict?                                                          |
| Diagnosis | What did each side of the boundary show for the same input? Which prediction do they support and why? |
| Diagnosis | How does the fault explain the failure and working comparison? What result would rule it out?             |
| Repair    | How does each patch meet or violate the requirements? Which did you choose and why?                     |
| Repair    | Which input exposed a faulty patch? What did you predict and observe for both patches?                  |
| Repair    | Which violation escaped the supplied check? What did the revised check accept and reject?               |
| Repair    | For each criterion, what did you expect and measure under which conditions? What can you conclude?      |
| Repair    | What happened before and after repair for each case? What remains unverified?                           |

## Individual defense

Students who submit early may volunteer for an available lab 10 defense.
A student who passes early is excused from lab 11.
Everyone else has a scheduled individual defense in lab 11 under the same conditions and criteria.
The submitted work stays frozen.

- Reproduce the decisive part of the investigation live and explain what the observations establish.
- When the TA changes an input, requirement or observation, explain aloud what each of two repairs would do and why before running either.
  Choose and run a check yourself. Interpret its result against your predictions.
  Choose a next check and explain what its possible results would mean.

Choose your own tools for both sessions.
Try the [public practice incident](grading.md#lecture-polls-practice-example) and review the [proposed minimums](grading.md#proposed-minimums).
Do not share examination work or follow-up questions.
Given the [limits of supervision on personal laptops](../constraints/con/CON-016.md), assess the reasoning the student demonstrates live.
A correct patch alone earns no credit for explaining the choice.

## Defense capacity

These are timing targets for a rehearsal with first-year students.
Use one TA and 25 students with **no early defenses** for the baseline.
Record actual start and finish times, interruptions, assistance and unfinished evidence by student and phase.

### Lab 10 timing sheet

After the 15-minute paper quiz, start the clock at collection and include the handover to laptops.
Students can allocate the 165 minutes differently.

| Elapsed minutes | Work                                                            | Evidence at the end                  |
| --------------- | --------------------------------------------------------------- | ------------------------------------ |
| 0–15            | Collect papers, open the repository, start and reset the system | Known starting state                 |
| 15–35           | Read requirements and reproduce both cases                      | Expected and observed results        |
| 35–75           | Predict, trace and diagnose                                     | Matched observations and explanation |
| 75–115          | Reset between patches, compare and strengthen the check         | Contrasting runs and verdicts        |
| 115–135         | Apply the chosen repair and verify both cases                   | Before and after results             |
| 135–155         | Finish the report from notes                                    | Evidence, decision and limits        |
| 155–165         | Submit and confirm receipt                                      | Frozen revision and timestamp        |

Replay the session with a mock early finisher and a prepared submission.
Include TA review time before the slot.
During the defense, stage a failed reset and a second student's submission problem.
Compare response times, interruptions, loss of room oversight and missed receipts with the baseline.
If supervision lapses, help is delayed or the defense is cut short, require separate cover or keep every defense in lab 11.
Do not shorten anyone's investigation to make space.
If students repeatedly lose submission time to writing or recovery, shorten the report or improve recovery and rerun the trial.

### Lab 11 timing sheet

Complete [submission marking](grading.md#pilot-before-setting-policy) outside the session.
Have each student ready with the frozen revision and fixture before their slot.

| Slot clock | Activity                                                      |
| ---------- | ------------------------------------------------------------- |
| 0:00–1:00  | Reproduce decisive evidence and explain it.                   |
| 1:00–2:00  | Hear the changed case and predict both repairs with reasons.  |
| 2:00–4:00  | Choose, run and interpret a check.                            |
| 4:00–5:00  | Explain the next check and its possible outcomes.             |
| 5:00–6:00  | TA records the judgment and any hints, then changes students. |

Run five blocks of five slots, each followed by six minutes of reserve.

> **Example — lab 11 rehearsal.**
> The 25 defenses take 25 × 6 = 150 minutes, leaving 30 minutes for setup delays, breaks and overruns.

Track the queue and total elapsed time, including scoring and transitions.
If reasoning gets cut off or the group exceeds 180 minutes, retest a faster fixture or book additional capacity before publication.

> **Example — lab 11 rehearsal.**
> With eight-minute slots and 30 minutes in reserve, one TA can cover 18 students in 144 minutes.
> Book a second TA or a separate session for the other seven (56 minutes plus reserve).
