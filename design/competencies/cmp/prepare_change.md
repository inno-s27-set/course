<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/prepare_change.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:prepare_change · Prepare a focused change for review

## Expected performance

Given a small supplied change and unrelated local edits, the student can prepare and verify the intended set of changes for review.

## Observable evidence

- Compare the working tree and staged diff with the stated scope.
- Select the intended edits and leave unrelated work intact and outside the staged change.
- Inspect the resulting staged diff and explain each inclusion and exclusion.

## Practice and individual evidence

- **Lab practice.**
  Stage the fix for the vote count while keeping a local settings edit out of the change.
- **Possible individual demonstration.**
  On a changed example, show the staged and remaining edits and justify the boundary of the proposed change.
- **Passing minimum.**
  None proposed for this target.
  The applied repair in [CMP:evaluate_repairs](evaluate_repairs.md) does not establish independent staging.
  Commit and push remain guided.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

[Reading code](explain_transformation.md) helps identify the intended behavior change.

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply a prepared branch, patch, task description and Git reference.

## Why it matters

A focused diff lets a teammate review the intended fix without accidentally publishing local configuration.
