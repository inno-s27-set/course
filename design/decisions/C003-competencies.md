# C003 — Target competencies for independent investigation

Current direction for SET.
The [competency catalogue](../curriculum/competencies.html) still maps the earlier labs and their assessment gaps.

## What every student should be able to do

Students will take [different roles in SWP](../constraints.md#con-001).
A teammate who reviews a change needs to judge its effects even when someone else wrote it.
Use [past SWP tasks](../curriculum/swp-evidence.md) to choose realistic examples of this shared responsibility.

| Target | Evidence the student can produce independently |
| --- | --- |
| Reproduce a discrepancy | State the expected behavior, reproduce the symptom and find a nearby case that works. |
| Trace a change | Predict which state will change and follow the same input across a relevant boundary, such as a request and its database write. |
| Diagnose the cause | Give two plausible causes, choose an observation that distinguishes them and explain how the evidence accounts for the symptom. |
| Verify a repair | Explain the correction, choose between supplied patches and check the original and comparison cases. Explain why a plausible alternative fails. |

Students may consult documentation and use conventional tools.
They choose what to inspect and defend their reasoning [without a coding agent](../constraints.md#con-003).
A passing check alone leaves [individual authorship](../constraints.md#con-013) unresolved.

## What to teach first

Given the [entry skills](../constraints.md#con-002), start with a supplied Python function.
For example, if Ana votes twice and Ben once, a function that counts submissions reports three voters.
A patch that subtracts one appears to work.
Ask the student for a counterexample and a prediction before running it.

Move to a [familiar application](C002-investigation.md) when the question requires evidence from more than one component.
If students cannot [trace an ordinary action](../constraints.md#con-004), simplify the application before using it to assess diagnosis.

## Scope still to decide

The [exam](../assessment/exam.md) supplies candidate repairs.
Writing a repair from scratch would also exercise implementation, but leaves less [practice time](../constraints.md#con-007) for comparing explanations and checking results.
The [interview](../design-handoff.md) leaves open how much code students should write independently in labs.

When reviewing a proposed lab, name the decision the student makes unaided and the evidence another [instructor](../constraints.md#con-005) can check.
Revisit the scope if students can complete the lab by following instructions alone or spend the investigation learning the tools.
