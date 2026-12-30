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

### Follow labelled links in a browser (`follow-links`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Open each supplied link from the list in a browser and read the destination and revision shown on the page.
  **Evidence.**
  Pair each label with its displayed record ID and build ID or missing identifier.
  **Tools.** `TOOL@TOPIC:browser//browser`
- **Intermediate.**
  Choose a browser navigation sequence that distinguishes an incorrect link from an incorrect target page.
  **Evidence.**
  Compare the linked and directly opened destinations and their displayed IDs.
  **Tools.** `TOOL@TOPIC:browser//browser`
- **Advanced.**
  Investigate inconsistent destinations across browser history and fresh navigation.
  **Evidence.**
  Show the navigation sequence, displayed addresses and identifiers and isolate any remaining ambiguity.
  **Tools.** `TOOL@TOPIC:browser//browser`

### Read a prepared OpenObserve event view (`read-view`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Refresh the supplied OpenObserve view for a request and locate matching entries or report no visible match.
  **Evidence.**
  Show the filtered window and the visible time, path and status or an empty result.
  **Tools.** `TOOL@TOPIC:observability//openobserve`
- **Intermediate.**
  Adjust the OpenObserve window and filters to isolate a repeated request.
  **Evidence.**
  Show the changed filters, candidate events and distinguishing fields.
  **Tools.** `TOOL@TOPIC:observability//openobserve`
- **Advanced.**
  Investigate missing events in OpenObserve when ingestion is delayed.
  **Evidence.**
  Compare control searches across windows and streams and explain which absences remain inconclusive.
  **Tools.** `TOOL@TOPIC:observability//openobserve`

### Match a response to an application event (`correlate-response`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use the given time window, path and status to match a response to a fresh application event.
  **Evidence.**
  Pair the request and event with all three matching fields.
  **Tools.** None
- **Intermediate.**
  Separate repeated responses by selecting additional correlation fields.
  **Evidence.**
  Show distinct matches and the fields that exclude other candidates.
  **Tools.** None
- **Advanced.**
  When timestamps disagree across services, bound the possible event matches.
  **Evidence.**
  Show clock offsets, candidate events and any unresolved ambiguity.
  **Tools.** None
