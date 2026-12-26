{
  id = "CMP:locate_code",
  key = "locate_code",
  title = "Locate code by responsibility",
  status = "proposed",
  expected_performance = "Given a user action and a component map, the student can find the code that makes a specified decision.",
  rationale = m%"
    A maintainer who can read a supplied function may still change the display when the shared calculation needs attention.
    See the [architecture example](../../plans/architecture.md#proposed-teaching-and-assessment-for-agreed-outcomes).
  "%,
  observable_evidence = [
    "Identify the relevant route and its handler.",
    "Follow the calls to the operation that implements the rule.",
    "Show how the action reaches that operation and distinguish it from nearby code that only forwards or displays the value.",
  ],
} | (import "../competency.ncl")
