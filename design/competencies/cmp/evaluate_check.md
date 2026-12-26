<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/evaluate_check.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:evaluate_check · Judge whether a check can detect a violation

## Expected performance

Given a requirement and a passing check, the student can show which violations the check would catch and which could escape.

## Why it matters

A team relying on a passing suite needs to know which regressions could still reach users.

## Observable evidence

- Identify the inputs exercised and the values the check actually compares.
- Predict a wrong result that would still pass.
  Show why the check accepts it and which requirement it violates.
- Adapt the input or assertion and demonstrate that the revised check rejects the wrong result and accepts a compliant one.
  When [both repairs pass a known example](../README.md#when-both-repairs-pass-the-example), explain which changed input and expected values distinguish them and run the revised check on each.
  Name a case still untested.
