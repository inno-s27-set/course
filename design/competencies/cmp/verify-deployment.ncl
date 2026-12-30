{
  key = "verify-deployment",
  title = "Verify a deployed revision",
  status = "proposed",
  description = "The student can decide whether a specified endpoint serves the reviewed and tested revision and whether the required behavior is visible there.",
  rationale = "A customer may still be using an older build after the reviewed change passes CI.",
  indicators-order = ["match-build", "replay-endpoint", "report-findings", "compare-release"],
  indicators = {
    compare-release = {
      action = "Compare the running release with the requested revision",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Compare the build ID from the given endpoint with the requested commit independently of the checkout.",
          evidence = "Show the endpoint, requested ID and returned ID or explain why a missing ID leaves identity open.",
        },
        intermediate = {
          tools = [],
          performance = "Choose a probe after a checkout change and determine whether the running release changed.",
          evidence = "Show the requested revision, probe target and serving IDs before and after the change.",
        },
        advanced = {
          tools = [],
          performance = "When replicas disagree, determine which release claims the observations support.",
          evidence = "Group build readings by target and time and identify any unverified replicas.",
        },
      },
    },
    match-build = {
      action = "Match the served build to the reviewed revision",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use a marked build lookup to explain how the target identifier compares with review and CI records.",
          evidence = "Endpoint, reviewed revision, tested revision and returned build identifier.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed release, select the relevant CI run and justify the mapping from its artifact to the served build.",
          evidence = "A trace from review through CI to the endpoint with any mismatch identified.",
        },
        advanced = {
          tools = [],
          performance = "When requests return different builds, compare samples and explain which revision claims remain unsupported.",
          evidence = "Per-request build identities, CI links and limits on claiming a uniform deployment.",
        },
      },
    },
    replay-endpoint = {
      action = "Check required behavior at the target endpoint",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Follow a supplied staging replay and explain the result against the requirement.",
          evidence = "Target URL, input, expected and observed behavior.",
        },
        intermediate = {
          tools = [],
          performance = "For a different release, choose a case exercising the required behavior and justify the endpoint verdict.",
          evidence = "An endpoint-specific replay and a requirement-based comparison.",
        },
        advanced = {
          tools = [],
          performance = "When cached responses could mask a change, adapt the replay and explain which observations establish fresh behavior.",
          evidence = "Contrasting requests, freshness evidence and a verdict bounded to the observed responses.",
        },
      },
    },
    report-findings = {
      action = "Report build identity and behavior separately",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Given a passing scenario and no build identifier, explain why identity remains unresolved.",
          evidence = "A behavior verdict and a separate unknown identity finding.",
        },
        intermediate = {
          tools = [],
          performance = "For a new release, weigh build and replay evidence separately and justify each conclusion.",
          evidence = "Two findings with independent citations, including any missing identifier.",
        },
        advanced = {
          tools = [],
          performance = "When mixed builds yield conflicting results, partition the report and explain which behavior can be assigned to each revision.",
          evidence = "Build-specific findings, unassigned responses and limits on a deployment-wide conclusion.",
        },
      },
    },
  },
} | (import "../competency.ncl")
