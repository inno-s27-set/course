<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/trace_behavior.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:trace_behavior · Trace system behavior

## Expected performance

Given an input, the student can follow its effects across a relevant boundary in the system.

## Observable evidence

- Predict which state will change and where the change should be visible.
- Match observations on both sides of the boundary to the same input, such as a request and its database write.
- Explain where observed behavior agrees with or departs from the prediction.

## Evidence in the exam pilot

- **Lab practice.**
  Predict the dictionary entry after a second vote, then follow a request into storage.
- **Individual submission.**
  Choose a relevant boundary and report values on both sides tied to the same input.
  Explain whether they match the prediction.
- **[Proposed minimum](../../assessment/grading.md#proposed-minimums) · Investigation.**
  The matched observations must help test the explanation.
  A request trace may leave the student’s ability to follow a loop unobserved.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

None within SET.
Students can practise tracing an ordinary action before investigating a fault.

## Permitted support

See the [shared conditions for independent work](../README.md#conditions-for-independent-work).

## Why it matters

A teammate using an architecture diagram needs to connect the responsibilities shown there to what the running system actually does.
