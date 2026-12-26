<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/explain_transformation.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:explain_transformation · Explain how code transforms an input

## Expected performance

Given a short function and a changed input, the student can predict the result and explain which operations produce it.

## Observable evidence

- Identify the branch or update that determines the result.
- Predict the relevant value immediately before and after that operation.
- Check the prediction against execution and explain any difference using the source.

## Practice and individual evidence

- **Lab practice.**
  Follow Ana’s first vote and her switch through the loop that counts votes.
- **Possible individual demonstration.**
  For a different vote sequence, identify the executed assignment and explain its effect on the voter entry and final counts.
- **Passing minimum.**
  None proposed for this target.
  A trace across components can satisfy [CMP:trace_behavior](trace_behavior.md) without showing how the student reads a loop.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

None within SET.

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply a short Python function, a runnable example and a reference for loops and dictionaries.

## Why it matters

A reviewer can explain the effect of changing an assignment even when the current program behaves correctly.
