<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/reproduce_discrepancy.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:reproduce_discrepancy · Reproduce a discrepancy

## Expected performance

Given a report of unexpected behavior, the student can show when the system departs from a requirement.

## Observable evidence

- State the expected result and identify the requirement that supports it.
- Record the starting state, input and observed result so a colleague can reproduce the symptom.
- Find a nearby case that works and explain what changed between the two cases.

## Evidence in the exam pilot

- **Lab practice.**
  Replay a vote switch and a vote without a switch on a known build.
- **Individual submission.**
  Record the initial state, inputs and expected and observed counts for the failure and working comparison in the report.
- **[Proposed minimum](../../assessment/grading.md#proposed-minimums) · Investigation.**
  A reproducible pair of cases anchors the diagnosis.
  The report alone cannot show who set up the environment.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

None within SET.

## Permitted support

See the [shared conditions for independent work](../README.md#conditions-for-independent-work).

## Why it matters

During a customer trial, a teammate needs a repeatable example to investigate a report and a working case to check for regressions.
