{
  id = "CMP:locate_code",
  key = "locate_code",
  title = "Locate code by responsibility",
  status = "proposed",
  expected_performance = "Given a user action and a component map, the student can find the code that makes a specified decision.",
  observable_evidence = [
    "Identify the relevant route and its handler.",
    "Follow the calls to the operation that implements the rule.",
    "Show how the action reaches that operation and distinguish it from nearby code that only forwards or displays the value.",
  ],
  evidence_notes = m%"
    Following a disclosed change can demonstrate how the action reaches the operation.
    Naming the changed line alone shows neither that trace nor independent location.
    For independent evidence, observe the search for a related responsibility outside the supplied diff, with its location left open.
  "%,
  lab_practice = "Follow the results route to the function that counts the votes.",
  exam = {
    coverage = "Not required",
    summary = "Finding the implementation from a route",
    individual_evidence = m%"
      Start from a vote request and show where the application decides whether voting is still open.
      Explain why the handler alone does not settle the question.
    "%,
    minimum = m%"
      None proposed for this target.
      The exam can supply the relevant function or accept a trace using logs.
    "%,
  },
  dependencies = m%"
    None within SET.
    Students can locate a rule before [explaining its execution](explain_transformation.md).
  "%,
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply a component map, route list, searchable source and a worked route.
  "%,
  rationale = m%"
    A maintainer who can read a supplied function may still change the display when the shared calculation needs attention.
    See the [architecture example](../../plans/architecture.md#proposed-teaching-and-assessment-for-agreed-outcomes).
  "%,
} | (import "../competency.ncl")
