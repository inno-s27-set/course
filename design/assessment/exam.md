# Individual investigation and practical defense

This is the current design direction for labs 10 and 11.
The [format decision](../course-decisions/cdr/CDR-008.md) explains why the investigation is supervised.
The scoring rubric, exact duration and submission mechanics still need a pilot.
Use the [TA grading guide](grading.md) to assess the report, applied repair and live defense during the pilot.
See the [target competencies](../curriculum/competencies.md) and the decisions on [incident design](../course-decisions/cdr/CDR-005.md), [patch release](../course-decisions/cdr/CDR-006.md) and [live defense](../course-decisions/cdr/CDR-007.md).
See also the [course constraints](../constraints.md).

## Lab 10

Work individually during the supervised session.
Use the supplied requirements, course references and conventional development tools.
Do not use [AI assistance](../delivery/independent-work.md), seek help from other students or share examination work.
The same independence rules apply during the defense.

1. Read the customer report and requirements for a small unfamiliar change to the application.
   The assigned repository starts with one commit containing the broken system and all candidate patches.
   Several patches may pass the reported example.
2. Reproduce the symptom and identify a comparison case.
   Give two plausible explanations and predict which observation would distinguish them.
   Match evidence across a relevant architectural boundary for the same input.
   Explain how it narrows the diagnosis and how the faulty behavior causes the symptom.
   Choose tools appropriate to the fault.
3. Explain what each patch changes and predict how it will behave.
   Find an input that exposes a plausible but incorrect repair.
   Test that repair and your preferred patch separately from the same starting state.
   Use the observed results and requirements to justify your choice.
4. Leave your chosen patch applied and verify the original failure and the comparison case.
   Record expected and observed results for both.
   Submit the report and repair before leaving, no later than the end of lab 10.
   There is no take-home work or recording.

### Proposed report in the assigned repository

Use a short Markdown file so a TA can find technical evidence quickly and read identifiers accurately.
Capture the report and repair together in one submission.
The pilot must verify that staff can retrieve the submitted revision and its receipt time after later pushes.

| Part | Prompt |
| --- | --- |
| Diagnosis | What input produced the symptom? What did you expect and observe? |
| Diagnosis | Which two causes fit? What would each predict? |
| Diagnosis | Where did you inspect the same case on each side of the boundary? Which values changed your conclusion? |
| Diagnosis | What caused the failure, why does the comparison behave differently and what should change? |
| Repair | How does each patch meet or violate the requirements? Which did you choose and why? |
| Repair | Which input exposed a faulty patch? What did you predict and observe for both patches? |
| Repair | What happened before and after repair for each case? What remains unverified? |

## Individual defense

Students who submit early may volunteer for an available lab 10 defense.
A student who passes early is excused from lab 11.
Everyone else has a scheduled individual defense in lab 11 under the same conditions and criteria.
The submitted work stays frozen.

- Reproduce the decisive part of the investigation live and explain what the observations establish.
- When the TA changes an input or observation, predict aloud how two candidate repairs would behave before using the laptop.
  Demonstrate a check.
  Choose a next check and explain what its possible results would mean.
- Demonstrate debugger use briefly.
  If the live investigation already shows breakpoint choice, triggering execution, inspecting a value and identifying the caller, count that evidence once.
  Otherwise use a short separate task.
  An investigation can earn full diagnostic credit without using a debugger.
Given the [limits of supervision on personal laptops](../constraints.md#con-016), assess the reasoning the student demonstrates live.
A correct patch alone earns no credit for explaining the choice.

## Defense capacity

A 180-minute session for 25 students allows 7 minutes 12 seconds per student including transitions with no reserve.
Six-minute slots leave 30 minutes for delays.
A proposed ten-minute defense fits only 18 students with no reserve, requiring at least seven early defenses or extra capacity.
Volunteers cannot be assumed.

Pilot the shortest workable common slot, including the separate debugger task and scoring.
Check whether the TA can supervise lab 10 while conducting early defenses.
If the slot cannot accommodate everyone, arrange extra assessment capacity before announcing the schedule.
Set scoring weights, passing minimums, missed-defense arrangements and reassessment rules after the pilot.
