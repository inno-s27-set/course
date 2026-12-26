<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/localize_reachability_failure.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:localize_reachability_failure · Localize a service reachability failure

## Expected performance

The student can choose where to probe an unreachable service and narrow the part of the request path that still needs investigation.

## Observable evidence

- Identify the service and corresponding addresses and ports from two locations.
- Predict and compare the responses from both locations for the same operation.
- Bound the failure using the last successful observation and choose a next probe that separates remaining explanations.

## Practice and individual evidence

- **Lab practice.**
  Compare a request inside the VM with a laptop request to the published endpoint.
- **Possible individual demonstration.**
  For a changed mapping, show both targets and results.
  Explain why a successful VM request and a laptop timeout alone cannot identify a firewall as the cause.
- **Passing minimum.**
  None proposed for this target.
  An application fault in a reachable system can leave network troubleshooting unobserved.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

[Tracing system behavior](trace_behavior.md) helps connect observations across the network boundary.

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply a host diagram, port mapping, working probe examples and guided VM access.

## Why it matters

A team preparing a demo needs to know where to investigate when a service works only on the host.
