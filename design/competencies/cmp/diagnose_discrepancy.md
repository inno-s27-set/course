<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/diagnose_discrepancy.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:diagnose_discrepancy · Diagnose the cause of a discrepancy

## Expected performance

The student can explain how a fault causes the observed symptom and why the evidence favors that explanation.

## Observable evidence

- Give two explanations that fit the symptom alone, even if the cause is already known.
- Choose an observation that distinguishes them and predict the result under each explanation.
- Match observations for the same input across a boundary and explain how the fault produces the symptom and why the comparison case works.
- State what result would undermine the preferred explanation.

## Evidence in the exam pilot

- **Lab practice.**
  Contrast a lost write with a counting error.
  Predict the stored choice in each case.
- **Individual submission.**
  Report two causes, their distinct predictions and the observation that favors one.
  Explain the faulty operation and why the comparison works.
- **[Proposed minimum](../../assessment/grading.md#proposed-minimums) · Investigation.**
  The mechanism must account for both cases.
  Students may cite the patch that revealed the cause.
  Assess how the evidence distinguishes the explanations without requiring original hypotheses or a particular order of discovery.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

[Reproduction](reproduce_discrepancy.md) and [tracing](trace_behavior.md).

## Permitted support

See the [shared conditions for independent work](../README.md#conditions-for-independent-work).

## Why it matters

During maintenance, the same symptom can originate in different components.
A diagnosis helps the team decide where a change belongs.
