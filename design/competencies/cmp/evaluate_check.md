<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/evaluate_check.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:evaluate_check · Judge whether a check can detect a violation

## Expected performance

Given a requirement and a passing check, the student can show which violations the check would catch and which could escape.

## Observable evidence

- Identify the inputs exercised and the values the check actually compares.
- Predict a wrong result that would still pass.
  Show why the check accepts it and which requirement it violates.
- Adapt the input or assertion and demonstrate that the revised check rejects the wrong result and accepts a compliant one.
  When [both repairs pass a known example](../README.md#when-both-repairs-pass-the-example), explain which changed input and expected values distinguish them and run the revised check on each.
  Name a case still untested.

## Evidence in the exam pilot

- **Lab practice.**
  Find a wrong distribution with the correct total and strengthen the assertion.
- **Individual submission.**
  Show why the supplied check passes a violation.
  Report runs of the adapted check on the wrong and compliant results and name a remaining gap.
- **[Proposed minimum](../../assessment/grading.md#proposed-minimums) · Evaluation.**
  Demonstrate that the revision catches the missed violation while accepting the compliant result.
  One successful adaptation gives limited evidence about other kinds of gaps.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

[Judging compliance](judge_compliance.md) supplies the expected behavior for the comparison.
A hypothetical wrong result is enough to expose a gap without diagnosing a fault in the application.

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply runnable examples, sample outputs and editing instructions.
The student independently chooses the counterexample and the revision, then explains the before and after results.

## Why it matters

A team relying on a passing suite needs to know which regressions could still reach users.
