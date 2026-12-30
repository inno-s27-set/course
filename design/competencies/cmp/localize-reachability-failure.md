<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/localize-reachability-failure.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:localize-reachability-failure · Localize a service reachability failure

## Description

The student can choose where to probe an unreachable service and narrow the part of the request path that still needs investigation.

## Why it matters

A team preparing a demo needs to know where to investigate when a service works only on the host.

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Map a service address from two locations (`map-endpoints`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use the supplied diagram to explain how two address and port pairs reach one service.
  **Evidence.**
  Two locations, addresses and ports linked by the mapping.
  **Tools.** None
- **Intermediate.**
  For a changed port mapping, select the endpoint at each location and justify both choices.
  **Evidence.**
  A pair of location-specific targets traced to the same service.
  **Tools.** None
- **Advanced.**
  When names resolve differently across locations, reconcile the mappings and explain which destination remains uncertain.
  **Evidence.**
  Resolution observations, mapped ports and any unverified route.
  **Tools.** None

### Compare the same operation from two locations (`compare-probes`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Using the example probes, predict and explain the two responses for one operation.
  **Evidence.**
  Paired predictions and actual responses with the operation held fixed.
  **Tools.** None
- **Intermediate.**
  For a changed path, adapt the probes and justify the expected and observed differences.
  **Evidence.**
  Two comparable requests, their predicted outcomes and the response comparison.
  **Tools.** None
- **Advanced.**
  When a proxy can answer directly, predict and compare responses to the same operation from both locations and explain how to identify the responder.
  **Evidence.**
  Paired requests, predicted and actual responses, and evidence for or against a shared destination with any remaining ambiguity.
  **Tools.** None

### Bound the failure and select a next probe (`bound-failure`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Given a marked successful hop and a failed request, explain which segment a supplied follow-up tests.
  **Evidence.**
  Last success, first failure and the follow-up location.
  **Tools.** None
- **Intermediate.**
  For a new failure, locate the last success and justify a probe that separates two remaining explanations.
  **Evidence.**
  A bounded segment and distinct predicted outcomes for the next probe.
  **Tools.** None
- **Advanced.**
  When failures are intermittent, align probes by attempt, bound the possible failure locations and justify a probe to distinguish them.
  **Evidence.**
  Attempt-specific bounds, a discriminating follow-up and a limit on excluding other segments.
  **Tools.** None
