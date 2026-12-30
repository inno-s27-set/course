let topics = (import "../../../wiki/registry.ncl").topics in
{
  key = "localize-reachability-failure",
  title = "Localize a service reachability failure",
  status = "proposed",
  description = "The student can choose where to probe an unreachable service and narrow the part of the request path that still needs investigation.",
  rationale = "A team preparing a demo needs to know where to investigate when a service works only on the host.",
  indicators-order = ["map-endpoints", "compare-probes", "bound-failure", "probe-curl", "verify-route"],
  indicators = {
    verify-route = {
      action = "Verify a direct route to a service",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Check the supplied client destination against the live bindings and verify the expected record in a direct response.",
          evidence = "Show the bindings, client and destination, and the matching record ID without a tunnel or proxy.",
        },
        intermediate = {
          tools = [],
          performance = "Select a direct request that distinguishes a changed publication from a working forwarded route.",
          evidence = "Show both routes and the direct response with the expected identity.",
        },
        advanced = {
          tools = [],
          performance = "When several proxies serve similar pages, isolate which published route reaches the intended service.",
          evidence = "Trace the client destination through the bindings and compare responder identities for competing routes.",
        },
      },
    },
    probe-curl = {
      action = "Send a direct request with curl",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics.networking.tools.curl],
          performance = "Run the supplied direct curl request from the specified host and check the poll ID or connection outcome.",
          evidence = "Show the client, target and curl result with the returned ID or failure before HTTP.",
        },
        intermediate = {
          tools = [topics.networking.tools.curl],
          performance = "Adapt a curl request to a changed publication while keeping the service path fixed.",
          evidence = "Show the changed destination, direct request and response or connection error.",
        },
        advanced = {
          tools = [topics.networking.tools.curl],
          performance = "Use curl to isolate the effect of proxy settings on conflicting results.",
          evidence = "Show paired direct and proxied requests with connection details and explain which endpoint each tests.",
        },
      },
    },
    map-endpoints = {
      action = "Map a service address from two locations",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use the supplied diagram to explain how two address and port pairs reach one service.",
          evidence = "Two locations, addresses and ports linked by the mapping.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed port mapping, select the endpoint at each location and justify both choices.",
          evidence = "A pair of location-specific targets traced to the same service.",
        },
        advanced = {
          tools = [],
          performance = "When names resolve differently across locations, reconcile the mappings and explain which destination remains uncertain.",
          evidence = "Resolution observations, mapped ports and any unverified route.",
        },
      },
    },
    compare-probes = {
      action = "Compare the same operation from two locations",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Using the example probes, predict and explain the two responses for one operation.",
          evidence = "Paired predictions and actual responses with the operation held fixed.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed path, adapt the probes and justify the expected and observed differences.",
          evidence = "Two comparable requests, their predicted outcomes and the response comparison.",
        },
        advanced = {
          tools = [],
          performance = "When a proxy can answer directly, predict and compare responses to the same operation from both locations and explain how to identify the responder.",
          evidence = "Paired requests, predicted and actual responses, and evidence for or against a shared destination with any remaining ambiguity.",
        },
      },
    },
    bound-failure = {
      action = "Bound the failure and select a next probe",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Given a marked successful hop and a failed request, explain which segment a supplied follow-up tests.",
          evidence = "Last success, first failure and the follow-up location.",
        },
        intermediate = {
          tools = [],
          performance = "For a new failure, locate the last success and justify a probe that separates two remaining explanations.",
          evidence = "A bounded segment and distinct predicted outcomes for the next probe.",
        },
        advanced = {
          tools = [],
          performance = "When failures are intermittent, align probes by attempt, bound the possible failure locations and justify a probe to distinguish them.",
          evidence = "Attempt-specific bounds, a discriminating follow-up and a limit on excluding other segments.",
        },
      },
    },
  },
} | (import "../competency.ncl")
