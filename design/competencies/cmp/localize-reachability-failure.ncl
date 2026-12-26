{
  id = "CMP:localize-reachability-failure",
  key = "localize-reachability-failure",
  title = "Localize a service reachability failure",
  status = "proposed",
  description = "The student can choose where to probe an unreachable service and narrow the part of the request path that still needs investigation.",
  rationale = "A team preparing a demo needs to know where to investigate when a service works only on the host.",
  indicators = [
    {
      key = "map-endpoints",
      action = "Map a service address from two locations",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Use the supplied diagram to explain how two address and port pairs reach one service.",
          evidence = "Two locations, addresses and ports linked by the mapping.",
        },
        intermediate = {
          performance = "For a changed port mapping, select the endpoint at each location and justify both choices.",
          evidence = "A pair of location-specific targets traced to the same service.",
        },
        advanced = {
          performance = "When names resolve differently across locations, reconcile the mappings and explain which destination remains uncertain.",
          evidence = "Resolution observations, mapped ports and any unverified route.",
        },
      },
    },
    {
      key = "compare-probes",
      action = "Compare the same operation from two locations",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Using the example probes, predict and explain the two responses for one operation.",
          evidence = "Paired predictions and actual responses with the operation held fixed.",
        },
        intermediate = {
          performance = "For a changed path, adapt the probes and justify the expected and observed differences.",
          evidence = "Two comparable requests, their predicted outcomes and the response comparison.",
        },
        advanced = {
          performance = "When a proxy can answer directly, predict and compare responses to the same operation from both locations and explain how to identify the responder.",
          evidence = "Paired requests, predicted and actual responses, and evidence for or against a shared destination with any remaining ambiguity.",
        },
      },
    },
    {
      key = "bound-failure",
      action = "Bound the failure and select a next probe",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Given a marked successful hop and a failed request, explain which segment a supplied follow-up tests.",
          evidence = "Last success, first failure and the follow-up location.",
        },
        intermediate = {
          performance = "For a new failure, locate the last success and justify a probe that separates two remaining explanations.",
          evidence = "A bounded segment and distinct predicted outcomes for the next probe.",
        },
        advanced = {
          performance = "When failures are intermittent, align probes by attempt, bound the possible failure locations and justify a probe to distinguish them.",
          evidence = "Attempt-specific bounds, a discriminating follow-up and a limit on excluding other segments.",
        },
      },
    },
  ],
} | (import "../competency.ncl")
