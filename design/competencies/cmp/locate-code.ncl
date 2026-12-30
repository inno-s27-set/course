{
  key = "locate-code",
  title = "Locate code by responsibility",
  status = "proposed",
  description = "Given a user action and a component map, the student can find the code that makes a specified decision.",
  rationale = m%"
    A maintainer who can read a supplied function may still change the display when the shared calculation needs attention.
    See the [architecture example](../../delivery/trace-vote.md#find-the-first-wrong-value-on-the-return-path).
  "%,
  indicators-order = ["find-handler", "follow-calls", "show-responsibility"],
  indicators = {
    find-handler = {
      action = "Find the handler for an action",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use a worked route to explain which handler receives the request.",
          evidence = "Method, path and handler registration.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed action, choose the matching route and justify the handler from the source.",
          evidence = "The request matched to a registration and handler definition.",
        },
        advanced = {
          tools = [],
          performance = "When routes overlap, apply dispatch order and explain which configuration could alter the match.",
          evidence = "Competing routes, precedence evidence and any unresolved routing condition.",
        },
      },
    },
    follow-calls = {
      action = "Follow calls to the rule implementation",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Follow marked calls and explain where the rule takes effect.",
          evidence = "An ordered chain from handler to decision line.",
        },
        intermediate = {
          tools = [],
          performance = "For a new rule, select the relevant calls and justify the path to the implementing operation.",
          evidence = "Call sites linked to definitions and the final operation.",
        },
        advanced = {
          tools = [],
          performance = "When dispatch depends on runtime configuration, trace alternative implementations and explain which path remains uncertain.",
          evidence = "Possible call chains and the condition selecting each.",
        },
      },
    },
    show-responsibility = {
      action = "Distinguish a decision from forwarding or display",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Given two marked lines, explain which computes the result and which displays it.",
          evidence = "The decision expression and the value passed onward.",
        },
        intermediate = {
          tools = [],
          performance = "For another action, justify the responsible location by showing how the action reaches it and what nearby code merely forwards.",
          evidence = "A source path and contrasting roles for the decision and a nearby use.",
        },
        advanced = {
          tools = [],
          performance = "When validation and presentation both alter a value, separate their effects and explain what source inspection alone leaves open.",
          evidence = "A value path, distinct decisions and a runtime condition still to verify.",
        },
      },
    },
  },
} | (import "../competency.ncl")
