# Individual investigation and practical defense

This is the current design direction for labs 10 and 11.
It replaces the [recorded project proposal](final.md) in planning.
The scoring rubric, exact duration and submission mechanics still need a pilot.
See the [target competencies](../decisions/C003-competencies.md), [decision rationale](../decisions/C002-investigation.md) and [course constraints](../constraints.md).

## Lab 10

Work individually during the supervised session.
Use the supplied requirements, course references and conventional development tools.
Coding agents, help from other students and sharing examination work are prohibited.
The same independence rules apply during the defense.

1. Read the customer report and requirements for a small unfamiliar change to the application.
   The assigned repository starts with one commit containing the broken system.
   Ordinary practice labs may include history and repairs from the outset.
2. Reproduce the symptom and identify a comparison case.
   Give two plausible explanations and predict which observation would distinguish them.
   Match evidence across a relevant architectural boundary for the same input.
   Explain how it narrows the diagnosis and how the faulty behavior causes the symptom.
   Choose tools appropriate to the fault.
3. Submit the initial diagnosis before receiving candidate repairs.
   Explain the intended correction in your own words.
   If later evidence changes your diagnosis, explain the revision in the second part.
4. Select and apply a supplied repair, justify the selection and check the original failure and the comparison case.
   Record expected and observed results for both.
   Submit the report and repair before leaving, no later than the end of lab 10.
   There is no take-home work or recording.

### Proposed report in the assigned repository

Use a short Markdown file so a TA can find technical evidence quickly and read identifiers accurately.
Keep the original diagnosis and final submission separately retrievable.
The pilot must verify how to capture both revisions and receipt times.

| Part | Prompt |
| --- | --- |
| Diagnosis | What input produced the symptom? What did you expect and observe? |
| Diagnosis | Which two causes fit? What would each predict? |
| Diagnosis | Where did you inspect the same case on each side of the boundary? Which values changed your conclusion? |
| Diagnosis | What caused the failure, why does the comparison behave differently and what should change? |
| Repair | Which patch did you apply? How did you distinguish it from an alternative? Has your explanation changed? |
| Repair | What happened before and after repair for each case? What remains unverified? |

## Individual defense

Students who submit early may volunteer for an available lab 10 defense.
A student who passes early is excused from lab 11.
Everyone else has a scheduled individual defense in lab 11 under the same conditions and criteria.
The submitted work stays frozen.

- Reproduce the decisive part of the investigation live and explain what the observations establish.
- Explain the repair and respond to one changed observation.
  Choose a next check and explain what its possible results would mean.
- Demonstrate debugger use briefly.
  If the live investigation already shows breakpoint choice, triggering execution, inspecting a value and identifying the caller, count that evidence once.
  Otherwise use a short separate task.
  An investigation can earn full diagnostic credit without using a debugger.

## Defense capacity

A 180-minute session for 25 students allows 7 minutes 12 seconds per student including transitions with no reserve.
Six-minute slots leave 30 minutes for delays.
A proposed ten-minute defense fits only 18 students with no reserve, requiring at least seven early defenses or extra capacity.
Volunteers cannot be assumed.

Pilot the shortest workable common slot, including the separate debugger task and scoring.
Check whether the TA can supervise lab 10 while conducting early defenses.
If the slot cannot accommodate everyone, arrange extra assessment capacity before announcing the schedule.
Set scoring weights, passing minimums, missed-defense arrangements and reassessment rules after the pilot.
