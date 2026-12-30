<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/trace-behavior.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:trace-behavior · Trace system behavior

## Description

Given an input, the student can follow its effects across a relevant boundary in the system.

## Why it matters

A teammate using an architecture diagram needs to connect the responsibilities shown there to what the running system actually does.

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Predict a visible state change (`predict-boundary`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use a marked request path to explain which state should change and where to observe it.
  **Evidence.**
  A predicted value and its observation point.
  **Tools.** None
- **Intermediate.**
  For a changed input, choose a boundary and justify the expected state on the receiving side.
  **Evidence.**
  An input, selected boundary and predicted downstream change tied to the operation.
  **Tools.** None
- **Advanced.**
  When updates are asynchronous, adapt the prediction to distinguish immediate and eventual state and explain timing limits.
  **Evidence.**
  Predictions at two observation times and any uncertain delivery bound.
  **Tools.** None

### Match observations across a boundary (`match-events`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use highlighted identifiers to explain which request and write belong together.
  **Evidence.**
  Paired observations and the shared identifier.
  **Tools.** None
- **Intermediate.**
  For a new input, choose observations on each side and justify the match.
  **Evidence.**
  Two records linked by input identity and relevant values.
  **Tools.** None
- **Advanced.**
  When retries share an identifier, refine the match and explain which attempts remain ambiguous.
  **Evidence.**
  Attempt-level observations, additional matching fields and unresolved pairings.
  **Tools.** None

### Identify agreement or divergence in a trace (`compare-trace`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Compare a supplied prediction with a marked observation and explain the difference.
  **Evidence.**
  Expected and actual values at the marked boundary.
  **Tools.** None
- **Intermediate.**
  For another execution, select comparable points and justify where behavior first departs from the prediction or continues to agree.
  **Evidence.**
  An ordered comparison with the last agreement and any first mismatch.
  **Tools.** None
- **Advanced.**
  When intermediate events are missing, bound the divergence and explain what the trace cannot locate.
  **Evidence.**
  Confirmed agreements, observed mismatch and the unobserved interval.
  **Tools.** None

### Correlate a page response with the serving revision (`match-response`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Match the supplied response identifier to a request log and compare its revision label with the recorded checkout.
  **Evidence.**
  Show the shared request ID, logged label and checkout identifier.
  **Tools.** None
- **Intermediate.**
  Select a request from a different page load and justify which revision label belongs to it.
  **Evidence.**
  Show the selected response and matching event alongside other candidate events.
  **Tools.** None
- **Advanced.**
  Bound revision claims when several instances serve a page.
  **Evidence.**
  Group matched responses by instance and revision, flagging missing events and unverified labels.
  **Tools.** None
