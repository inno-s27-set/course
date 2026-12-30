<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/evaluate-check.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:evaluate-check · Judge whether a check can detect a violation

## Description

Given a requirement and a passing check, the student can show which violations the check would catch and which could escape.

## Why it matters

A team relying on a passing suite needs to know which regressions could still reach users.

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Identify what a check observes (`read-check`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Given a marked assertion, explain which input it exercises and which values it compares.
  **Evidence.**
  The input and both operands of the comparison.
  **Tools.** None
- **Intermediate.**
  For a changed test, trace the input to the assertion and justify which output differences affect it.
  **Evidence.**
  A mapping from exercised inputs to compared values and ignored fields.
  **Tools.** None
- **Advanced.**
  When a helper transforms the output, follow the transformation and explain which distinctions disappear.
  **Evidence.**
  Raw outputs, transformed operands and a difference invisible to the check.
  **Tools.** None

### Show how a violation can pass (`find-escape`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Given a wrong distribution with the right total, explain why the supplied check passes.
  **Evidence.**
  A violated clause and the equal totals compared by the assertion.
  **Tools.** None
- **Intermediate.**
  For a changed rule, construct a violating result and justify the prediction that the check accepts it.
  **Evidence.**
  A counterexample, the violated requirement and the passing comparison.
  **Tools.** None
- **Advanced.**
  When several assertions interact, adjust the counterexample to satisfy all of them and state the limits of the demonstration.
  **Evidence.**
  A violating output traced through every assertion and the class of errors it exposes.
  **Tools.** None

### Revise and verify a check (`strengthen-check`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Using a supplied exact comparison, adapt the example and explain its results on correct and incorrect outputs.
  **Evidence.**
  The edited assertion, a rejection, an acceptance and one untested case.
  **Tools.** None
- **Intermediate.**
  When [both repairs pass an example](../README.md#when-both-repairs-pass-the-example), choose a distinguishing input and expected values, revise the check, run it on both repairs and explain the results.
  **Evidence.**
  A justified edit, predicted values, runs accepting the compliant result and rejecting the violation, and a remaining gap.
  **Tools.** None
- **Advanced.**
  When several outputs are valid, adapt the check to admit alternatives without losing sensitivity to the fault and explain its limits.
  **Evidence.**
  The revised assertion, results for distinct permitted outputs and a rejected violation, plus an untested boundary.
  **Tools.** None
