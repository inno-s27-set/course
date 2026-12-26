{
  id = "CMP:localize_reachability_failure",
  key = "localize_reachability_failure",
  title = "Localize a service reachability failure",
  status = "proposed",
  expected_performance = "The student can choose where to probe an unreachable service and narrow the part of the request path that still needs investigation.",
  rationale = "A team preparing a demo needs to know where to investigate when a service works only on the host.",
  observable_evidence = [
    "Identify the service and corresponding addresses and ports from two locations.",
    "Predict and compare the responses from both locations for the same operation.",
    "Bound the failure using the last successful observation and choose a next probe that separates remaining explanations.",
  ],
} | (import "../competency.ncl")
