{
  id = "CMP:localize_reachability_failure",
  key = "localize_reachability_failure",
  title = "Localize a service reachability failure",
  status = "proposed",
  expected_performance = "The student can choose where to probe an unreachable service and narrow the part of the request path that still needs investigation.",
  observable_evidence = [
    "Identify the service and corresponding addresses and ports from two locations.",
    "Predict and compare the responses from both locations for the same operation.",
    "Bound the failure using the last successful observation and choose a next probe that separates remaining explanations.",
  ],
  lab_practice = "Compare a request inside the VM with a laptop request to the published endpoint.",
  exam = {
    coverage = "Not required",
    summary = "Comparing probes from two locations",
    individual_evidence = m%"
      For a changed mapping, show both targets and results.
      Explain why a successful VM request and a laptop timeout alone cannot identify a firewall as the cause.
    "%,
    minimum = m%"
      None proposed for this target.
      An application fault in a reachable system can leave network troubleshooting unobserved.
    "%,
  },
  dependencies = "[Tracing system behavior](trace_behavior.md) helps connect observations across the network boundary.",
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply a host diagram, port mapping, working probe examples and guided VM access.
  "%,
  rationale = "A team preparing a demo needs to know where to investigate when a service works only on the host.",
} | (import "../competency.ncl")
