let topics = (import "../../../wiki/registry.ncl").topics in
{
  key = "trace-behavior",
  title = "Trace system behavior",
  status = "current",
  description = "Given an input, the student can follow its effects across a relevant boundary in the system.",
  rationale = "A teammate using an architecture diagram needs to connect the responsibilities shown there to what the running system actually does.",
  indicators-order = ["predict-boundary", "match-events", "compare-trace", "match-response", "follow-links", "read-view", "correlate-response"],
  indicators = {
    correlate-response = {
      action = "Match a response to an application event",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use the given time window, path and status to match a response to a fresh application event.",
          evidence = "Pair the request and event with all three matching fields.",
        },
        intermediate = {
          tools = [],
          performance = "Separate repeated responses by selecting additional correlation fields.",
          evidence = "Show distinct matches and the fields that exclude other candidates.",
        },
        advanced = {
          tools = [],
          performance = "When timestamps disagree across services, bound the possible event matches.",
          evidence = "Show clock offsets, candidate events and any unresolved ambiguity.",
        },
      },
    },
    read-view = {
      action = "Read a prepared OpenObserve event view",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics.observability.tools.openobserve],
          performance = "Refresh the supplied OpenObserve view for a request and locate matching entries or report no visible match.",
          evidence = "Show the filtered window and the visible time, path and status or an empty result.",
        },
        intermediate = {
          tools = [topics.observability.tools.openobserve],
          performance = "Adjust the OpenObserve window and filters to isolate a repeated request.",
          evidence = "Show the changed filters, candidate events and distinguishing fields.",
        },
        advanced = {
          tools = [topics.observability.tools.openobserve],
          performance = "Investigate missing events in OpenObserve when ingestion is delayed.",
          evidence = "Compare control searches across windows and streams and explain which absences remain inconclusive.",
        },
      },
    },
    follow-links = {
      action = "Follow labelled links in a browser",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics.browser.tools.browser],
          performance = "Open each supplied link from the list in a browser and read the destination and revision shown on the page.",
          evidence = "Pair each label with its displayed record ID and build ID or missing identifier.",
        },
        intermediate = {
          tools = [topics.browser.tools.browser],
          performance = "Choose a browser navigation sequence that distinguishes an incorrect link from an incorrect target page.",
          evidence = "Compare the linked and directly opened destinations and their displayed IDs.",
        },
        advanced = {
          tools = [topics.browser.tools.browser],
          performance = "Investigate inconsistent destinations across browser history and fresh navigation.",
          evidence = "Show the navigation sequence, displayed addresses and identifiers and isolate any remaining ambiguity.",
        },
      },
    },
    match-response = {
      action = "Correlate a page response with the serving revision",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Match the supplied response identifier to a request log and compare its revision label with the recorded checkout.",
          evidence = "Show the shared request ID, logged label and checkout identifier.",
        },
        intermediate = {
          tools = [],
          performance = "Select a request from a different page load and justify which revision label belongs to it.",
          evidence = "Show the selected response and matching event alongside other candidate events.",
        },
        advanced = {
          tools = [],
          performance = "Bound revision claims when several instances serve a page.",
          evidence = "Group matched responses by instance and revision, flagging missing events and unverified labels.",
        },
      },
    },
    predict-boundary = {
      action = "Predict a visible state change",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use a marked request path to explain which state should change and where to observe it.",
          evidence = "A predicted value and its observation point.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed input, choose a boundary and justify the expected state on the receiving side.",
          evidence = "An input, selected boundary and predicted downstream change tied to the operation.",
        },
        advanced = {
          tools = [],
          performance = "When updates are asynchronous, adapt the prediction to distinguish immediate and eventual state and explain timing limits.",
          evidence = "Predictions at two observation times and any uncertain delivery bound.",
        },
      },
    },
    match-events = {
      action = "Match observations across a boundary",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use highlighted identifiers to explain which request and write belong together.",
          evidence = "Paired observations and the shared identifier.",
        },
        intermediate = {
          tools = [],
          performance = "For a new input, choose observations on each side and justify the match.",
          evidence = "Two records linked by input identity and relevant values.",
        },
        advanced = {
          tools = [],
          performance = "When retries share an identifier, refine the match and explain which attempts remain ambiguous.",
          evidence = "Attempt-level observations, additional matching fields and unresolved pairings.",
        },
      },
    },
    compare-trace = {
      action = "Identify agreement or divergence in a trace",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Compare a supplied prediction with a marked observation and explain the difference.",
          evidence = "Expected and actual values at the marked boundary.",
        },
        intermediate = {
          tools = [],
          performance = "For another execution, select comparable points and justify where behavior first departs from the prediction or continues to agree.",
          evidence = "An ordered comparison with the last agreement and any first mismatch.",
        },
        advanced = {
          tools = [],
          performance = "When intermediate events are missing, bound the divergence and explain what the trace cannot locate.",
          evidence = "Confirmed agreements, observed mismatch and the unobserved interval.",
        },
      },
    },
  },
} | (import "../competency.ncl")
