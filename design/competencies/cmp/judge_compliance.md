<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/judge_compliance.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:judge_compliance · Judge compliance with supplied quality criteria

## Expected performance

Given a scenario, starting state, metric and acceptance threshold, the student can decide whether the observed system meets the criterion under the stated conditions.

## Observable evidence

- Choose what to measure and predict the acceptable result before running the scenario.
- Record the conditions, expected and observed values and a verdict for each criterion.
  Identify any criterion the observations leave unresolved.
- Explain when the evidence warrants leaving the system unchanged.
  Limit the conclusion to the conditions examined.

## Evidence in the exam pilot

- **Lab practice.**
  Check vote counts and latency separately.
  Decide when to leave a compliant build unchanged.
- **Individual submission.**
  Report the conditions, expected and measured values and verdict for each mandatory criterion.
  Explain what the measurements leave open.
- **[Proposed minimum](../../assessment/grading.md#proposed-minimums) · Evaluation.**
  Support acceptance of the selected repair against every mandatory criterion.
  An unknown mandatory result leaves acceptance unresolved.
  A repair case need not test the decision to leave a system unchanged.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

None within SET.
Students can evaluate ordinary behavior without first finding a fault.

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply reset instructions, a working check and a syntax reference.
The student independently selects the observations and explains how they support each verdict.

## Why it matters

A reviewer can accept a change for a specified workload while leaving performance at higher loads open.
