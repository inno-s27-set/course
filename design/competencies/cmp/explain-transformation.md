<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/explain-transformation.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:explain-transformation · Explain how code transforms an input

## Description

Given a short function and a changed input, the student can predict the result and explain which operations produce it.

## Why it matters

A reviewer can explain the effect of changing an assignment even when the current program behaves correctly.

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Identify the operation that determines the result (`find-operation`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use a marked loop to explain which update sets the final count.
  **Evidence.**
  A source line and the iteration that makes it decisive.
  **Tools.** None
- **Intermediate.**
  For a changed input, select the controlling branch or update and explain why it runs.
  **Evidence.**
  A branch condition, its value and the operation reached.
  **Tools.** None
- **Advanced.**
  When several updates overwrite each other, trace which one survives and explain when another would prevail.
  **Evidence.**
  Ordered writes, the surviving value and a condition that changes the decisive write.
  **Tools.** None

### Predict values around an operation (`predict-values`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Complete a supplied trace row and explain the change.
  **Evidence.**
  The value immediately before and after the marked operation and the arithmetic or rule used.
  **Tools.** None
- **Intermediate.**
  For a different input, choose the relevant iteration and justify the before and after values.
  **Evidence.**
  An identified iteration and a pair of predicted values derived from the source.
  **Tools.** None
- **Advanced.**
  When two names refer to the same collection, adapt the trace and explain which predictions depend on sharing.
  **Evidence.**
  Predicted values through both names before and after mutation and the effect of separate copies.
  **Tools.** None

### Explain prediction differences using execution (`check-execution`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Run the supplied example and explain how the marked line accounts for the observed value.
  **Evidence.**
  Predicted and actual values linked to a source expression.
  **Tools.** None
- **Intermediate.**
  For a changed case, choose where to inspect execution and explain agreement or the first mismatch.
  **Evidence.**
  A matched observation, prediction and source-based explanation.
  **Tools.** None
- **Advanced.**
  When the final result hides an earlier mismatch, compare intermediate steps and explain where the trace ceases to establish agreement.
  **Evidence.**
  The earliest divergent step, its source operation and the limits of the final output.
  **Tools.** None
